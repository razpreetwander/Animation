import json
import os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100
LINES = json.load(open('audio/lines.json', encoding='utf-8')) if os.path.exists('audio/lines.json') else []
DUR = (LINES[-1].get('end', LINES[-1]['start'] + LINES[-1]['dur'] + 0.15) if LINES else 45.0) + 0.65
N = int(DUR * SR)
rng = np.random.default_rng(13)


def T(n):
    return np.arange(n) / SR


def L_start(idx, fallback=0.0):
    return LINES[idx]['start'] if idx < len(LINES) else fallback


def place(buf, x, at, g=1.0):
    i = int(at * SR)
    j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf) or j <= i:
        return
    buf[i:j] += x[:j - i] * g


def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], 'band')
    return signal.lfilter(b, a, x)


def lp(x, f, order=2):
    b, a = signal.butter(order, min(f / (SR / 2), 0.99), 'low')
    return signal.lfilter(b, a, x)


def hp(x, f, order=2):
    b, a = signal.butter(order, min(f / (SR / 2), 0.99), 'high')
    return signal.lfilter(b, a, x)


def whoosh(dur=0.3, up=True):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    t = T(n)
    lo, hi = bp(x, 220, 1100), bp(x, 1400, 5800)
    k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.4


def thud(f0=58, dur=0.5, g=1.0):
    n = int(dur * SR)
    t = T(n)
    f = f0 * (1 + 1.45 * np.exp(-t * 25))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8.5)
    x += lp(rng.standard_normal(n), 720) * np.exp(-t * 36) * 0.55
    return x * g


def chime(f=1420, dur=0.7):
    n = int(dur * SR)
    t = T(n)
    return (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 7) * np.minimum(1, t / 0.003) * 0.45


def riser(dur=2.4):
    n = int(dur * SR)
    t = T(n)
    f = 190 * (2 ** (t / dur * 2.4))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.28 + bp(rng.standard_normal(n), 750, 4800) * 0.28 * (t / dur)
    return x * (t / dur) ** 2


def heartbeat():
    out = np.zeros(int(0.5 * SR))
    place(out, thud(54, 0.16, 0.9), 0.0)
    place(out, thud(48, 0.2, 0.7), 0.16)
    return out


def midi(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def pad_chord(ms, dur, g=1.0, cutoff=820):
    if dur <= 0.1:
        return np.zeros(1)
    n = int(dur * SR)
    t = T(n)
    x = np.zeros(n)
    for m in ms:
        for d in (-0.004, 0.0, 0.004):
            ph = np.cumsum(midi(m) * (1 + d) * (1 + 0.002 * np.sin(2 * np.pi * 4.5 * t))) / SR
            x += 2 * (ph % 1) - 1
    x = lp(x / (len(ms) * 3), cutoff)
    e = np.minimum(1, t / 0.4) * np.minimum(1, (dur - t) / 0.4)
    return x * e * g


def pluck_note(m, dur=0.55, g=1.0):
    n = int(dur * SR)
    t = T(n)
    f = midi(m)
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 8)) * np.exp(-t * 6.5)
    return x * np.minimum(1, t / 0.004) * g * 0.4


sfx = np.zeros(N)
music = np.zeros(N)

for i in range(1, min(9, len(LINES))):
    place(sfx, whoosh(0.26, up=(i % 2 == 1)), max(0.0, L_start(i) - 0.11), 0.34)

# Dramatic SFX cues
place(sfx, chime(1480, 0.6), L_start(0) + 0.25, 0.4)     # Monitor power on
place(sfx, chime(1680, 0.5), L_start(1) + 0.2, 0.42)     # Photo scans
place(sfx, heartbeat(), L_start(3) + 0.2, 0.5)           # Panic
place(sfx, thud(52, 0.6, 1.0), L_start(5) + 0.42, 0.85)  # Blast doors slam!
place(sfx, chime(1860, 0.8), L_start(5) + 1.5, 0.55)     # SUBJECT NUMBER 13 alert
place(sfx, riser(2.2), max(0.0, L_start(6) - 0.8), 0.42) # Truth reveal tension
place(sfx, heartbeat(), L_start(7) + 0.3, 0.52)          # 12 missing guests
place(sfx, thud(50, 0.8, 1.0), DUR - 0.85, 0.72)         # Final cliffhanger hit

# Dark thriller underscore throughout
place(music, pad_chord((45, 51, 57, 61), DUR, 0.52, 820), 0.0)
t = 0.2
notes = [45, 45, 48, 46, 45, 52, 48, 46]
k = 0
while t < DUR - 0.4:
    place(music, pluck_note(notes[k % len(notes)], 0.5, 0.65), t)
    t += 0.62
    k += 1
music = lp(music, 5500)

vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1:
    vo = vo.mean(1)
if vsr != SR:
    vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 85)
envv = lp(np.abs(signal.hilbert(vo)), 20)
gain = np.where(envv > 0.15, (0.15 / np.maximum(envv, 1e-6)) ** 0.4, 1.0)
vo = vo * gain
vo = vo / (np.max(np.abs(vo)) + 1e-9) * 0.9

VO = np.zeros(N)
VO[:min(N, len(vo))] = vo[:N]
venv = lp(np.abs(VO), 6)
vtrack = np.clip(venv / 0.05, 0, 1)
duck = 1.0 - 0.55 * vtrack

mixL = VO * 1.0 + music * 0.24 * duck + sfx * 0.68
out = np.stack([mixL, mixL.copy()], 1)
fade = np.ones(N)
fl = int(0.45 * SR)
fade[-fl:] = np.linspace(1, 0, fl)
out *= fade[:, None]
pk = np.max(np.abs(out)) + 1e-9
out = out / pk * 0.89
sf.write('audio/mix.wav', out, SR)
print('done audio/mix.wav', out.shape)
