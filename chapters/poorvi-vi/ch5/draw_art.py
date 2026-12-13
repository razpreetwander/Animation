#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 5 (A Friend's Prayer)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch5_bg', '#fdf2f8', '#eff6ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch5_bg)"/>'
    b += '<circle cx="360" cy="128" r="56" fill="#ffffff" stroke="#ec4899" stroke-width="3"/>'
    b += '<path d="M360 164 c-36 -24 -44 -58 -18 -58 c12 0 18 11 18 11 c0 0 6 -11 18 -11 c26 0 18 34 -18 58 Z" fill="#ec4899"/>'
    for bx, t, col in [(124, 'Gratitude for Friendship', '#db2777'), (360, 'Support Friends in Action', '#2563eb'), (596, 'Accept Without Judgement', '#15803d')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    vals = [
        (114, '1. Active Help', 'Use heart and hands to support friends', '#2563eb', '#eff6ff'),
        (330, '2. Shared Wishes', 'Help their best dreams come true', '#db2777', '#fdf2f8'),
        (546, '3. True Acceptance', 'Love friends just as they are', '#15803d', '#ecfdf5'),
    ]
    for cx, t, sub, col, bg in vals:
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
    save('prayer_pillars', 660, 186, b2, '')

    save('praying_hands', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M40 88 L56 28 L60 28 L56 88 Z M80 88 L64 28 L60 28 L64 88 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>', '')
    save('warm_heart', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M60 90 c-28 -20 -34 -46 -14 -46 c9 0 14 9 14 9 c0 0 5 -9 14 -9 c20 0 14 26 -14 46Z" fill="#ec4899" stroke="#831843" stroke-width="2.5"/>', '')
    save('helping_hand', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="44" cy="44" r="12" fill="#2563eb"/><circle cx="76" cy="44" r="12" fill="#16a34a"/>'
         '<path d="M28 90 Q44 58 60 72 Q76 58 92 90 Z" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>', '')
    save('true_smile', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         '<circle cx="50" cy="50" r="3" fill="#0f172a"/><circle cx="70" cy="50" r="3" fill="#0f172a"/>'
         '<path d="M46 64 q14 12 28 0" stroke="#0f172a" stroke-width="3" fill="none"/>', '')


if __name__ == '__main__':
    build()
