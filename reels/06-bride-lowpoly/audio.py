import sys
from pathlib import Path
import numpy as np

KIT = Path(__file__).resolve().parents[2] / 'kit'
sys.path.insert(0, str(KIT))
import sfx as K  # noqa: E402

lines = K.load_lines()
dur = (lines[-1].get('end', 52.0) if lines else 52.0) + 1.0
n = int(dur * K.SR)
rng = K.make_rng(606)
sfx = np.zeros(n, dtype=np.float32)
music = np.zeros(n, dtype=np.float32)

K.apply_chord_arcs(music, lines, [
    (0, 2, (57, 61, 64, 68), 720, 0.36, [57, 64, 68, 73], 0.56),   # Romantic Amaj7 Manor
    (2, 5, (53, 56, 60, 65), 620, 0.42, [53, 60, 65, 60], 0.50),   # Haunting Fm 1926 photo
    (5, 9, (50, 53, 57, 61), 580, 0.46, [50, 57, 61, 57], 0.40),   # Whispering Dm(maj7) curse
    (9, 11, (40, 44, 47, 52), 460, 0.50, [40, 47, 52, 47], 0.55),  # Pitch black power outage
])

K.place(sfx, K.wind(rng, max(6.0, dur * 0.45), 480, 0.24), 8.0, 0.7)

for idx, fn in [
    (0, lambda: K.chime(1560, 0.8, 0.4)),
    (2, lambda: K.shutter(rng, 0.5)),
    (3, lambda: K.boom(rng, 44, 0.9, 0.8)),
    (5, lambda: K.heartbeat(rng, 0.7)),
    (6, lambda: K.tick(rng, 0.55)),
    (8, lambda: K.riser(rng, 1.5, 0.5)),
    (9, lambda: K.glitch(rng, 0.3, 0.65)),
    (9, lambda: K.boom(rng, 36, 1.2, 0.95)),
    (10, lambda: K.whoosh(rng, 0.35, False, 0.48)),
]:
    t = K.L_start(lines, idx, idx * 4.5)
    K.place(sfx, fn(), t, 0.9)

K.mix_and_export(dur, sfx, music, music_gain=0.22, sfx_gain=0.45)
