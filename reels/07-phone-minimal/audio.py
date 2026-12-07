import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(707)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 3, (50, 57, 62, 65), 680, 0.36, [50, 57, 62, 69], 0.50),   # Dm geometric intrigue
    (3, 6, (53, 60, 64, 67), 780, 0.42, [53, 60, 64, 67], 0.40),   # Fmaj9 rising future wealth
    (6, 8, (48, 55, 58, 63), 650, 0.46, [48, 55, 58, 55], 0.34),   # Cm11 2:00 AM warning
    (8, 11, (47, 52, 54, 59), 740, 0.48, [47, 54, 59, 64], 0.42),  # Bm7 paradox shock
])

for idx, fn in [
    (1, lambda: K.ping(1760, 0.55, 0.55)),
    (3, lambda: K.boom(rng, 45, 0.9, 0.85)),
    (3, lambda: K.glitch(rng, 0.25, 0.5)),
    (4, lambda: K.coins(rng, 0.75, 0.48)),
    (6, lambda: K.ping(1520, 0.5, 0.6)),
    (6, lambda: K.riser(rng, 1.5, 0.5)),
    (7, lambda: K.knock(rng, 3, 0.85)),
    (8, lambda: K.heartbeat(rng, 0.7)),
    (9, lambda: K.glitch(rng, 0.35, 0.6)),
    (9, lambda: K.boom(rng, 40, 1.0, 0.85)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.21, sfx_gain=0.46)
