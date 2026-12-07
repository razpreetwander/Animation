import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(808)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 4, (50, 57, 62, 65), 600, 0.36, [50, 57, 65, 57], 0.62),   # Desolate empty city Dm9
    (4, 6, (48, 55, 60, 64), 680, 0.40, [48, 55, 64, 55], 0.55),   # Lonely wandering Cmaj7
    (6, 9, (45, 48, 52, 59), 780, 0.48, [45, 52, 59, 64], 0.36),   # Day 17 TV static wake Am9
    (9, 11, (43, 46, 50, 57), 740, 0.48, [43, 50, 57, 50], 0.44),  # Chilling question Gm9
])

K.place(sfx, K.wind(rng, max(8.0, dur * 0.55), 420, 0.22), 1.5, 0.65)

for idx, fn in [
    (0, lambda: K.whoosh(rng, 0.35, True, 0.4)),
    (2, lambda: K.ping(1120, 0.55, 0.45)),
    (3, lambda: K.ping(980, 0.55, 0.45)),
    (6, lambda: K.glitch(rng, 0.38, 0.65)),
    (6, lambda: K.boom(rng, 42, 0.95, 0.9)),
    (7, lambda: K.heartbeat(rng, 0.72)),
    (8, lambda: K.riser(rng, 1.4, 0.52)),
    (9, lambda: K.boom(rng, 38, 1.1, 0.9)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.21, sfx_gain=0.45)
