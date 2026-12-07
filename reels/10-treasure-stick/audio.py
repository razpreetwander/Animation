import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(1010)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 4, (50, 57, 60, 64), 680, 0.36, [50, 57, 60, 57], 0.55),   # Dusty attic Dm7 mystery
    (4, 6, (53, 57, 60, 67), 820, 0.44, [53, 60, 67, 64], 0.38),   # Mountain expedition Fadd9
    (6, 8, (55, 59, 62, 67), 900, 0.46, [55, 62, 67, 71], 0.34),   # Treasure cavern Gmaj
    (8, 11, (48, 51, 55, 60), 660, 0.48, [48, 55, 60, 55], 0.48),  # 1940s photo twist Cm
])

for idx, fn in [
    (0, lambda: K.shutter(rng, 0.45)),
    (2, lambda: K.whoosh(rng, 0.3, True, 0.45)),
    (4, lambda: K.whoosh(rng, 0.35, True, 0.5)),
    (5, lambda: K.boom(rng, 46, 0.9, 0.78)),
    (6, lambda: K.coins(rng, 0.9, 0.6)),
    (6, lambda: K.chime(1980, 0.9, 0.45)),
    (7, lambda: K.whoosh(rng, 0.32, False, 0.45)),
    (8, lambda: K.boom(rng, 75, 0.45, 0.6)),
    (9, lambda: K.heartbeat(rng, 0.75)),
    (9, lambda: K.boom(rng, 40, 1.0, 0.85)),
    (10, lambda: K.riser(rng, 1.4, 0.5)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.45)
