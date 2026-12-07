#!/usr/bin/env python3
"""Shared procedural BGM & SFX synthesis toolkit for X SUPREME reels (runs in kit/.venv)."""
from __future__ import annotations

import json
import os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100


def load_lines(path: str = 'audio/lines.json') -> list[dict]:
    if not os.path.exists(path):
        return []
    return json.load(open(path, encoding='utf-8'))


def T(n: int) -> np.ndarray:
    return np.arange(max(0, int(n)), dtype=np.float32) / SR


def L_start(lines: list[dict], idx: int, fallback: float = 0.0) -> float:
    return float(lines[idx]['start']) if 0 <= idx < len(lines) else fallback


def L_end(lines: list[dict], idx: int, fallback: float = 0.0) -> float:
    return float(lines[idx]['end']) if 0 <= idx < len(lines) else fallback


def place(buf: np.ndarray, x: np.ndarray, at: float, g: float = 1.0) -> None:
    i = int(round(at * SR))
    j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf) or j <= i:
        return
    buf[i:j] += (x[:j - i] * g).astype(np.float32)


def bp(x: np.ndarray, lo: float, hi: float, order: int = 2) -> np.ndarray:
    lo_n = max(1e-4, min(lo / (SR / 2), 0.95))
    hi_n = max(lo_n + 1e-4, min(hi / (SR / 2), 0.99))
    b, a = signal.butter(order, [lo_n, hi_n], 'band')
    return signal.lfilter(b, a, x).astype(np.float32)


def lp(x: np.ndarray, f: float, order: int = 2) -> np.ndarray:
    b, a = signal.butter(order, max(1e-4, min(f / (SR / 2), 0.99)), 'low')
    return signal.lfilter(b, a, x).astype(np.float32)


def hp(x: np.ndarray, f: float, order: int = 2) -> np.ndarray:
    b, a = signal.butter(order, max(1e-4, min(f / (SR / 2), 0.99)), 'high')
    return signal.lfilter(b, a, x).astype(np.float32)


def midi(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def make_rng(seed: int = 42) -> np.random.Generator:
    return np.random.default_rng(seed)


def whoosh(rng: np.random.Generator, dur: float = 0.28, up: bool = True, g: float = 1.0) -> np.ndarray:
    n = int(dur * SR)
    x = rng.standard_normal(n).astype(np.float32)
    t = T(n)
    lo, hi = bp(x, 220, 950), bp(x, 1250, 5400)
    k = np.linspace(0.0, 1.0, n, dtype=np.float32) if up else np.linspace(1.0, 0.0, n, dtype=np.float32)
    e = np.sin(np.pi * np.clip(t / max(dur, 1e-4), 0.0, 1.0)) ** 1.4
    return (lo * (1.0 - k) + hi * k) * e * 1.15 * g


def boom(rng: np.random.Generator, f0: float = 48.0, dur: float = 0.85, g: float = 0.8) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    f = f0 * (1.0 + 1.9 * np.exp(-t * 16.0))
    sub = np.sin(2.0 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.8)
    air = lp(rng.standard_normal(n).astype(np.float32), 580) * np.exp(-t * 11.0) * 0.5
    return (sub + air).astype(np.float32) * g


def ping(f: float = 1320.0, dur: float = 0.7, g: float = 0.5) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    y = np.sin(2.0 * np.pi * f * t) + 0.35 * np.sin(2.0 * np.pi * f * 1.5 * t) * np.exp(-t * 6.0)
    return (y * np.exp(-t * 5.0) * np.minimum(1.0, t / 0.004)).astype(np.float32) * g * 0.5


def tick(rng: np.random.Generator, g: float = 0.55) -> np.ndarray:
    n = int(0.05 * SR)
    t = T(n)
    c = hp(rng.standard_normal(n).astype(np.float32), 2800) * np.exp(-t * 180.0) * 0.8
    b = np.sin(2.0 * np.pi * 2200.0 * t) * np.exp(-t * 130.0) * 0.35
    return (c + b).astype(np.float32) * g


def heartbeat(rng: np.random.Generator, g: float = 0.65) -> np.ndarray:
    out = np.zeros(int(0.85 * SR), dtype=np.float32)
    place(out, boom(rng, 56.0, 0.28, 0.85), 0.0)
    place(out, boom(rng, 50.0, 0.28, 0.65), 0.22)
    return out * g


def shutter(rng: np.random.Generator, g: float = 0.6) -> np.ndarray:
    n = int(0.18 * SR)
    t = T(n)
    c1 = bp(rng.standard_normal(n).astype(np.float32), 1400, 5400) * np.exp(-t * 65.0)
    c2 = bp(rng.standard_normal(n).astype(np.float32), 1200, 4800) * np.exp(-np.maximum(0.0, t - 0.055) * 65.0) * (t >= 0.055)
    return (c1 + c2 * 0.8).astype(np.float32) * g


def riser(rng: np.random.Generator, dur: float = 2.2, g: float = 0.55) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    k = np.clip(t / max(dur, 1e-4), 0.0, 1.0)
    f = 180.0 * (2.0 ** (k * 2.4))
    y = np.sin(2.0 * np.pi * np.cumsum(f) / SR) * 0.28 + bp(rng.standard_normal(n).astype(np.float32), 700, 5200) * 0.28 * k
    return (y * (k ** 1.8) * np.minimum(1.0, (dur - t) / 0.05)).astype(np.float32) * g


def phone_ring(dur: float = 0.9, g: float = 0.55) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    trill = 0.5 + 0.5 * np.sin(2.0 * np.pi * 22.0 * t)
    bell = np.sin(2.0 * np.pi * 1180.0 * t) + 0.55 * np.sin(2.0 * np.pi * 1520.0 * t)
    env = np.minimum(1.0, t / 0.02) * np.minimum(1.0, (dur - t) / 0.05)
    return (bell * trill * env * 0.45).astype(np.float32) * g


def chime(f: float = 1760.0, dur: float = 0.85, g: float = 0.45) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    y = np.sin(2.0 * np.pi * f * t) + 0.45 * np.sin(2.0 * np.pi * f * 2.01 * t) + 0.25 * np.sin(2.0 * np.pi * f * 3.0 * t)
    return (y * np.exp(-t * 5.5) * np.minimum(1.0, t / 0.004) * 0.45).astype(np.float32) * g


def glitch(rng: np.random.Generator, dur: float = 0.24, g: float = 0.5) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    raw = hp(rng.standard_normal(n).astype(np.float32), 1800)
    gate = (np.sin(2.0 * np.pi * 38.0 * t) > 0.1).astype(np.float32)
    fm = np.sin(2.0 * np.pi * (420.0 + 360.0 * np.sign(np.sin(2.0 * np.pi * 19.0 * t))) * t) * 0.35
    return ((raw * gate * 0.7 + fm) * np.sin(np.pi * t / max(dur, 1e-4))).astype(np.float32) * g


def coins(rng: np.random.Generator, dur: float = 0.8, g: float = 0.5) -> np.ndarray:
    out = np.zeros(int(dur * SR), dtype=np.float32)
    for k in range(7):
        f = 2400.0 + float(rng.integers(0, 1400))
        place(out, chime(f, 0.32, 0.55), k * 0.065)
    return out * g


def knock(rng: np.random.Generator, count: int = 3, g: float = 0.75) -> np.ndarray:
    out = np.zeros(int((count * 0.24 + 0.4) * SR), dtype=np.float32)
    for k in range(count):
        place(out, boom(rng, 105.0, 0.16, 0.85), k * 0.22)
    return out * g


def wind(rng: np.random.Generator, dur: float = 6.0, cutoff: float = 540.0, g: float = 0.25) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    x = bp(rng.standard_normal(n).astype(np.float32), 120, cutoff)
    lfo = 0.45 + 0.55 * np.sin(2.0 * np.pi * t / 3.8) ** 2
    env = np.minimum(1.0, t / 0.8) * np.minimum(1.0, (dur - t) / 0.8)
    return (x * lfo * env * 1.4).astype(np.float32) * g


def pad_chord(notes_midi: tuple[int, ...], dur: float, gain: float = 0.45, cutoff: float = 760.0) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    out = np.zeros(n, dtype=np.float32)
    for k, m in enumerate(notes_midi):
        f = midi(m)
        w = np.sin(2.0 * np.pi * f * t) + 0.22 * np.sin(2.0 * np.pi * f * 2.0 * t + k * 0.4)
        w += 0.12 * np.sin(2.0 * np.pi * (f * 1.004) * t)
        out += w * (0.34 if k == 0 else 0.24)
    env = np.minimum(1.0, t / 0.45) * np.minimum(1.0, np.maximum(0.0, (dur - t)) / 0.45)
    return (lp(out, cutoff) * env * gain).astype(np.float32)


def build_pluck(note_midi: int, dur: float = 0.48) -> np.ndarray:
    n = int(dur * SR)
    t = T(n)
    f = midi(note_midi)
    y = np.sin(2.0 * np.pi * f * t) + 0.35 * np.sin(2.0 * np.pi * f * 2.0 * t) * np.exp(-t * 9.0)
    return (y * np.exp(-t * 5.8) * np.minimum(1.0, t / 0.004) * 0.28).astype(np.float32)


def apply_chord_arcs(
    music: np.ndarray,
    lines: list[dict],
    arcs: list[tuple[int, int, tuple[int, ...], float, float, list[int], float]],
) -> None:
    pluck_cache: dict[int, np.ndarray] = {}
    for s_lo, s_hi, chord, cutoff, gain, arp, step in arcs:
        if s_lo >= len(lines):
            continue
        i0, i1 = s_lo, min(len(lines), s_hi)
        t0 = L_start(lines, i0)
        t1 = L_end(lines, i1 - 1) if i1 == len(lines) else L_start(lines, i1)
        if t1 <= t0 + 0.1:
            continue
        place(music, pad_chord(chord, t1 - t0, gain, cutoff), t0)
        if arp:
            tp = t0 + 0.15
            k = 0
            while tp < t1 - 0.25:
                note = arp[k % len(arp)]
                if note not in pluck_cache:
                    pluck_cache[note] = build_pluck(note, 0.46)
                place(music, pluck_cache[note], tp, 0.45)
                tp += step
                k += 1


def mix_and_export(
    dur: float,
    sfx: np.ndarray,
    music: np.ndarray,
    vo_path: str = 'audio/vo.wav',
    out_path: str = 'audio/mix.wav',
    music_gain: float = 0.22,
    sfx_gain: float = 0.44,
    music_cutoff: float = 5200.0,
) -> None:
    n = len(sfx)
    music_f = lp(music, music_cutoff)
    vo, vsr = sf.read(vo_path)
    if vo.ndim > 1:
        vo = vo.mean(1)
    vo = vo.astype(np.float32)
    if vsr != SR:
        vo = signal.resample_poly(vo, SR, vsr).astype(np.float32)
    vo = hp(vo, 85)
    envv = lp(np.abs(vo), 18) * 1.45
    gain = np.where(envv > 0.15, (0.15 / np.maximum(envv, 1e-6)) ** 0.4, 1.0).astype(np.float32)
    vo = vo * gain
    vo = vo / (np.max(np.abs(vo)) + 1e-9) * 0.9

    VO = np.zeros(n, dtype=np.float32)
    place(VO, vo, 0.0)
    duck = 1.0 - 0.66 * np.clip(lp(np.abs(VO), 4.0) / 0.12, 0.0, 1.0)
    L_ch = VO + music_f * music_gain * duck + sfx * sfx_gain
    R_ch = VO + music_f * music_gain * duck + sfx * (sfx_gain * 0.94)
    mix = np.stack([L_ch, R_ch], 1).astype(np.float32)
    pk = float(np.max(np.abs(mix)))
    if pk > 0.94:
        mix *= 0.94 / pk
    sf.write(out_path, mix, SR)
    print(f'done {out_path} {mix.shape} ({dur:.2f}s)')
