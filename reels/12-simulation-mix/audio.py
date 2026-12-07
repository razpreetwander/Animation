import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 54.0) if lines else 54.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(1212)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 3, (45, 52, 57, 60), 640, 0.36, [45, 52, 57, 60], 0.48),   # Dan Koe / Minimal / Graph Am7
    (3, 6, (53, 57, 60, 64), 800, 0.44, [53, 60, 64, 69], 0.38),   # Map / Kurzgesagt / Breakdown Fmaj7
    (6, 9, (50, 53, 57, 62), 780, 0.46, [50, 57, 62, 65], 0.34),   # Low-poly / Minecraft / Stick Dm9
    (9, 11, (48, 51, 55, 62), 880, 0.50, [48, 55, 62, 67], 0.30),  # Zach 3D Simulation Climax Cm9
])

for idx, fn in [
    (0, lambda: K.chime(1320, 0.7, 0.4)),
    (1, lambda: K.tick(rng, 0.5)),
    (2, lambda: K.glitch(rng, 0.3, 0.6)),
    (3, lambda: K.ping(1180, 0.55, 0.48)),
    (4, lambda: K.whoosh(rng, 0.36, True, 0.52)),
    (5, lambda: K.shutter(rng, 0.55)),
    (6, lambda: K.boom(rng, 45, 0.85, 0.8)),
    (7, lambda: K.coins(rng, 0.75, 0.5)),
    (8, lambda: K.riser(rng, 1.5, 0.55)),
    (9, lambda: K.boom(rng, 38, 1.1, 0.95)),
    (9, lambda: K.glitch(rng, 0.35, 0.65)),
    (10, lambda: K.whoosh(rng, 0.35, False, 0.52)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.92)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.46)
