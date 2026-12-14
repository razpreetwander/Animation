#!/usr/bin/env python3
"""Render ONLY the 21 scanned image-only pages in Class 9th into inspectable contact sheets."""
from __future__ import annotations

import os
import pathlib
import subprocess
from PIL import Image, ImageDraw

ROOT = pathlib.Path('sources')
OUT = pathlib.Path('scan_out')
OUT.mkdir(exist_ok=True)
PASSWORDS = [os.environ.get('PDF_PW', ''), os.environ.get('PDF_PW_ALT', ''), '']

TARGETS = [
    ('9th BOOK_NOTES/गणित (IX)/ch1.pdf', [6, 7, 8, 9, 10, 16, 17, 18, 20, 21, 25], 'g9_ch1'),
    ('9th BOOK_NOTES/गणित (IX)/ch4.pdf', [20], 'g9_ch4'),
    ('9th BOOK_NOTES/गणित (IX)/ch7.pdf', [20], 'g9_ch7'),
    ('9th BOOK_NOTES/गणित (IX)/ch8.pdf', [27], 'g9_ch8'),
    ('9th BOOK_NOTES/गणित (IX)/ch9.pdf', [5], 'g9_ch9'),
    ('9th BOOK_NOTES/गणित (IX)/ch10.pdf', [15, 16, 17], 'g9_ch10'),
    ('9th BOOK_NOTES/गणित (IX)/ch12.pdf', [11, 21], 'g9_ch12'),
    ('9th BOOK_NOTES/विज्ञान (IX)/ch4.pdf', [9], 'v9_ch4'),
]

tmp = pathlib.Path('scan_tmp')
tmp.mkdir(exist_ok=True)
ganit_imgs: list[tuple[str, Image.Image]] = []


def decrypt_pdf(src: pathlib.Path, dst: pathlib.Path) -> pathlib.Path:
    for pw in PASSWORDS:
        cmd = ['qpdf', f'--password={pw}', '--decrypt', str(src), str(dst)]
        r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if r.returncode in (0, 3) and dst.exists():
            return dst
    return src


for rel, pages, tag in TARGETS:
    pdf = decrypt_pdf(ROOT / rel, tmp / f'{tag}.pdf')
    for p in pages:
        prefix = tmp / f'{tag}_p{p}'
        subprocess.run(['pdftoppm', '-jpeg', '-r', '170', '-f', str(p), '-l', str(p), str(pdf), str(prefix)], check=True)
        imgs = sorted(tmp.glob(f'{tag}_p{p}-*.jpg'))
        if not imgs:
            continue
        if tag.startswith('v9_'):
            im = Image.open(imgs[0]).convert('RGB')
            im.thumbnail((1600, 2400))
            im.save(OUT / f'{tag}_p{p}.jpg', quality=90)
        else:
            im = Image.open(imgs[0]).convert('RGB')
            im.thumbnail((950, 1400))
            ganit_imgs.append((f'{tag} p{p}', im))

for i in range(0, len(ganit_imgs), 4):
    chunk = ganit_imgs[i:i + 4]
    cw = max(im.width for _, im in chunk)
    ch = max(im.height for _, im in chunk)
    cols = 2
    rows = (len(chunk) + 1) // 2
    canvas = Image.new('RGB', (cw * cols + 30, (ch + 36) * rows + 20), (245, 247, 250))
    draw = ImageDraw.Draw(canvas)
    for idx, (lbl, im) in enumerate(chunk):
        r, c = divmod(idx, 2)
        x0 = 10 + c * (cw + 10)
        y0 = 10 + r * (ch + 36)
        draw.text((x0 + 8, y0 + 6), lbl, fill=(220, 38, 38))
        canvas.paste(im, (x0, y0 + 28))
    canvas.save(OUT / f'g9_sheet_{i // 4 + 1:02d}.jpg', quality=88)
