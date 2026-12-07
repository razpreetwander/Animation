import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(505)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 4, (45, 52, 57, 60), 620, 0.36, [45, 52, 57, 52], 0.56),   # Minimalist Am pulse
    (4, 7, (45, 48, 53, 59), 690, 0.42, [45, 53, 59, 53], 0.42),   # Tense Fmaj7#11 clock dread
    (7, 9, (44, 48, 51, 55), 600, 0.46, [44, 51, 55, 51], 0.32),   # Unavoidable convergence G#/Cm
    (9, 11, (40, 47, 52, 55), 540, 0.48, [40, 47, 55, 52], 0.50),  # Grave cold stillness Em
])

# Subtle hypnotic clock ticks during premonition buildup
t_clock = K.L_start(lines, 5, 22.0)
t_end = K.L_start(lines, 9, 44.0)
tp = t_clock
while tp < t_end:
    K.place(sfx, K.tick(rng, 0.35), tp, 0.65)
    tp += 0.55 if tp < K.L_start(lines, 7, 32.0) else 0.38

for idx, fn in [
    (0, lambda: K.chime(1320, 0.7, 0.38)),
    (2, lambda: K.coins(rng, 0.7, 0.42)),
    (5, lambda: K.riser(rng, 1.8, 0.52)),
    (6, lambda: K.boom(rng, 44, 0.95, 0.85)),
    (7, lambda: K.heartbeat(rng, 0.7)),
    (9, lambda: K.boom(rng, 38, 1.1, 0.9)),
    (9, lambda: K.chime(880, 1.0, 0.4)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.44)
