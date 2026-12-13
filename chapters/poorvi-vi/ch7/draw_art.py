#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 7 (Neem Baba)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch7_bg', '#ecfdf5', '#fef3c7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch7_bg)"/>'
    b += '<rect x="0" y="176" width="720" height="54" fill="#4ade80"/>'
    # Grand Neem tree
    b += '<rect x="342" y="106" width="36" height="72" fill="#78350f"/>'
    b += '<ellipse cx="360" cy="88" rx="110" ry="44" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
    for bx, t, col in [(124, 'Ancient Medicinal Tree', '#15803d'), (360, 'Amber &amp; Neem Baba Dialogue', '#0284c7'), (596, 'Leaves, Bark, Seeds &amp; Twigs', '#b45309')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#ecfdf5" stroke="#86efac" stroke-width="2"/>'
    parts = [
        (95, 'Leaves', 'Purify air &amp; protect grains', '#15803d'),
        (250, 'Twigs', 'Traditional natural toothbrush', '#b45309'),
        (405, 'Seed Oil', 'Repels insects &amp; nourishes soil', '#0284c7'),
        (560, 'Bark', 'Traditional ayurvedic remedy', '#dc2626'),
    ]
    for cx, t, sub, col in parts:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="68" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 19:
            b2 += f'<text x="{cx}" y="108" font-size="10.2" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10.2" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10.2" fill="#1e293b" text-anchor="middle">{_l2}</text>'
    save('neem_parts', 660, 186, b2, '')

    save('neem_leaf', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M26 84 Q34 32 88 26 Q86 78 32 86 Z" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>', '')
    save('neem_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="36" fill="#78350f"/>'
         '<circle cx="60" cy="46" r="28" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>', '')
    save('medicinal_twig', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="28" y1="84" x2="92" y2="34" stroke="#78350f" stroke-width="7" stroke-linecap="round"/>'
         '<circle cx="76" cy="48" r="10" fill="#4ade80"/>', '')
    save('nature_care', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="30" fill="#38bdf8" stroke="#0284c7" stroke-width="2.5"/>'
         '<path d="M40 46 q18 -10 34 8 q-12 20 -30 22 Z" fill="#22c55e"/>', '')


if __name__ == '__main__':
    build()
