import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(303)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 2, (57, 60, 64, 67), 680, 0.38, [57, 64, 67, 64], 0.58),   # Humble Am7 warmth
    (2, 5, (53, 57, 60, 64), 760, 0.42, [53, 60, 64, 69], 0.48),   # Fmaj7 Moon awe
    (5, 8, (50, 53, 57, 64), 800, 0.44, [50, 57, 64, 60], 0.42),   # Dm9 Secret company
    (8, 11, (49, 52, 56, 61), 880, 0.48, [49, 56, 61, 68], 0.36),  # C#m7 Twist & CTA
])

for idx, fn in [
    (0, lambda: K.whoosh(rng, 0.35, True, 0.45)),
    (2, lambda: K.shutter(rng, 0.45)),
    (3, lambda: K.boom(rng, 46, 0.85, 0.65)),
    (4, lambda: K.chime(1480, 0.8, 0.45)),
    (5, lambda: K.chime(2240, 0.55, 0.45)),
    (7, lambda: K.ping(1180, 0.6, 0.55)),
    (8, lambda: K.glitch(rng, 0.25, 0.5)),
    (9, lambda: K.riser(rng, 1.6, 0.5)),
    (9, lambda: K.boom(rng, 42, 1.0, 0.85)),
    (10, lambda: K.whoosh(rng, 0.32, False, 0.5)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.23, sfx_gain=0.44)
