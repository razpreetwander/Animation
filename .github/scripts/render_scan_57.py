#!/usr/bin/env python3
"""Render ONLY the 57 scanned image-only pages across Classes 7 & 10 into inspectable JPEGs."""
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
    ('7th BOOK_NOTES/सामाजिक एवं राजनीतिक जीवन (VII)/ch3.pdf', [1], 'c7_samajik_ch3'),
    ('7th BOOK_NOTES/सामाजिक एवं राजनीतिक जीवन (VII)/ch7.pdf', [1, 2], 'c7_samajik_ch7'),
    ('7th BOOK_NOTES/सामाजिक एवं राजनीतिक जीवन (VII)/ch8.pdf', [1, 2], 'c7_samajik_ch8'),
    ('7th BOOK_NOTES/हमारे अतीत -II (VII)/ch5.pdf', [1, 2], 'c7_itihas_ch5'),
    ('7th BOOK_NOTES/हमारे अतीत -II (VII)/ch6.pdf', [1, 2], 'c7_itihas_ch6'),
    ('7th BOOK_NOTES/हमारे अतीत -II (VII)/ch10.pdf', [1, 2], 'c7_itihas_ch10'),
    ('10th BOOK_NOTES/गणित (X)/ch1.pdf', [14, 18, 19, 21], 'g10_ch1'),
    ('10th BOOK_NOTES/गणित (X)/ch2.pdf', [5, 6], 'g10_ch2'),
    ('10th BOOK_NOTES/गणित (X)/ch3.pdf', [8, 15, 16, 17, 18, 19, 26, 28, 29, 30, 31, 32, 33, 34, 43, 45, 48, 52], 'g10_ch3'),
    ('10th BOOK_NOTES/गणित (X)/ch5.pdf', [29], 'g10_ch5'),
    ('10th BOOK_NOTES/गणित (X)/ch6.pdf', [4, 5, 6, 7, 8, 11, 12, 14, 33, 34, 48, 49], 'g10_ch6'),
    ('10th BOOK_NOTES/गणित (X)/ch9.pdf', [4, 17, 28], 'g10_ch9'),
    ('10th BOOK_NOTES/गणित (X)/ch10.pdf', [17], 'g10_ch10'),
    ('10th BOOK_NOTES/गणित (X)/ch12.pdf', [3, 4, 5, 7], 'g10_ch12'),
    ('10th BOOK_NOTES/गणित (X)/ch13.pdf', [15], 'g10_ch13'),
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
        subprocess.run(['pdftoppm', '-jpeg', '-r', '160', '-f', str(p), '-l', str(p), str(pdf), str(prefix)], check=True)
        imgs = sorted(tmp.glob(f'{tag}_p{p}-*.jpg'))
        if not imgs:
            continue
        if tag.startswith('c7_'):
            im = Image.open(imgs[0]).convert('RGB')
            im.thumbnail((1500, 2200))
            im.save(OUT / f'{tag}_p{p}.jpg', quality=88)
        else:
            im = Image.open(imgs[0]).convert('RGB')
            im.thumbnail((950, 1400))
            ganit_imgs.append((f'{tag} p{p}', im))

# Pack 46 Ganit pages into 2x2 labelled contact sheets (readable in 12 sheets)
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
    canvas.save(OUT / f'ganit_sheet_{i // 4 + 1:02d}.jpg', quality=86)

print(f'Rendered {len(list(OUT.glob("*.jpg")))} inspection JPEGs cleanly.')
