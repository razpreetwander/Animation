#!/usr/bin/env python3
"""Procedural BGM & cinematic chapter SFX mix for the Illuminati 2D Exotic Documentary."""
import os
import sys
import numpy as np

KIT = os.path.abspath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', 'kit'))
if KIT not in sys.path:
    sys.path.insert(0, KIT)

from sfx import (  # noqa: E402
    SR,
    L_end,
    L_start,
    apply_chord_arcs,
    boom,
    chime,
    coins,
    glitch,
    heartbeat,
    knock,
    load_lines,
    make_rng,
    mix_and_export,
    ping,
    place,
    riser,
    shutter,
    tick,
    whoosh,
    wind,
)


def main() -> None:
    lines = load_lines()
    rng = make_rng(1776)
    dur = (L_end(lines, len(lines) - 1, 1080.0) if lines else 1080.0) + 1.2
    n = int(dur * SR) + SR
    sfx = np.zeros(n, dtype=np.float32)
    music = np.zeros(n, dtype=np.float32)

    # Emotional chord progressions + melodic plucks per historical era & mood
    arcs = [
        # Intro & Ch 1: Midnight reel scroll + medieval devil mythology (D minor brooding)
        (0, 3, (38, 45, 50, 53), 680.0, 0.36, [50, 53, 57, 62, 57, 53], 0.92),
        (3, 6, (36, 43, 48, 51), 620.0, 0.34, [48, 51, 55, 60], 1.15),
        # Ch 2-4: 1776 Ingolstadt, Owl of Minerva, 1785 raids & Schwedenkiste (curious baroque)
        (6, 14, (45, 52, 57, 60), 820.0, 0.30, [57, 60, 64, 67, 64, 60], 0.85),
        (14, 18, (43, 50, 55, 58), 760.0, 0.34, [55, 58, 62, 67], 0.78),
        # Ch 5-7: French Revolution, Robison/Washington, $1 Great Seal (investigative)
        (18, 25, (41, 48, 53, 57), 780.0, 0.30, [53, 57, 60, 65], 0.90),
        (25, 29, (40, 47, 52, 55), 840.0, 0.31, [52, 55, 59, 64], 0.82),
        # Ch 8-10: Rothschild myth, Baphomet, Bohemian Grove & Bilderberg
        (29, 37, (38, 45, 50, 54), 660.0, 0.34, [50, 54, 57, 62], 1.05),
        (37, 41, (36, 43, 48, 52), 720.0, 0.35, [48, 52, 55, 59], 0.95),
        # Ch 11-16: Music industry, Jay-Z, Beyoncé, Rihanna, One-Eye, Black Eye Club
        (41, 52, (41, 48, 52, 56), 920.0, 0.32, [53, 56, 60, 63, 60, 56], 0.65),
        (52, 61, (43, 50, 53, 57), 860.0, 0.30, [55, 58, 62, 65], 0.72),
        # Ch 17-18: Skull & Bones, fake AI confessions
        (61, 67, (40, 47, 50, 55), 760.0, 0.32, [52, 55, 59, 62], 0.88),
        # Ch 19-20: CIA MK-Ultra & Monarch (cold tense dissonance)
        (67, 74, (37, 44, 49, 52), 620.0, 0.38, [49, 52, 55, 61], 0.70),
        # Ch 21-25: NWO, Central Banks, Epstein Files, Algorithmic control, Proof gap
        (74, 88, (38, 45, 50, 53), 740.0, 0.34, [50, 53, 57, 60], 0.82),
        # Ch 26-27: Psychology (Apophenia) & AI Deepfake Future + Outro resolution
        (88, 97, (45, 52, 56, 60), 880.0, 0.34, [57, 60, 64, 68], 0.68),
        (97, 102, (48, 55, 60, 64), 900.0, 0.30, [60, 64, 67, 72], 0.95),
    ]
    apply_chord_arcs(music, lines, arcs)

    # Atmospheric subtle wind on medieval / Bavaria / Bohemian Grove / Outro transitions
    for idx in (3, 10, 38, 70, 97):
        if idx < len(lines):
            place(sfx, wind(rng, dur=5.5, cutoff=480.0, g=0.18), L_start(lines, idx))

    # Chapter transition markers & beat-synced SFX cues
    chapter_starts = {
        0: 'ping',
        1: 'heartbeat',
        3: 'boom',
        6: 'chime',
        10: 'tick',
        14: 'knock',
        18: 'whoosh',
        21: 'whoosh',
        25: 'coins',
        29: 'coins',
        33: 'boom',
        37: 'wind_boom',
        41: 'riser',
        44: 'shutter',
        48: 'shutter',
        52: 'shutter',
        55: 'chime',
        58: 'heartbeat',
        61: 'knock',
        64: 'glitch',
        67: 'boom',
        71: 'glitch',
        74: 'whoosh',
        77: 'coins',
        80: 'heartbeat',
        84: 'tick',
        87: 'whoosh',
        90: 'ping',
        93: 'glitch',
        97: 'chime',
    }
    for li, cue in chapter_starts.items():
        if li >= len(lines):
            continue
        t = L_start(lines, li)
        if cue == 'boom':
            place(sfx, boom(rng, 46.0, 0.75, 0.55), t)
        elif cue == 'wind_boom':
            place(sfx, boom(rng, 52.0, 0.70, 0.50), t)
            place(sfx, chime(1046.5, 0.8, 0.28), t + 0.1)
        elif cue == 'heartbeat':
            place(sfx, heartbeat(rng, 0.55), t)
        elif cue == 'shutter':
            place(sfx, shutter(rng, 0.42), t + 0.08)
        elif cue == 'glitch':
            place(sfx, glitch(rng, 0.28, 0.44), t)
        elif cue == 'coins':
            place(sfx, coins(rng, 0.65, 0.32), t + 0.05)
        elif cue == 'knock':
            place(sfx, knock(rng, 2, 0.46), t)
        elif cue == 'riser':
            place(sfx, riser(rng, 1.8, 0.36), max(0.0, t - 0.6))
        elif cue == 'chime':
            place(sfx, chime(1318.5, 0.75, 0.30), t)
        elif cue == 'tick':
            place(sfx, tick(rng, 0.45), t)
        elif cue == 'ping':
            place(sfx, ping(1174.6, 0.65, 0.34), t)
        else:
            place(sfx, whoosh(rng, 0.30, True, 0.36), t)

    # Gentle tick pulse during high-stakes investigation lines (14-18, 67-70, 80-83, 93-96)
    for lo, hi in ((14, 18), (67, 71), (80, 84), (93, 97)):
        for idx in range(lo, min(hi, len(lines))):
            st, en = L_start(lines, idx), L_end(lines, idx)
            tp = st + 0.4
            while tp < en - 0.3:
                place(sfx, tick(rng, 0.16), tp)
                tp += 1.0

    mix_and_export(dur, sfx, music, music_gain=0.19, sfx_gain=0.36, music_cutoff=4600.0)


if __name__ == '__main__':
    main()
