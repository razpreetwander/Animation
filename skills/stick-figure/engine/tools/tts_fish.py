#!/usr/bin/env python3
"""Generate expressive multilingual (Hindi/Hinglish/English) voiceover via Fish Audio API.

Supports scene-by-scene voice profiles via optional voices.json in the reel folder,
tries the free fair-use model first (s3-pro-free) with automatic fallback to
FISH_FALLBACK_MODEL (s3-pro) and gTTS if quota/network fails.

Requires FISH_API_KEY in environment (passed via GitHub Secrets in CI).
"""
import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import soundfile as sf

TOOLS = os.path.dirname(os.path.realpath(__file__))
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

from tts_edge import (  # noqa: E402
    GAP,
    SR,
    align_line_words,
    get_whisper_model,
    load_audio_mono,
    synth_gtts,
    synth_kokoro_hi,
    trim_silence,
    whisper_line_bounds,
)

DEFAULT_REF_ID = os.environ.get('FISH_REFERENCE_ID', '015e4f0be89c4c7b834ac30876597fc0')
FISH_MODEL = os.environ.get('FISH_MODEL', 's3-pro-free')
FISH_FALLBACK_MODEL = os.environ.get('FISH_FALLBACK_MODEL', 's2.1-pro-free')
FISH_TEMPO = float(os.environ.get('FISH_TEMPO', '1.05'))
FISH_WORKERS = int(os.environ.get('FISH_WORKERS', '2'))


def _resolve_free_models() -> list[str]:
    if os.environ.get('FISH_ALLOW_PAID', '').strip() == '1':
        out = [FISH_MODEL]
        if FISH_FALLBACK_MODEL and FISH_FALLBACK_MODEL != FISH_MODEL:
            out.append(FISH_FALLBACK_MODEL)
        return out
    alias = {
        's3': ['s3-pro-free'], 's3-pro': ['s3-pro-free'], 's3-pro-free': ['s3-pro-free'],
        's2.5': ['s2.1-pro-free'], 's2.5-pro': ['s2.1-pro-free'],
        's2.5-pro-free': ['s2.1-pro-free'], 's2.1': ['s2.1-pro-free'],
        's2.1-pro': ['s2.1-pro-free'], 's2.1-pro-free': ['s2.1-pro-free'],
        's2': ['s2.1-pro-free'], 's2-pro': ['s2.1-pro-free'], 's2-pro-free': ['s2.1-pro-free'],
    }
    models: list[str] = []
    for tok in (FISH_MODEL, FISH_FALLBACK_MODEL):
        if tok:
            for c in alias.get(tok.strip().lower(), [tok.strip() if tok.strip().endswith('-free') else f'{tok.strip()}-free']):
                if c not in models:
                    models.append(c)
    for m in ('s3-pro-free', 's2.1-pro-free'):
        if m not in models:
            models.append(m)
    return models


def load_voice_map(total_lines: int) -> list[dict]:
    default = [{'reference_id': DEFAULT_REF_ID, 'tag': ''} for _ in range(total_lines)]
    if not os.path.isfile('voices.json'):
        return default
    cfg = json.load(open('voices.json', encoding='utf-8'))
    base_ref = cfg.get('default_reference_id', DEFAULT_REF_ID)
    for item in default:
        item['reference_id'] = base_ref
    for rule in cfg.get('ranges', []):
        lo = max(0, int(rule.get('start', 0)))
        hi = min(total_lines, int(rule.get('end', total_lines)) + 1)
        for i in range(lo, hi):
            if rule.get('reference_id'):
                default[i]['reference_id'] = rule['reference_id']
            if rule.get('tag') is not None:
                default[i]['tag'] = rule['tag']
    for k, val in (cfg.get('lines') or {}).items():
        idx = int(k)
        if 0 <= idx < total_lines:
            if val.get('reference_id'):
                default[idx]['reference_id'] = val['reference_id']
            if val.get('tag') is not None:
                default[idx]['tag'] = val['tag']
    return default


def call_fish_tts(text: str, ref_id: str, mp3_path: str, api_key: str, model: str) -> None:
    payload = json.dumps({
        'text': text,
        'reference_id': ref_id,
        'format': 'mp3',
    }).encode('utf-8')
    req = urllib.request.Request(
        'https://api.fish.audio/v1/tts',
        data=payload,
        method='POST',
        headers={
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'model': model,
        },
    )
    with urllib.request.urlopen(req, timeout=35) as resp:
        data = resp.read()
    if len(data) < 512:
        raise RuntimeError(f'fish.audio returned tiny payload ({len(data)} bytes)')
    with open(mp3_path, 'wb') as f:
        f.write(data)


def synth_one_line(args: tuple[int, str, dict, str]) -> tuple[str, np.ndarray, float]:
    li, raw_line, vcfg, api_key = args
    mp3_path = f'audio/line_{li:02d}.mp3'
    if os.path.isfile(mp3_path) and os.path.getsize(mp3_path) > 1024:
        samples = load_audio_mono(mp3_path, tempo=FISH_TEMPO)
        samples, trim_s = trim_silence(samples)
        return ('fish-cached', samples, trim_s)

    ref_id = vcfg.get('reference_id', DEFAULT_REF_ID)
    tag = (vcfg.get('tag') or '').strip()
    spoken = f'{tag} {raw_line}'.strip() if tag else raw_line

    # Strictly free fair-use tiers by default (s3-pro-free -> s2.1-pro-free -> s2-pro-free)
    models = _resolve_free_models()

    if api_key:
        for model in models:
            for attempt in range(3):
                try:
                    if attempt > 0 or li > 0:
                        time.sleep(0.25 + 0.6 * attempt)
                    call_fish_tts(spoken, ref_id, mp3_path, api_key, model)
                    samples = load_audio_mono(mp3_path, tempo=FISH_TEMPO)
                    samples, trim_s = trim_silence(samples)
                    return (f'fish:{model}', samples, trim_s)
                except urllib.error.HTTPError as exc:
                    err_body = exc.read().decode('utf-8', errors='replace')[:120]
                    print(f'note: line {li} fish({model}) HTTP {exc.code}: {err_body}', flush=True)
                    if exc.code in (401, 402, 403):
                        break  # Do not retry auth/quota exhaustion on same model
                except Exception as exc:
                    print(f'note: line {li} fish({model}) error: {exc}', flush=True)

    # Graceful local/gTTS fallback only if Fish Audio quota/network failed
    try:
        samples = synth_gtts(raw_line, mp3_path)
        samples, trim_s = trim_silence(samples)
        return ('gtts', samples, trim_s)
    except Exception:
        samples = synth_kokoro_hi(raw_line)
        samples, trim_s = trim_silence(samples)
        return ('kokoro', samples, trim_s)


def main() -> None:
    lines = json.load(open('script.json', encoding='utf-8'))
    repl = json.load(open('captions.json', encoding='utf-8')) if os.path.exists('captions.json') else {}
    os.makedirs('audio', exist_ok=True)
    os.makedirs('web', exist_ok=True)
    if not lines:
        raise RuntimeError('script.json is empty')

    api_key = os.environ.get('FISH_API_KEY', '').strip()
    if not api_key:
        print('warning: FISH_API_KEY missing in environment; falling back to gTTS/Kokoro', flush=True)

    voice_map = load_voice_map(len(lines))
    jobs = [(i, lines[i], voice_map[i], api_key) for i in range(len(lines))]

    with ThreadPoolExecutor(max_workers=max(1, FISH_WORKERS)) as pool:
        results = list(pool.map(synth_one_line, jobs))

    whisper_model = get_whisper_model()
    chunks = []
    meta = []
    all_words = []
    t_cursor = 0.0

    for li, (raw_line, (used_backend, samples, _)) in enumerate(zip(lines, results)):
        wav_path = f'audio/line_{li:02d}.wav'
        sf.write(wav_path, samples, SR)
        line_dur = len(samples) / SR
        bounds = whisper_line_bounds(whisper_model, samples)

        disp_line = raw_line
        for k, v in repl.items():
            disp_line = disp_line.replace(k, v)
        disp_tokens = disp_line.split()

        line_words = align_line_words(disp_tokens, bounds, 0.0, t_cursor, line_dur)
        for w in line_words:
            w['line'] = li
            all_words.append(w)

        gap = GAP + (0.12 if li == 0 or raw_line.rstrip().endswith(('?', '!', '।')) else 0.0)
        chunks.append(samples)
        chunks.append(np.zeros(int(gap * SR), dtype=np.float32))

        meta.append({
            'i': li,
            'text': raw_line,
            'start': round(t_cursor, 3),
            'dur': round(line_dur, 3),
            'end': round(t_cursor + line_dur + gap, 3),
            'backend': used_backend,
            'bounds_count': len(bounds),
        })
        t_cursor += line_dur + gap

    vo = np.concatenate(chunks) if chunks else np.zeros(SR, dtype=np.float32)
    sf.write('audio/vo_fish.wav', vo, SR)
    shutil.copy('audio/vo_fish.wav', 'audio/vo.wav')
    json.dump(meta, open('audio/lines.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    json.dump(all_words, open('audio/words_new.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    shutil.copy('audio/words_new.json', 'audio/words_ref.json')
    json.dump(
        {'anchors': [[0.0, 0.0], [round(t_cursor, 3), round(t_cursor, 3)]], 'old_end': round(t_cursor, 3), 'new_end': round(t_cursor, 3)},
        open('audio/warp.json', 'w', encoding='utf-8'),
    )

    with open('web/words.js', 'w', encoding='utf-8') as f:
        f.write('const WORDS=' + json.dumps(all_words, ensure_ascii=False) + ';')
    with open('web/lines.js', 'w', encoding='utf-8') as f:
        f.write('const LINES=' + json.dumps(meta, ensure_ascii=False) + f';const TOTAL_VO_DUR={t_cursor:.3f};')
    with open('web/warp.js', 'w', encoding='utf-8') as f:
        f.write('window.WARP=null;')

    counts: dict[str, int] = {}
    for m in meta:
        counts[m['backend']] = counts.get(m['backend'], 0) + 1
    print(f'TTS ({counts}) total {len(vo)/SR:.2f}s, {len(all_words)} words')


if __name__ == '__main__':
    main()
