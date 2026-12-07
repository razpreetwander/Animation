import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(101)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 3, (45, 48, 52, 59), 640, 0.38, [45, 52, 59, 52], 0.56),   # Am9 Cold waking shock
    (3, 6, (43, 46, 50, 57), 700, 0.44, [43, 50, 57, 50], 0.44),   # Gm9 Precinct interrogation
    (6, 9, (48, 51, 55, 62), 780, 0.48, [48, 55, 62, 55], 0.34),   # Cm9 Double-you crime photo
    (9, 11, (45, 48, 53, 60), 720, 0.44, [45, 53, 60, 53], 0.48),  # Dark suspense CTA
])

for idx, fn in [
    (0, lambda: K.boom(rng, 46, 0.8, 0.75)),
    (1, lambda: K.tick(rng, 0.5)),
    (2, lambda: K.heartbeat(rng, 0.7)),
    (3, lambda: K.ping(1040, 0.65, 0.5)),
    (4, lambda: K.whoosh(rng, 0.35, True, 0.5)),
    (5, lambda: K.shutter(rng, 0.55)),
    (6, lambda: K.riser(rng, 1.5, 0.55)),
    (7, lambda: K.boom(rng, 38, 1.0, 0.9)),
    (8, lambda: K.glitch(rng, 0.28, 0.55)),
    (8, lambda: K.heartbeat(rng, 0.8)),
    (10, lambda: K.whoosh(rng, 0.32, False, 0.45)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.45)
