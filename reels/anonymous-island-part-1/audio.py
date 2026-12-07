import json
import os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100
LINES = json.load(open('audio/lines.json', encoding='utf-8')) if os.path.exists('audio/lines.json') else []
DUR = (LINES[-1].get('end', LINES[-1]['start'] + LINES[-1]['dur'] + 0.15) if LINES else 61.3) + 0.65
N = int(DUR * SR)
rng = np.random.default_rng(7)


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


def whoosh(dur=0.34, up=True):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    t = T(n)
    lo, hi = bp(x, 220, 1100), bp(x, 1400, 5800)
    k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.4


def thud(f0=62, dur=0.45, g=1.0):
    n = int(dur * SR)
    t = T(n)
    f = f0 * (1 + 1.4 * np.exp(-t * 25))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    x += lp(rng.standard_normal(n), 700) * np.exp(-t * 36) * 0.55
    return x * g


def chime(f=1320, dur=0.9):
    n = int(dur * SR)
    t = T(n)
    return (
        np.sin(2 * np.pi * f * t)
        + 0.45 * np.sin(2 * np.pi * f * 2.01 * t)
        + 0.25 * np.sin(2 * np.pi * f * 3 * t)
    ) * np.exp(-t * 5.5) * np.minimum(1, t / 0.003) * 0.5


def sparkle_sfx():
    out = np.zeros(int(0.8 * SR))
    for i, f in enumerate([1568, 1976, 2349, 3136]):
        place(out, chime(f, 0.55) * 0.5, i * 0.055)
    return out


def pop(f=560):
    n = int(0.11 * SR)
    t = T(n)
    fr = f * (1 + 2 * t * 9)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 42)


def radar_ping(f=1180, dur=0.7):
    n = int(dur * SR)
    t = T(n)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 7.5) * np.minimum(1, t / 0.005) * 0.45


def waves(dur):
    n = int(dur * SR)
    t = T(n)
    x = lp(rng.standard_normal(n), 680, 2)
    return x * (0.45 + 0.55 * np.sin(2 * np.pi * t / 3.8) ** 2) * 0.4


def riser(dur=2.6):
    n = int(dur * SR)
    t = T(n)
    f = 180 * (2 ** (t / dur * 2.4))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.28 + bp(rng.standard_normal(n), 700, 4800) * 0.28 * (t / dur)
    return x * (t / dur) ** 2


def heartbeat():
    out = np.zeros(int(0.5 * SR))
    place(out, thud(54, 0.16, 0.9), 0.0)
    place(out, thud(48, 0.2, 0.7), 0.16)
    return out


def midi(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def pad_chord(ms, dur, g=1.0, cutoff=950):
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
    e = np.minimum(1, t / 0.45) * np.minimum(1, (dur - t) / 0.45)
    return x * e * g


def pluck_note(m, dur=0.55, g=1.0):
    n = int(dur * SR)
    t = T(n)
    f = midi(m)
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 8)) * np.exp(-t * 6.5)
    return x * np.minimum(1, t / 0.004) * g * 0.4


# ---------------- SFX & Music Layers ----------------
sfx = np.zeros(N)
music = np.zeros(N)

# Whip transition whooshes between shots
for i in range(1, min(13, len(LINES))):
    place(sfx, whoosh(0.28, up=(i % 2 == 1)), max(0.0, L_start(i) - 0.12), 0.32)

# Story-beat SFX cues
place(sfx, radar_ping(1180, 0.8), L_start(0) + 0.25, 0.45)
place(sfx, thud(72, 0.35), L_start(0) + L_start(1) * 0.48 if len(LINES) > 1 else 2.5, 0.4)
place(sfx, chime(1560, 0.7), L_start(1) + 0.3, 0.35)
place(sfx, pop(640), L_start(2) + 0.6, 0.45)
place(sfx, sparkle_sfx(), L_start(2) + (LINES[2]['dur'] * 0.5 if len(LINES) > 2 else 2.4), 0.45)
place(sfx, waves(LINES[3]['dur'] if len(LINES) > 3 else 3.2), L_start(3), 0.35)
place(sfx, sparkle_sfx(), L_start(4) + 0.2, 0.45)
place(sfx, thud(56, 0.6, 1.0), L_start(6), 0.7)           # Sudden ominous shift!
place(sfx, radar_ping(1480, 0.5), L_start(7) + 0.4, 0.5)   # Wristband pulse!
place(sfx, pop(440), L_start(8) + 0.3, 0.4)
place(sfx, chime(880, 0.9), L_start(10) + 0.15, 0.5)       # Announcement chime
place(sfx, riser(2.4), max(0.0, L_start(12) - 1.8), 0.42)  # Tension build to host
place(sfx, heartbeat(), L_start(11) + 0.5, 0.45)
place(sfx, heartbeat(), L_start(12) + 0.2, 0.5)
place(sfx, thud(52, 0.8, 1.1), DUR - 0.85, 0.75)           # Cliffhanger hit

# Act 1 (0 -> L3): Mysterious curiosity pad + sparse plucks
t_act1_end = L_start(3, 17.0)
place(music, pad_chord((45, 52, 57, 60), t_act1_end, 0.42, 850), 0.0)
t = 0.2
notes1 = [57, 60, 64, 62, 57, 60, 65, 64]
k = 0
while t < t_act1_end - 0.4:
    place(music, pluck_note(notes1[k % len(notes1)], 0.6, 0.55), t)
    t += 0.65
    k += 1

# Act 2 (L3 -> L6): Warm paradise major lift
t_act2_start = t_act1_end
t_act2_end = L_start(6, 28.0)
place(music, pad_chord((48, 55, 60, 64), t_act2_end - t_act2_start, 0.45, 1200), t_act2_start)
t = t_act2_start + 0.1
notes2 = [60, 64, 67, 72, 71, 67, 64, 67]
k = 0
while t < t_act2_end - 0.3:
    place(music, pluck_note(notes2[k % len(notes2)], 0.5, 0.65), t)
    t += 0.48
    k += 1

# Act 3 (L6 -> End): Dark suspense pad + low bass pulses
t_act3_start = t_act2_end
place(music, pad_chord((45, 51, 57, 61), DUR - t_act3_start, 0.5, 780), t_act3_start)
t = t_act3_start + 0.15
k = 0
while t < DUR - 0.5:
    place(music, pluck_note([45, 45, 48, 46][k % 4], 0.5, 0.65), t)
    t += 0.72
    k += 1
music = lp(music, 5500)

# ---------------- Mix with Voiceover ----------------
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
