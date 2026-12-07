import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(1111)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 3, (53, 57, 60, 64), 820, 0.38, [53, 60, 64, 67], 0.50),   # Mansion grandeur Fmaj7
    (3, 5, (55, 59, 62, 67), 860, 0.42, [55, 62, 67, 71], 0.48),   # Warm Lily bicycle memory G6
    (5, 7, (45, 48, 52, 57), 600, 0.44, [45, 52, 57, 52], 0.62),   # Sad hospital bed Am
    (7, 11, (48, 51, 55, 62), 760, 0.48, [48, 55, 62, 55], 0.38),  # $4B reading & box shock Cm9
])

for idx, fn in [
    (0, lambda: K.chime(1560, 0.75, 0.45)),
    (3, lambda: K.chime(1980, 0.65, 0.4)),
    (5, lambda: K.heartbeat(rng, 0.68)),
    (6, lambda: K.ping(1480, 0.9, 0.48)),
    (7, lambda: K.boom(rng, 44, 0.9, 0.82)),
    (8, lambda: K.shutter(rng, 0.5)),
    (9, lambda: K.riser(rng, 1.3, 0.52)),
    (9, lambda: K.glitch(rng, 0.25, 0.55)),
    (10, lambda: K.whoosh(rng, 0.32, False, 0.48)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.44)
