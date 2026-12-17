#!/usr/bin/env python3
"""Procedural layered airport SFX mixed cleanly into public/<story>/bed_sfx.wav.

Places synchronized sound effects using resolved camera keys (keys.json) & word timings:
  - Camera hard-cut swishes (-19 dBFS) & camera move swishes (-27 dBFS)
  - Airport terrazzo footsteps during corridor walks (-22 dBFS)
  - Subtle wall clock ticks (-36 dBFS) in waiting & closing beats
  - Airport terminal PA chime ding on the Gate shift & zero-complaints reveal
  - Warning UI tones on complaints / kick impact punches on key beats
  - Soft warm terminal ambient bed (-42 dBFS)
"""
from __future__ import annotations

import json
import re
import sys
import wave
from pathlib import Path

import numpy as np
from scipy import signal

SR = 48000
ROOT = Path(__file__).resolve().parents[3]
STORY = sys.argv[1] if len(sys.argv) > 1 else 'houston-walk-trap'

tl = (ROOT / f'src/videos/{STORY}/timeline.ts').read_text(encoding='utf-8')
SHOT = json.loads(re.search(r'SHOT_REAL[^=]*=\s*(\{.*?\});', tl).group(1))
WORDS = json.loads(re.search(r'WORDS_REAL[^=]*=\s*(\[.*?\]);', tl, re.S).group(1))
keys_path = ROOT / f'data/{STORY}/keys.json'
KEYS_DOC = json.loads(keys_path.read_text(encoding='utf-8')) if keys_path.is_file() else {'keys': [], 'kicks': []}


def norm(s: str) -> str:
    return re.sub(r'[^a-z0-9\u0900-\u097f]', '', s.lower())


def w(shot: str, word: str, fallback: float = 0.0) -> float:
    nw = norm(word)
    a = float(SHOT.get(shot, 0.0))
    for x, s, _ in WORDS:
        if s >= a - 0.02 and norm(x) == nw:
            return float(s)
    return fallback


def read_wav(p: Path) -> np.ndarray:
    with wave.open(str(p), 'rb') as f:
        x = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float64) / 32768.0
        return x.reshape(-1, f.getnchannels())


rng = np.random.default_rng(29)


def make_swish(dur: float = 0.24, bright: float = 1.0) -> np.ndarray:
    n = int(dur * SR)
    t = np.arange(n) / SR
    noise = rng.standard_normal(n)
    b, a = signal.butter(2, [400 * bright / (SR / 2), 2800 * bright / (SR / 2)], 'band')
    f = signal.lfilter(b, a, noise)
    env = np.sin(np.pi * t / dur) ** 1.6
    s = f * env
    return s / max(1e-6, float(np.abs(s).max()))


def make_tick(accent: bool = False) -> np.ndarray:
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    f = 1650.0 if accent else 1320.0
    s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.3 * t)) * np.exp(-t * 85)
    return s / max(1e-6, float(np.abs(s).max()))


def make_footstep(soft: bool = False) -> np.ndarray:
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    thud = np.sin(2 * np.pi * (95 + 65 * np.exp(-t * 60)) * t) * np.exp(-t * 45)
    tap = signal.lfilter(*signal.butter(2, 1800 / (SR / 2), 'low'), rng.standard_normal(n)) * np.exp(-t * 70)
    s = thud * 0.7 + tap * (0.25 if soft else 0.45)
    return s / max(1e-6, float(np.abs(s).max()))


def make_chime(notes: tuple[float, ...] = (784.0, 988.0, 1175.0)) -> np.ndarray:
    d = 0.72
    n = int(d * SR)
    s = np.zeros(n)
    for idx, f in enumerate(notes):
        off = int(idx * 0.11 * SR)
        m = n - off
        t = np.arange(m) / SR
        tone = (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(2 * np.pi * f * 2.0 * t)) * np.exp(-t * 5.5) * np.minimum(1.0, t / 0.008)
        s[off:] += tone
    return s / max(1e-6, float(np.abs(s).max()))


def make_alert() -> np.ndarray:
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 520 * t) + 0.4 * np.sin(2 * np.pi * 780 * t)) * np.exp(-t * 14)
    return s / max(1e-6, float(np.abs(s).max()))


def make_punch() -> np.ndarray:
    n = int(0.26 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (45 + 115 * np.exp(-t * 36)) * t) * np.exp(-t * 14)
    snap = signal.lfilter(*signal.butter(2, 1600 / (SR / 2), 'low'), rng.standard_normal(n)) * np.exp(-t * 55)
    s = sub * 0.8 + snap * 0.35
    return s / max(1e-6, float(np.abs(s).max()))


bed_path = ROOT / f'public/{STORY}/bed.wav'
bed = read_wav(bed_path)
N = len(bed)
fx = np.zeros(N, dtype=np.float64)

# Soft terminal air ambience (-43 dBFS RMS)
amb = signal.lfilter(*signal.butter(2, 650 / (SR / 2), 'low'), rng.standard_normal(N))
amb /= max(1e-6, float(np.sqrt(np.mean(amb ** 2))))
fx += amb * (10.0 ** (-43.0 / 20.0))

ev: list[tuple[float, np.ndarray, float]] = []

# 1. Camera cut swishes & travel move swishes
takes = KEYS_DOC.get('keys', [])
for tk in takes[1:]:
    t_cut = float(tk['keys'][0]['t'])
    ev.append((max(0.0, t_cut - 0.1), make_swish(0.22, 1.1), -19.5))
for tk in takes:
    for kk in tk.get('keys', [])[1:]:
        if kk.get('move'):
            t_mv = float(kk['t']) - 0.1
            db = -31.0 if kk['move'] == 'dolly' else -27.0
            ev.append((max(0.0, t_mv), make_swish(0.26, 0.9), db))

# 2. Camera punch kicks
for q in KEYS_DOC.get('kicks', []):
    ev.append((float(q['t']), make_punch(), -11.0))

# 3. Wall clock ticks during waiting beats (claims..double) & finale (sting)
t_c0, t_c1 = float(SHOT.get('claims', 4.0)), float(SHOT.get('ask', 16.0))
tk = t_c0 + 0.25
idx_t = 0
while tk < t_c1:
    ev.append((tk, make_tick(idx_t % 2 == 0), -35.0))
    tk += 0.5
    idx_t += 1

# 4. Walking footsteps synced to [hook] & [walk]
t_w0, t_w1 = float(SHOT.get('walk', 25.0)), float(SHOT.get('yousee', 34.0))
tw = t_w0 + 0.15
step_idx = 0
while tw < t_w1 - 0.35:
    ev.append((tw, make_footstep(step_idx % 2 == 0), -23.0))
    tw += 0.36
    step_idx += 1

# 5. Airport PA chime & UI cues
ev.append((w('claims', 'शिकायतों', t_c0 + 2.0), make_alert(), -18.0))
ev.append((w('double', 'स्क्रीन', t_c0 + 9.0), make_alert(), -18.0))
ev.append((w('shift', 'अराइवल', float(SHOT.get('shift', 19.0)) + 0.5), make_chime((784.0, 988.0)), -15.5))
ev.append((w('walk', 'बैग', t_w1 - 2.0), make_chime((784.0, 988.0, 1175.0)), -14.5))
ev.append((w('sting', 'आठ', t_w1 + 6.0), make_tick(True), -18.0))

for t_ev, samp, db in ev:
    i0 = int(t_ev * SR)
    if i0 < 0 or i0 >= N:
        continue
    n = min(len(samp), N - i0)
    fx[i0 : i0 + n] += samp[:n] * (10.0 ** (db / 20.0))

out = bed + fx[:, None]
peak = float(np.abs(out).max())
if peak > 0.94:
    out *= 0.94 / peak

out_wav = ROOT / f'public/{STORY}/bed_sfx.wav'
with wave.open(str(out_wav), 'wb') as f:
    f.setnchannels(out.shape[1])
    f.setsampwidth(2)
    f.setframerate(SR)
    f.writeframes((out * 32767).astype(np.int16).tobytes())

print(f'SFX READY: {out_wav} ({len(ev)} hits, peak={float(np.abs(out).max()):.3f})')
