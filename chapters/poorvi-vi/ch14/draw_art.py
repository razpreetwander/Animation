#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 14 (The Kites)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch14_bg', '#bae6fd', '#e0f2fe', 0, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch14_bg)"/>'
    b += '<circle cx="100" cy="64" r="24" fill="#fde047"/>'
    # Three bright kites soaring in blue sky
    for kx, ky, col in [(220, 108, '#ef4444'), (360, 88, '#f59e0b'), (520, 114, '#7c3aed')]:
        b += f'<polygon points="{kx},{ky-32} {kx+26},{ky} {kx},{ky+38} {kx-26},{ky}" fill="{col}" stroke="#1e293b" stroke-width="2"/>'
        b += f'<path d="M{kx} {ky+38} Q{kx+16} {ky+62} {kx-8} {ky+88}" fill="none" stroke="#334155" stroke-width="2"/>'
    for bx, t, col in [(124, 'Coloured Paper Birds', '#dc2626'), (360, 'Imagine Riding the Wind', '#b45309'), (596, 'View Over Park &amp; Roofs', '#6d28d9')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    items = [
        (114, 'Visual Sight', 'Paper wings up in wind-whipped sky', '#0284c7', '#ffffff'),
        (330, 'Child\'s Dream', 'Climb on wings &amp; drift with air', '#d97706', '#fffbeb'),
        (546, 'Aerial View', 'Watch park &amp; town rooftops below', '#15803d', '#ecfdf5'),
    ]
    for cx, t, sub, col, bg in items:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 26:
            b2 += f'<text x="{cx}" y="108" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10.8" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10.8" fill="#1e293b" text-anchor="middle">{_l2}</text>'
    save('kite_imagery', 660, 186, b2, '')

    save('diamond_kite', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<polygon points="60,22 92,52 60,92 28,52" fill="#ef4444" stroke="#991b1b" stroke-width="2.5"/>'
         '<line x1="60" y1="22" x2="60" y2="92" stroke="#ffffff" stroke-width="2"/><line x1="28" y1="52" x2="92" y2="52" stroke="#ffffff" stroke-width="2"/>', '')
    save('paper_tail', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M56 26 Q76 48 44 68 Q68 82 54 96" fill="none" stroke="#d97706" stroke-width="4" stroke-linecap="round"/>'
         '<polygon points="44,58 58,66 44,74" fill="#2563eb"/>', '')
    save('wind_gust', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M20 46 H78 a10 10 0 1 0 -10 -10 M20 66 H90 a10 10 0 1 1 -10 10" fill="none" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round"/>', '')
    save('high_sky', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="54" r="24" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
