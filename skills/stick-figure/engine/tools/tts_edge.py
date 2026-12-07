#!/usr/bin/env python3
"""Generate multilingual (Hindi/Hinglish/English) voiceover + word timings.

Tries backends cleanly in order:
  1. edge-tts (Microsoft Edge Neural voice, e.g. hi-IN-MadhurNeural)
  2. gTTS (Google Indian Hindi TTS, tld='co.in', sped cleanly via ffmpeg atempo)
  3. Offline Kokoro ONNX fallback (hm_omega, lang='hi')

When exact WordBoundary events aren't available (e.g. gTTS or Kokoro fallback),
runs faster-whisper ('base', int8, cached in kit/models/whisper) per sentence
to extract true spoken word timings, with neighbor interpolation for mixed English words.

Run from a reel folder:
    python3 <engine>/tools/tts_edge.py [voice] [rate]
"""
import asyncio
import difflib
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import soundfile as sf

TOOLS = os.path.dirname(os.path.realpath(__file__))
KIT = os.path.realpath(os.path.join(TOOLS, '..', '..', '..', '..', 'kit'))
SR = 44100
GAP = 0.12
VOICE = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('EDGE_VOICE', 'hi-IN-MadhurNeural')
RATE = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('EDGE_RATE', '+12%')
GTTS_TEMPO = float(os.environ.get('GTTS_TEMPO', '1.16'))


def load_audio_mono(path: str, tempo: float = 1.0) -> np.ndarray:
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', path]
    if abs(tempo - 1.0) > 1e-3:
        cmd.extend(['-af', f'atempo={tempo:.3f}'])
    cmd.extend(['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'])
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def trim_silence(samples: np.ndarray) -> tuple[np.ndarray, float]:
    a = np.abs(samples)
    idx = np.where(a > 0.01)[0]
    if not len(idx):
        return samples, 0.0
    i0 = max(0, int(idx[0]) - int(0.02 * SR))
    i1 = min(len(samples), int(idx[-1]) + int(0.05 * SR))
    return samples[i0:i1], i0 / SR


async def try_edge_tts(text: str, mp3_path: str, voice: str, rate: str) -> list[dict]:
    import edge_tts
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


def synth_gtts(text: str, mp3_path: str) -> np.ndarray:
    from gtts import gTTS
    tts = gTTS(text=text, lang='hi', tld='co.in', slow=False)
    tts.save(mp3_path)
    return load_audio_mono(mp3_path, tempo=GTTS_TEMPO)


def synth_kokoro_hi(text: str, voice: str = 'hm_omega') -> np.ndarray:
    import tempfile
    import espeakng_loader
    from kokoro_onnx import EspeakConfig, Kokoro

    data = espeakng_loader.get_data_path()
    if len(data) > 100:
        short = os.path.join(tempfile.gettempdir(), 'kokoro-espeak-ng-data')
        if not os.path.exists(os.path.join(short, 'phontab')):
            shutil.rmtree(short, ignore_errors=True)
            shutil.copytree(data, short)
        data = short
    espeak = EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=data)
    k = Kokoro(os.path.join(KIT, 'models/kokoro-v1.0.onnx'), os.path.join(KIT, 'models/voices-v1.0.bin'), espeak_config=espeak)
    samples, sr = k.create(text, voice=voice, speed=1.1, lang='hi')
    if sr != SR:
        n = int(len(samples) * SR / sr)
        samples = np.interp(np.linspace(0, len(samples) - 1, n), np.arange(len(samples)), samples).astype(np.float32)
    return samples


def get_whisper_model():
    try:
        from faster_whisper import WhisperModel
        wdir = os.path.join(KIT, 'models', 'whisper')
        os.makedirs(wdir, exist_ok=True)
        model_name = os.environ.get('WHISPER_MODEL', 'base')
        return WhisperModel(model_name, device='cpu', compute_type='int8', cpu_threads=4, download_root=wdir)
    except Exception as exc:
        print(f'note: faster-whisper unavailable ({exc}), using proportional line timings')
        return None


def whisper_line_bounds(model, samples: np.ndarray) -> list[dict]:
    if model is None or len(samples) == 0:
        return []
    try:
        n16 = max(1, int(round(len(samples) * 16000 / SR)))
        audio_16k = np.interp(
            np.linspace(0.0, len(samples) - 1, n16),
            np.arange(len(samples)),
            samples,
        ).astype(np.float32)
        segments, _ = model.transcribe(audio_16k, language='hi', word_timestamps=True, vad_filter=False)
        bounds = []
        for seg in segments:
            for w in (seg.words or []):
                tok = w.word.strip()
                if tok:
                    bounds.append({'w': tok, 's': float(w.start), 'e': float(w.end)})
        return bounds
    except Exception as exc:
        print(f'note: whisper alignment skipped ({exc}); using weighted word timings', flush=True)
        return []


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


def align_line_words(
    display_tokens: list[str],
    bounds: list[dict],
    trim_s: float,
    line_start: float,
    line_dur: float,
) -> list[dict]:
    if not display_tokens:
        return []
    if len(bounds) < max(2, len(display_tokens) // 4):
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

    # If few exact matches (e.g. mixed script), anchor proportional progress to recognized word slots
    matched_count = sum(1 for x in starts if x is not None)
    if matched_count < max(2, len(display_tokens) // 3) and len(shifted) >= 2:
        for i in range(len(display_tokens)):
            if starts[i] is None:
                bi = min(len(shifted) - 1, round(i * (len(shifted) - 1) / max(1, len(display_tokens) - 1)))
                starts[i] = shifted[bi][1]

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


async def synth_edge_all(lines: list[str], voice: str, rate: str) -> tuple[str, list[tuple[np.ndarray, float, list[dict]]]]:
    sem = asyncio.Semaphore(2)

    async def one(li: int, text: str, retries: int = 2) -> tuple[np.ndarray, float, list[dict]]:
        mp3_path = f'audio/line_{li:02d}.mp3'
        last_err: Exception | None = None
        async with sem:
            if li > 0:
                await asyncio.sleep(0.18)
            for attempt in range(retries):
                try:
                    bounds = await asyncio.wait_for(try_edge_tts(text, mp3_path, voice, rate), timeout=15.0)
                    samples = await asyncio.to_thread(load_audio_mono, mp3_path)
                    samples, trim_s = trim_silence(samples)
                    return samples, trim_s, bounds
                except Exception as exc:
                    last_err = exc
                    if attempt + 1 < retries:
                        await asyncio.sleep(0.4 * (attempt + 1))
        raise last_err if last_err else RuntimeError(f'edge-tts failed on line {li}')

    first = await one(0, lines[0], retries=2)
    tasks = [asyncio.create_task(one(i, lines[i])) for i in range(1, len(lines))]
    try:
        rest = await asyncio.gather(*tasks)
    except Exception:
        for t in tasks:
            t.cancel()
        raise
    return 'edge', [first, *rest]


def synth_gtts_worker(args: tuple[int, str]) -> tuple[str, np.ndarray, float, list[dict]]:
    li, raw_line = args
    mp3_path = f'audio/line_{li:02d}.mp3'
    samples = synth_gtts(raw_line, mp3_path)
    samples, trim_s = trim_silence(samples)
    return ('gtts', samples, trim_s, [])


def main() -> None:
    lines = json.load(open('script.json', encoding='utf-8'))
    repl = json.load(open('captions.json', encoding='utf-8')) if os.path.exists('captions.json') else {}
    os.makedirs('audio', exist_ok=True)
    os.makedirs('web', exist_ok=True)
    if not lines:
        raise RuntimeError('script.json is empty')

    backend = os.environ.get('TTS_BACKEND', 'auto')  # auto | edge | gtts | kokoro
    synth_results: list[tuple[str, np.ndarray, float, list[dict]]] = []

    if backend in ('auto', 'edge'):
        try:
            used, items = asyncio.run(synth_edge_all(lines, VOICE, RATE))
            synth_results = [(used, s, tr, b) for s, tr, b in items]
        except Exception as exc:
            print(f'note: edge-tts failed ({exc}); falling back to gTTS/Kokoro', flush=True)
            backend = 'gtts'

    if not synth_results and backend == 'gtts':
        try:
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=8) as pool:
                synth_results = list(pool.map(synth_gtts_worker, enumerate(lines)))
        except Exception as exc:
            print(f'note: gTTS failed ({exc}); switching to offline Kokoro Hindi', flush=True)
            backend = 'kokoro'
            synth_results = []

    if not synth_results:
        for raw_line in lines:
            samples = synth_kokoro_hi(raw_line)
            samples, trim_s = trim_silence(samples)
            synth_results.append(('kokoro', samples, trim_s, []))

    whisper_model = None
    chunks = []
    meta = []
    all_words = []
    t_cursor = 0.0

    for li, (raw_line, (used_backend, samples, trim_s, bounds)) in enumerate(zip(lines, synth_results)):
        wav_path = f'audio/line_{li:02d}.wav'
        sf.write(wav_path, samples, SR)
        line_dur = len(samples) / SR

        if not bounds:
            if whisper_model is None:
                whisper_model = get_whisper_model()
            bounds = whisper_line_bounds(whisper_model, samples)
            bounds_trim = 0.0
        else:
            bounds_trim = trim_s

        disp_line = raw_line
        for k, v in repl.items():
            disp_line = disp_line.replace(k, v)
        disp_tokens = disp_line.split()

        line_words = align_line_words(disp_tokens, bounds, bounds_trim, t_cursor, line_dur)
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
    sf.write('audio/vo_edge.wav', vo, SR)
    shutil.copy('audio/vo_edge.wav', 'audio/vo.wav')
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

    print(f'TTS ({meta[0]["backend"] if meta else backend}) total {len(vo)/SR:.2f}s, {len(all_words)} words')
    for m in meta:
        print(f"  [{m['i']:02d}] {m['start']:.2f}s -> {m['end']:.2f}s ({m['backend']}, b={m['bounds_count']}) {m['text'][:50]}")


if __name__ == '__main__':
    main()
