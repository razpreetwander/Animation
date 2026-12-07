import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(909)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 3, (57, 60, 64, 69), 720, 0.36, [57, 64, 69, 64], 0.54),   # Calm boarding school Am7
    (3, 5, (50, 53, 57, 62), 620, 0.42, [50, 57, 62, 57], 0.45),   # Deep basement stairs Dm
    (5, 8, (53, 57, 60, 64), 860, 0.48, [53, 60, 64, 69], 0.36),   # Glowing underground city Fmaj7
    (8, 11, (48, 52, 55, 60), 700, 0.48, [48, 55, 60, 55], 0.48),  # Emotional 15-yr wait Cmaj7
])

for idx, fn in [
    (0, lambda: K.chime(1400, 0.55, 0.38)),
    (1, lambda: K.tick(rng, 0.5)),
    (2, lambda: K.chime(2350, 0.5, 0.45)),
    (3, lambda: K.boom(rng, 60, 0.65, 0.72)),
    (4, lambda: K.riser(rng, 1.4, 0.48)),
    (5, lambda: K.chime(1760, 0.9, 0.55)),
    (5, lambda: K.boom(rng, 45, 0.9, 0.8)),
    (7, lambda: K.heartbeat(rng, 0.72)),
    (9, lambda: K.boom(rng, 40, 1.0, 0.85)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.45)
