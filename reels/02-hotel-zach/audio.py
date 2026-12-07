import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(202)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 2, (48, 55, 58, 63), 620, 0.38, [48, 55, 58, 55], 0.56),   # Late night lobby Cm9
    (2, 5, (45, 52, 56, 60), 580, 0.42, [45, 52, 56, 52], 0.50),   # 5 creepy hotel rules Am(maj7)
    (5, 8, (43, 50, 53, 58), 540, 0.48, [43, 50, 53, 50], 0.38),   # 12:00 AM phone whisper Gm7
    (8, 11, (40, 44, 47, 52), 500, 0.50, [40, 47, 52, 47], 0.42),  # Room 309 Day-1 shock
])

K.place(sfx, K.wind(rng, max(7.0, dur * 0.4), 380, 0.22), 2.0, 0.7)

for idx, fn in [
    (0, lambda: K.chime(1380, 0.6, 0.4)),
    (1, lambda: K.shutter(rng, 0.5)),
    (3, lambda: K.tick(rng, 0.5)),
    (5, lambda: K.phone_ring(1.05, 0.72)),
    (6, lambda: K.heartbeat(rng, 0.75)),
    (8, lambda: K.boom(rng, 42, 1.0, 0.9)),
    (9, lambda: K.riser(rng, 1.4, 0.55)),
    (9, lambda: K.glitch(rng, 0.28, 0.6)),
    (10, lambda: K.whoosh(rng, 0.35, False, 0.5)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.92)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.46)
