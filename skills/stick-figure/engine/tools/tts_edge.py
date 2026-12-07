#!/usr/bin/env python3
"""Generate multilingual (Hindi/Hinglish/English) voiceover + exact word timings with edge-tts.

Run from a reel folder:
    python3 <engine>/tools/tts_edge.py [voice] [rate]

Defaults: voice='hi-IN-MadhurNeural', rate='+10%'.
Writes:
  audio/line_XX.mp3, audio/vo_edge.wav, audio/vo.wav, audio/lines.json,
  audio/words_new.json, audio/words_ref.json,
  web/words.js, web/lines.js, web/warp.js
"""
import asyncio
import difflib
import json
import os
import re
import shutil
import subprocess
import sys

import edge_tts
import numpy as np
import soundfile as sf

SR = 44100
GAP = 0.12
VOICE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('EDGE_VOICE', 'hi-IN-MadhurNeural')
RATE = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('EDGE_RATE', '+12%')


async def synth_line(text: str, mp3_path: str, voice: str, rate: str) -> list[dict]:
    comm = edge_tts.Communicate(text, voice=voice, rate=rate, boundary='WordBoundary')
    bounds = []
    with open(mp3_path, 'wb') as f:
        async for chunk in comm.stream():
            ctype = chunk.get('type')
            if ctype == 'audio':
                f.write(chunk['data'])
            elif ctype == 'WordBoundary':
                s = chunk['offset'] / 10_000_000.0
                d = chunk['duration'] / 10_000_000.0
                bounds.append({'w': chunk['text'], 's': s, 'e': s + d})
    return bounds


def load_mp3_mono(mp3_path: str) -> np.ndarray:
    raw = subprocess.run(
        ['ffmpeg', '-v', 'error', '-y', '-i', mp3_path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def norm_tok(w: str) -> str:
    return re.sub(r'[^\w]', '', w.lower(), flags=re.UNICODE)


def distribute_words(tokens: list[str], t0: float, dur: float) -> list[tuple[str, float, float]]:
    weights = [max(2, len(norm_tok(w)) + (3 if w.endswith(('।', '.', '?', '!', ',')) else 0)) for w in tokens]
    total_w = sum(weights) or 1
    out = []
    cur = t0
    for w, wt in zip(tokens, weights):
        wdur = dur * (wt / total_w)
        out.append((w, cur, cur + wdur))
        cur += wdur
    return out


def align_line_words(display_tokens: list[str], bounds: list[dict], trim_s: float, line_start: float, line_dur: float) -> list[dict]:
    if not display_tokens:
        return []
    if len(bounds) < max(2, len(display_tokens) // 3):
        dist = distribute_words(display_tokens, line_start, line_dur)
        return [{'w': w, 's': round(s, 3), 'e': round(min(line_start + line_dur, e), 3)} for w, s, e in dist]

    shifted = []
    for b in bounds:
        s = max(0.0, b['s'] - trim_s)
        e = max(s + 0.05, b['e'] - trim_s)
        shifted.append([b['w'], line_start + min(s, line_dur), line_start + min(e, line_dur)])

    A = [norm_tok(x[0]) for x in shifted]
    S = [norm_tok(w) for w in display_tokens]
    sm = difflib.SequenceMatcher(a=S, b=A, autojunk=False)
    starts: list[float | None] = [None] * len(display_tokens)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            starts[blk.a + k] = shifted[blk.b + k][1]

    for i in range(len(display_tokens)):
        if starts[i] is None:
            lo = next((j for j in range(i - 1, -1, -1) if starts[j] is not None), None)
            hi = next((j for j in range(i + 1, len(display_tokens)) if starts[j] is not None), None)
            if lo is not None and hi is not None:
                starts[i] = starts[lo] + (starts[hi] - starts[lo]) * (i - lo) / (hi - lo)
            elif lo is not None:
                step = max(0.12, (line_start + line_dur - starts[lo]) / max(1, len(display_tokens) - lo))
                starts[i] = starts[lo] + step
            else:
                starts[i] = line_start

    out = []
    line_end = line_start + line_dur
    for i, w in enumerate(display_tokens):
        s = starts[i] if starts[i] is not None else line_start
        e = starts[i + 1] if i + 1 < len(display_tokens) and starts[i + 1] is not None else line_end
        out.append({'w': w, 's': round(s, 3), 'e': round(min(max(e, s + 0.08), s + 1.2), 3)})
    return out


def main() -> None:
    lines = json.load(open('script.json', encoding='utf-8'))
    repl = json.load(open('captions.json', encoding='utf-8')) if os.path.exists('captions.json') else {}
    os.makedirs('audio', exist_ok=True)
    os.makedirs('web', exist_ok=True)

    chunks = []
    meta = []
    all_words = []
    t_cursor = 0.0

    for li, raw_line in enumerate(lines):
        mp3_path = f'audio/line_{li:02d}.mp3'
        bounds = asyncio.run(synth_line(raw_line, mp3_path, VOICE, RATE))
        samples = load_mp3_mono(mp3_path)

        a = np.abs(samples)
        idx = np.where(a > 0.01)[0]
        if len(idx):
            i0 = max(0, int(idx[0]) - int(0.02 * SR))
            i1 = min(len(samples), int(idx[-1]) + int(0.05 * SR))
            samples = samples[i0:i1]
            trim_s = i0 / SR
        else:
            trim_s = 0.0

        line_dur = len(samples) / SR
        sf.write(f'audio/line_{li:02d}.wav', samples, SR)

        disp_line = raw_line
        for k, v in repl.items():
            disp_line = disp_line.replace(k, v)
        disp_tokens = disp_line.split()

        line_words = align_line_words(disp_tokens, bounds, trim_s, t_cursor, line_dur)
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
            'bounds_count': len(bounds),
        })
        t_cursor += line_dur + gap

    vo = np.concatenate(chunks) if chunks else np.zeros(SR, dtype=np.float32)
    sf.write('audio/vo_edge.wav', vo, SR)
    shutil.copy('audio/vo_edge.wav', 'audio/vo.wav')
    json.dump(meta, open('audio/lines.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    json.dump(all_words, open('audio/words_new.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    shutil.copy('audio/words_new.json', 'audio/words_ref.json')
    json.dump({'anchors': [[0.0, 0.0], [round(t_cursor, 3), round(t_cursor, 3)]], 'old_end': round(t_cursor, 3), 'new_end': round(t_cursor, 3)},
              open('audio/warp.json', 'w', encoding='utf-8'))

    with open('web/words.js', 'w', encoding='utf-8') as f:
        f.write('const WORDS=' + json.dumps(all_words, ensure_ascii=False) + ';')
    with open('web/lines.js', 'w', encoding='utf-8') as f:
        f.write('const LINES=' + json.dumps(meta, ensure_ascii=False) + f';const TOTAL_VO_DUR={t_cursor:.3f};')
    with open('web/warp.js', 'w', encoding='utf-8') as f:
        f.write('window.WARP=null;')

    print(f'{VOICE} ({RATE}) total {len(vo)/SR:.2f}s, {len(all_words)} words')
    for m in meta:
        print(f"  [{m['i']:02d}] {m['start']:.2f}s -> {m['end']:.2f}s (bounds={m['bounds_count']}) {m['text'][:55]}")


if __name__ == '__main__':
    main()
