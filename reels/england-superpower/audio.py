import json
import os
import numpy as np
import soundfile as sf
from scipy import signal

SR = 44100
LINES = json.load(open('audio/lines.json', encoding='utf-8')) if os.path.exists('audio/lines.json') else []
DUR = (LINES[-1].get('end', LINES[-1]['start'] + LINES[-1]['dur'] + 0.15) if LINES else 900.0) + 1.2
N = int(DUR * SR)
rng = np.random.default_rng(1066)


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


def synth_whoosh(dur=0.28, up=True):
    n = int(dur * SR)
    x = rng.standard_normal(n).astype(np.float32)
    t = T(n)
    lo, hi = bp(x, 220, 1000), bp(x, 1200, 5200)
    k = np.linspace(0.0, 1.0, n, dtype=np.float32) if up else np.linspace(1.0, 0.0, n, dtype=np.float32)
    e = np.sin(np.pi * np.clip(t / dur, 0.0, 1.0)) ** 1.5
    return (lo * (1.0 - k) + hi * k) * e * 1.15


def synth_cannon(f0=54, dur=0.75, g=1.0):
    n = int(dur * SR)
    t = T(n)
    f = f0 * (1.0 + 2.1 * np.exp(-t * 18.0))
    sub = np.sin(2.0 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5)
    blast = lp(rng.standard_normal(n).astype(np.float32), 950) * np.exp(-t * 14.0) * 0.75
    return (sub + blast) * g


def synth_bell(f=980, dur=0.85, g=1.0):
    n = int(dur * SR)
    t = T(n)
    y = (np.sin(2.0 * np.pi * f * t) + 0.45 * np.sin(2.0 * np.pi * f * 2.02 * t) * np.exp(-t * 4.0))
    return y * np.exp(-t * 5.2) * np.minimum(1.0, t / 0.004) * g * 0.42


def synth_clang(dur=0.35, g=0.6):
    n = int(dur * SR)
    t = T(n)
    y = (
        np.sin(2.0 * np.pi * 1120 * t)
        + 0.7 * np.sin(2.0 * np.pi * 1690 * t)
        + 0.4 * np.sin(2.0 * np.pi * 2430 * t)
    ) * np.exp(-t * 13.0)
    return (y + bp(rng.standard_normal(n).astype(np.float32), 2000, 6000) * np.exp(-t * 40.0) * 0.4) * g


def synth_stamp(dur=0.28, g=0.8):
    n = int(dur * SR)
    t = T(n)
    return (np.sin(2.0 * np.pi * 110 * np.exp(-t * 14) * t) * np.exp(-t * 16.0) +
            bp(rng.standard_normal(n).astype(np.float32), 400, 1800) * np.exp(-t * 32.0) * 0.45) * g


def synth_riser(dur=2.2):
    n = int(dur * SR)
    t = T(n)
    f = 160.0 * (2.0 ** (t / dur * 2.1))
    return (np.sin(2.0 * np.pi * np.cumsum(f) / SR) * 0.25 +
            bp(rng.standard_normal(n).astype(np.float32), 700, 4200) * 0.22 * (t / dur)) * (t / dur) ** 2


def pad_chord(ms, dur, g=0.45, cutoff=760):
    if dur <= 0.2:
        return np.zeros(1, dtype=np.float32)
    n = int(dur * SR)
    t = T(n)
    x = np.zeros(n, dtype=np.float32)
    for m in ms:
        f = midi(m)
        for d in (-0.0035, 0.0, 0.0035):
            ph = np.cumsum(f * (1.0 + d) * (1.0 + 0.0018 * np.sin(2.0 * np.pi * 4.2 * t))) / SR
            x += 2.0 * (ph % 1.0) - 1.0
    x = lp(x / (len(ms) * 3.0), cutoff)
    fade = min(0.8, dur * 0.25)
    e = np.minimum(1.0, t / fade) * np.minimum(1.0, (dur - t) / fade)
    return x * e * g


def build_pluck(m, dur=0.5):
    n = int(dur * SR)
    t = T(n)
    f = midi(m)
    x = (np.sin(2.0 * np.pi * f * t) + 0.32 * np.sin(2.0 * np.pi * 2.0 * f * t) * np.exp(-t * 8.0)) * np.exp(-t * 6.5)
    return (x * np.minimum(1.0, t / 0.004) * 0.32).astype(np.float32)


sfx = np.zeros(N, dtype=np.float32)
music = np.zeros(N, dtype=np.float32)

# Pre-render SFX sprites once for fast placement across all 91 documentary chapters
W_UP = synth_whoosh(0.24, True)
W_DN = synth_whoosh(0.24, False)
CANNON = synth_cannon(52, 0.72, 0.72)
THUD = synth_cannon(68, 0.42, 0.55)
CLANG = synth_clang(0.32, 0.42)
STAMP = synth_stamp(0.26, 0.65)
CHIME = synth_bell(1320, 0.85, 0.52)
TOLL = synth_bell(440, 1.4, 0.48)
RISER = synth_riser(2.0)

# Subtle whip-cut whooshes on major scene shifts
for i in range(1, len(LINES)):
    place(sfx, W_UP if i % 2 else W_DN, max(0.0, L_start(i) - 0.1), 0.24)

# Exact historical beat SFX synced to script line timings
for idx, sprite, gain in [
    (0, CHIME, 0.42),      # Opening hook spotlight
    (10, CANNON, 0.65),    # 1066 claimants
    (12, CLANG, 0.55),     # Hastings battle
    (13, STAMP, 0.6),      # Domesday Book seal
    (16, STAMP, 0.7),      # 1215 Magna Carta signed
    (21, CLANG, 0.55),     # Agincourt / 100 Years War
    (23, TOLL, 0.7),       # 1348 Black Death toll
    (26, CLANG, 0.5),      # War of the Roses / Bosworth
    (29, THUD, 0.65),      # 1534 Split from Rome
    (32, CANNON, 0.55),    # Mary Rose navy
    (37, CHIME, 0.48),     # Drake's Spanish gold
    (39, RISER, 0.55),     # 130-ship Spanish Armada approaches
    (42, CANNON, 0.75),    # Armada cannon broadside
    (43, CANNON, 0.8),     # Fire-ships & Gravelines
    (46, STAMP, 0.65),     # Dec 31 1600 East India Company Charter
    (51, TOLL, 0.65),      # Somber slave trade toll
    (53, THUD, 0.78),      # 1649 Charles I executed
    (55, STAMP, 0.7),      # 1689 Bill of Rights
    (57, CHIME, 0.58),     # 1694 Bank of England
    (58, CHIME, 0.62),     # 1707 Union Jack / Great Britain
    (60, CANNON, 0.75),    # 1757 Plassey
    (64, CANNON, 0.65),    # 1776 America rebels
    (66, THUD, 0.55),      # Industrial machine looms start
    (69, CHIME, 0.55),     # 1851 Crystal Palace
    (74, CANNON, 0.85),    # 1805 Trafalgar naval battle
    (76, CANNON, 0.78),    # 1815 Waterloo defeat of Napoleon
    (77, CHIME, 0.55),     # Pax Britannica peak
    (79, CANNON, 0.68),    # 1839 Opium War
    (80, THUD, 0.72),      # 1857 crushing revolt
    (81, TOLL, 0.72),      # 1943 Bengal Famine somber toll
    (84, CHIME, 0.72),     # 1947 India Independence
    (87, RISER, 0.55),     # The promised One Secret reveal
    (88, CHIME, 0.65),     # Institutional Rule of Law revealed
    (90, TOLL, 0.45),      # Reflective conclusion
]:
    if idx < len(LINES):
        at = L_start(idx) + (0.25 if sprite is not RISER else -0.4)
        place(sfx, sprite, max(0.0, at), gain)

# Evolving era-coded orchestral pads & rhythmic documentary pulse
ERA_CHORDS = [
    (0, 10, (50, 53, 57, 62), 780, 0.42, [50, 57, 53, 57], 0.55),   # Hook + Early Britain (D min)
    (10, 23, (48, 51, 55, 60), 760, 0.42, [48, 55, 51, 55], 0.52),  # 1066, Magna Carta, Wars (C min)
    (23, 27, (45, 48, 52), 540, 0.38, [45, 48, 45, 52], 0.85),      # Black Death (Low A min somber)
    (27, 39, (45, 48, 52, 57), 820, 0.42, [45, 52, 57, 52], 0.48),  # Tudors + Elizabeth Intrigue
    (39, 47, (43, 47, 50, 55), 880, 0.48, [43, 50, 55, 50], 0.38),  # Armada climax (Urgent G min)
    (47, 59, (48, 52, 55, 60), 760, 0.40, [48, 55, 60, 55], 0.58),  # Trade, Slave Toll, Parliament (C maj)
    (59, 77, (50, 54, 57, 62), 860, 0.44, [50, 57, 62, 57], 0.42),  # Empire, Industry, Trafalgar (D maj)
    (77, 86, (45, 48, 52, 57), 680, 0.40, [45, 52, 48, 52], 0.65),  # Pax Britannica -> Decline (A min)
    (86, len(LINES), (48, 52, 55, 60), 820, 0.46, [48, 55, 60, 64], 0.55),  # Rule of Law finale (Warm C maj)
]

pluck_cache = {}
for _, _, chord, cutoff, gain, arp, step in ERA_CHORDS:
    if _ >= len(LINES):
        continue
    i0, i1 = _, min(len(LINES), __)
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
        place(music, pluck_cache[note], tp, 0.52)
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
envv = lp(np.abs(signal.hilbert(vo)).astype(np.float32), 18)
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
