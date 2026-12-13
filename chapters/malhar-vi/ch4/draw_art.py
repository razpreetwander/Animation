#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 4 (Haar Ki Jeet)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch4_bg', '#fff7ed', '#f5f3ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch4_bg)"/>'
    b += '<rect x="0" y="168" width="720" height="62" fill="#fde68a"/>'
    # Baba Bharti + Sultan horse + Khadak Singh
    b += '<path d="M292 168 L314 108 L354 88 L374 96 L364 116 L392 168 L378 168 L368 142 L322 142 L308 168 Z" fill="#f8fafc" stroke="#92400e" stroke-width="2.5" stroke-linejoin="round"/>'
    b += '<circle cx="170" cy="112" r="16" fill="#fed7aa"/><path d="M150 176 L158 128 H182 L190 176 Z" fill="#ea580c"/>'
    b += '<circle cx="530" cy="112" r="16" fill="#fed7aa"/><path d="M510 176 L518 128 H542 L550 176 Z" fill="#334155"/>'
    for bx, t, col in [(155, 'बाबा भारती (करुणा)', '#ea580c'), (360, 'सुलतान घोड़ा', '#b45309'), (565, 'खड्गसिंह का हृदय-परिवर्तन', '#6d28d9')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#faf5ff" stroke="#d8b4fe" stroke-width="2"/>'
    steps = [
        (114, '1. अपाहिज का छल', 'खड्गसिंह धोखे से सुलतान ले गया', '#dc2626', '#fff1f2'),
        (330, '2. बाबा के वचन', 'इस घटना को किसी से मत कहना', '#d97706', '#fffbeb'),
        (546, '3. करुणा की जीत', 'रात में सुलतान चुपचाप लौट आया', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(steps):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#6d28d9" stroke-width="3"/>'
    save('moral_victory', 660, 186, b2, '')

    save('sultan_horse', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M32 82 L44 48 L68 30 L84 36 L78 52 L90 78 L82 96 L72 96 L72 78 L46 78 L42 96 L32 96 Z" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>', '')
    save('baba_bharti', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#fed7aa"/><path d="M36 98 l6 -44 h36 l6 44Z" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>', '')
    save('midnight_stable', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="44" width="72" height="54" rx="4" fill="#1e293b" stroke="#475569" stroke-width="2.5"/>'
         '<polygon points="18,46 60,22 102,46" fill="#b45309"/>'
         '<circle cx="88" cy="24" r="8" fill="#fde047"/>', '')
    save('kind_heart', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M60 90 c-28 -20 -34 -46 -14 -46 c9 0 14 9 14 9 c0 0 5 -9 14 -9 c20 0 14 26 -14 46Z" fill="#ec4899" stroke="#831843" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
