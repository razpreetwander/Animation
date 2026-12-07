import json
import os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100
LINES = json.load(open('audio/lines.json', encoding='utf-8')) if os.path.exists('audio/lines.json') else []
DUR = (LINES[-1].get('end', LINES[-1]['start'] + LINES[-1]['dur'] + 0.15) if LINES else 1080.0) + 1.4
N = int(DUR * SR)
rng = np.random.default_rng(5151)


def T(n):
    return np.arange(n, dtype=np.float32) / SR


def L_start(idx, fallback=0.0):
    return float(LINES[idx]['start']) if idx < len(LINES) else fallback


def L_end(idx, fallback=0.0):
    return float(LINES[idx]['end']) if idx < len(LINES) else fallback


def place(buf, x, at, g=1.0):
    i = int(at * SR)
    j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf) or j <= i:
        return
    buf[i:j] += (x[:j - i] * g).astype(np.float32)


def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], 'band')
    return signal.lfilter(b, a, x).astype(np.float32)


def lp(x, f, order=2):
    b, a = signal.butter(order, min(f / (SR / 2), 0.99), 'low')
    return signal.lfilter(b, a, x).astype(np.float32)


def hp(x, f, order=2):
    b, a = signal.butter(order, min(f / (SR / 2), 0.99), 'high')
    return signal.lfilter(b, a, x).astype(np.float32)


def midi(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))


def synth_whoosh(dur=0.26, up=True):
    n = int(dur * SR)
    x = rng.standard_normal(n).astype(np.float32)
    t = T(n)
    lo, hi = bp(x, 220, 950), bp(x, 1250, 5200)
    k = np.linspace(0.0, 1.0, n, dtype=np.float32) if up else np.linspace(1.0, 0.0, n, dtype=np.float32)
    e = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.4
    return (lo * (1.0 - k) + hi * k) * e * 1.1


def synth_jet(dur=1.45, g=0.65):
    n = int(dur * SR)
    t = T(n)
    x = rng.standard_normal(n).astype(np.float32)
    sweep = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.3
    roar = lp(x, 420) * 0.65 + bp(x, 700, 3200) * (1.0 - np.clip(t / dur, 0.0, 1.0) * 0.5) * 0.45
    doppler = np.sin(2.0 * np.pi * np.cumsum(310.0 * (1.18 - 0.36 * t / dur)) / SR) * 0.14
    return (roar + doppler) * sweep * g


def synth_ping(f=1240, dur=0.75, g=0.55):
    n = int(dur * SR)
    t = T(n)
    y = np.sin(2.0 * np.pi * f * t) + 0.35 * np.sin(2.0 * np.pi * f * 1.5 * t) * np.exp(-t * 6.0)
    return y * np.exp(-t * 4.8) * np.minimum(1.0, t / 0.004) * g * 0.48


def synth_shutter(dur=0.18, g=0.62):
    n = int(dur * SR)
    t = T(n)
    c1 = bp(rng.standard_normal(n).astype(np.float32), 1400, 5400) * np.exp(-t * 65.0)
    c2 = bp(rng.standard_normal(n).astype(np.float32), 1200, 4800) * np.exp(-np.maximum(0.0, t - 0.055) * 65.0) * (t >= 0.055)
    return (c1 + c2 * 0.8) * g


def synth_boom(f0=48, dur=0.9, g=0.72):
    n = int(dur * SR)
    t = T(n)
    f = f0 * (1.0 + 1.8 * np.exp(-t * 16.0))
    sub = np.sin(2.0 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.0)
    air = lp(rng.standard_normal(n).astype(np.float32), 640) * np.exp(-t * 11.0) * 0.55
    return (sub + air) * g


def synth_ufo_glow(dur=1.6, g=0.45):
    n = int(dur * SR)
    t = T(n)
    e = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.1
    vib = 1.0 + 0.014 * np.sin(2.0 * np.pi * 5.8 * t)
    y = (
        np.sin(2.0 * np.pi * 293.66 * np.cumsum(vib) / SR)
        + 0.65 * np.sin(2.0 * np.pi * 440.0 * np.cumsum(vib) / SR)
        + 0.40 * np.sin(2.0 * np.pi * 554.37 * np.cumsum(vib) / SR)
    )
    return (y / 2.0) * e * g


def synth_riser(dur=2.1):
    n = int(dur * SR)
    t = T(n)
    f = 150.0 * (2.0 ** (t / dur * 2.2))
    return (np.sin(2.0 * np.pi * np.cumsum(f) / SR) * 0.24 +
            bp(rng.standard_normal(n).astype(np.float32), 650, 4400) * 0.22 * (t / dur)) * (t / dur) ** 2


def pad_chord(ms, dur, g=0.44, cutoff=740):
    if dur <= 0.2:
        return np.zeros(1, dtype=np.float32)
    n = int(dur * SR)
    t = T(n)
    x = np.zeros(n, dtype=np.float32)
    for m in ms:
        f = midi(m)
        for d in (-0.0032, 0.0, 0.0032):
            ph = np.cumsum(f * (1.0 + d) * (1.0 + 0.0015 * np.sin(2.0 * np.pi * 3.6 * t))) / SR
            x += 2.0 * (ph % 1.0) - 1.0
    x = lp(x / (len(ms) * 3.0), cutoff)
    fade = min(0.9, dur * 0.25)
    e = np.minimum(1.0, t / fade) * np.minimum(1.0, (dur - t) / fade)
    return x * e * g


def build_pluck(m, dur=0.48):
    n = int(dur * SR)
    t = T(n)
    f = midi(m)
    x = (np.sin(2.0 * np.pi * f * t) + 0.28 * np.sin(2.0 * np.pi * 2.0 * f * t) * np.exp(-t * 7.5)) * np.exp(-t * 5.8)
    return (x * np.minimum(1.0, t / 0.004) * 0.30).astype(np.float32)


sfx = np.zeros(N, dtype=np.float32)
music = np.zeros(N, dtype=np.float32)

W_UP = synth_whoosh(0.24, True)
W_DN = synth_whoosh(0.24, False)
JET = synth_jet(1.4, 0.65)
PING = synth_ping(1260, 0.72, 0.55)
SHUT = synth_shutter(0.18, 0.65)
BOOM = synth_boom(48, 0.85, 0.68)
GLOW = synth_ufo_glow(1.55, 0.45)
RISER = synth_riser(2.0)

for i in range(1, len(LINES)):
    place(sfx, W_UP if i % 2 else W_DN, max(0.0, L_start(i) - 0.1), 0.22)

SFX_CUES = [
    (0, BOOM, 0.65),
    (4, GLOW, 0.50),
    (7, PING, 0.55),
    (9, GLOW, 0.45),
    (11, SHUT, 0.68),
    (15, SHUT, 0.75),
    (17, BOOM, 0.58),
    (21, RISER, 0.50),
    (25, PING, 0.52),
    (28, JET, 0.62),
    (32, PING, 0.48),
    (33, BOOM, 0.72),
    (35, JET, 0.72),
    (39, JET, 0.68),
    (43, JET, 0.60),
    (48, PING, 0.58),
    (51, JET, 0.65),
    (54, BOOM, 0.75),
    (55, GLOW, 0.52),
    (57, GLOW, 0.58),
    (59, PING, 0.62),
    (64, BOOM, 0.60),
    (65, GLOW, 0.50),
    (69, SHUT, 0.65),
    (73, JET, 0.55),
    (78, PING, 0.60),
    (83, BOOM, 0.65),
    (88, SHUT, 0.72),
    (90, PING, 0.55),
    (94, RISER, 0.52),
    (96, BOOM, 0.70),
    (100, PING, 0.58),
    (101, GLOW, 0.55),
    (103, BOOM, 0.68),
    (108, JET, 0.60),
    (114, GLOW, 0.48),
]
for idx, sprite, gain in SFX_CUES:
    if idx < len(LINES):
        at = L_start(idx) + (0.28 if sprite is not RISER else -0.35)
        place(sfx, sprite, max(0.0, at), gain)

# Atmospheric Mystery-Thriller + Sci-Fi Investigation Chord Arcs
ERA_CHORDS = [
    (0, 8,    (50, 53, 57, 64), 760, 0.44, [50, 57, 64, 57], 0.55),  # Area 51 Opening Intrigue (Dm9)
    (8, 20,   (48, 51, 55, 62), 720, 0.40, [48, 55, 62, 55], 0.52),  # 1947 Roswell Mystery (Cm9)
    (20, 28,  (45, 48, 52, 59), 660, 0.42, [45, 52, 59, 52], 0.48),  # Cold War & Groom Lake (Am9)
    (28, 48,  (50, 54, 57, 61), 840, 0.45, [50, 57, 61, 57], 0.40),  # U-2, A-12 Mach 3, MiGs (Driving Dmaj7)
    (48, 54,  (43, 46, 50, 57), 780, 0.44, [43, 50, 57, 50], 0.44),  # F-117 Stealth (Gm9)
    (54, 73,  (45, 48, 53, 60), 700, 0.42, [45, 53, 60, 53], 0.56),  # Bob Lazar & Myths (Am/F mystery)
    (73, 88,  (48, 52, 55, 59), 760, 0.40, [48, 55, 59, 55], 0.46),  # JANET & Camo Dudes (Cmaj7 radar pulse)
    (88, 94,  (45, 48, 52),     580, 0.36, [45, 48, 52, 48], 0.72),  # Kasza Court Scandal (Somber Am)
    (94, 106, (50, 55, 57, 62), 820, 0.46, [50, 57, 62, 57], 0.38),  # 2013 FOIA + 2019 Storm Area 51
    (106, 115,(48, 51, 55, 62), 740, 0.42, [48, 55, 62, 67], 0.58),  # Blue Book, Pentagon UAP & Finale
]

pluck_cache = {}
for s_lo, s_hi, chord, cutoff, gain, arp, step in ERA_CHORDS:
    if s_lo >= len(LINES):
        continue
    i0, i1 = s_lo, min(len(LINES), s_hi)
    t0 = L_start(i0)
    t1 = L_end(i1 - 1) if i1 == len(LINES) else L_start(i1)
    if t1 <= t0:
        continue
    place(music, pad_chord(chord, t1 - t0, gain, cutoff), t0)
    tp = t0 + 0.15
    k = 0
    while tp < t1 - 0.25:
        note = arp[k % len(arp)]
        if note not in pluck_cache:
            pluck_cache[note] = build_pluck(note, 0.48)
        place(music, pluck_cache[note], tp, 0.48)
        tp += step
        k += 1

music = lp(music, 5200)

vo, vsr = sf.read('audio/vo.wav')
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

VO = np.zeros(N, dtype=np.float32)
place(VO, vo, 0.0)
duck = 1.0 - 0.66 * np.clip(lp(np.abs(VO), 4.0) / 0.12, 0.0, 1.0)
L_ch = VO + music * 0.21 * duck + sfx * 0.42
R_ch = VO + music * 0.21 * duck + sfx * 0.40
mix = np.stack([L_ch, R_ch], 1).astype(np.float32)
pk = float(np.max(np.abs(mix)))
if pk > 0.94:
    mix *= 0.94 / pk
sf.write('audio/mix.wav', mix, SR)
print(f'done audio/mix.wav {mix.shape} ({DUR:.1f}s)')
