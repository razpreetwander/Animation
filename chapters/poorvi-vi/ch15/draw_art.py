#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 15 (Ila Sachani: Embroidering Dreams)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch15_bg', '#fdf2f8', '#fef9c3', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch15_bg)"/>'
    # Vibrant Kathiawar embroidery frame in center
    b += '<circle cx="360" cy="130" r="64" fill="#ffffff" stroke="#b45309" stroke-width="6"/>'
    b += '<circle cx="360" cy="130" r="14" fill="#f59e0b"/>'
    for dx, dy, col in [(-24, -18, '#ec4899'), (24, -18, '#2563eb'), (-24, 18, '#16a34a'), (24, 18, '#ef4444')]:
        b += f'<circle cx="{360+dx}" cy="{130+dy}" r="11" fill="{col}"/>'
    for bx, t, col in [(124, 'Kathiawar Embroidery (Gujarat)', '#db2777'), (360, 'Mastery Using Her Feet', '#b45309'), (596, 'President Medal &amp; Financial Pride', '#15803d')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fdf2f8" stroke="#fbcfe8" stroke-width="2"/>'
    arc = [
        (114, '1. Early Challenge', 'Born in Amreli without working hands', '#dc2626', '#fff1f2'),
        (330, '2. Family Support', 'Learns threading &amp; stitches with feet', '#db2777', '#ffffff'),
        (546, '3. National Honour', 'Exhibitions, State Awards &amp; Independence', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(arc):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 26:
            b2 += f'<text x="{cx}" y="108" font-size="10.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10.5" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10.5" fill="#1e293b" text-anchor="middle">{_l2}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#9d174d" stroke-width="3"/>'
    save('ila_journey', 660, 186, b2, '')

    save('embroidery_hoop', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="32" fill="#ffffff" stroke="#b45309" stroke-width="5"/>'
         '<circle cx="60" cy="56" r="10" fill="#ec4899"/>', '')
    save('colorful_thread', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<rect x="38" y="34" width="44" height="54" rx="4" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'
         '<rect x="32" y="28" width="56" height="8" rx="3" fill="#b45309"/><rect x="32" y="86" width="56" height="8" rx="3" fill="#b45309"/>', '')
    save('skilled_foot', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M42 28 V70 L28 84 H86 C92 84 94 74 84 68 L62 60 V28 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>', '')
    save('president_medal', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="64" r="24" fill="#fbbf24" stroke="#b45309" stroke-width="3"/>'
         '<polygon points="44,22 76,22 66,44 54,44" fill="#dc2626"/>', '')


if __name__ == '__main__':
    build()
