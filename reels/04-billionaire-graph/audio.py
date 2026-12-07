import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(404)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 4, (52, 55, 59, 64), 600, 0.34, [52, 59, 64, 59], 0.65),   # Em solemn school struggle
    (4, 7, (50, 53, 57, 62), 780, 0.44, [50, 57, 62, 65], 0.42),   # Dm power convoy
    (7, 9, (53, 57, 60, 64), 920, 0.48, [53, 60, 64, 69], 0.30),   # Fmaj7 Billionaire climb
    (9, 11, (48, 51, 55, 62), 720, 0.44, [48, 55, 62, 55], 0.48),  # Cm9 Mom photo twist
])

for idx, fn in [
    (0, lambda: K.whoosh(rng, 0.3, True, 0.4)),
    (2, lambda: K.boom(rng, 68, 0.4, 0.55)),
    (4, lambda: K.boom(rng, 44, 0.9, 0.85)),
    (5, lambda: K.whoosh(rng, 0.35, True, 0.55)),
    (7, lambda: K.riser(rng, 1.5, 0.55)),
    (7, lambda: K.coins(rng, 0.85, 0.55)),
    (9, lambda: K.boom(rng, 40, 1.0, 0.9)),
    (9, lambda: K.shutter(rng, 0.65)),
    (10, lambda: K.whoosh(rng, 0.3, False, 0.5)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

# Counter tick flurry during $90B rise
t_rise = K.L_start(lines, 7, 30.0)
for k in range(14):
    K.place(sfx, K.tick(rng, 0.4), t_rise + k * 0.16, 0.7)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.44)
