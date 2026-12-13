#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 12 (Yoga - A Way of Life)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch12_bg', '#fff7ed', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch12_bg)"/>'
    # Calm sunrise yoga lotus pose silhouette
    b += '<circle cx="360" cy="140" r="62" fill="#fde68a"/>'
    b += '<circle cx="360" cy="96" r="16" fill="#ea580c"/>'
    b += '<path d="M360 116 L332 162 H388 Z" fill="#c2410c"/>'
    b += '<ellipse cx="360" cy="172" rx="44" ry="12" fill="#9a3412"/>'
    for bx, t, col in [(124, 'Asanas: Body Flexibility', '#ea580c'), (360, 'Pranayama &amp; Patanjali', '#15803d'), (596, 'WHO mYoga &amp; 21 June', '#0284c7')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    pillars = [
        (114, '1. Body (Asanas)', 'Strength, balance &amp; joint health', '#ea580c', '#fff7ed'),
        (330, '2. Breath (Pranayama)', 'Calm nerves &amp; mindful breathing', '#0284c7', '#e0f2fe'),
        (546, '3. Mind (Dhyana)', 'Focus, low stress &amp; better sleep', '#15803d', '#ecfdf5'),
    ]
    for cx, t, sub, col, bg in pillars:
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
    save('yoga_triad', 660, 186, b2, '')

    save('yoga_pose', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="36" r="14" fill="#ea580c"/><path d="M60 52 L36 86 H84 Z" fill="#f59e0b"/>', '')
    save('deep_breath', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M22 46 H78 a10 10 0 1 0 -10 -10 M22 66 H90 a10 10 0 1 1 -10 10" fill="none" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round"/>', '')
    save('calm_mind', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="60" cy="56" r="12" fill="#22c55e"/>', '')
    save('daily_health', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M60 90 c-28 -20 -34 -46 -14 -46 c9 0 14 9 14 9 c0 0 5 -9 14 -9 c20 0 14 26 -14 46Z" fill="#ef4444" stroke="#991b1b" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
