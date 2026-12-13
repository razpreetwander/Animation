#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 3 (Rama to the Rescue)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch3_bg', '#1e293b', '#312e81', 0, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch3_bg)"/>'
    b += '<rect x="0" y="176" width="720" height="54" fill="#334155"/>'
    b += '<circle cx="84" cy="56" r="22" fill="#fde047"/>'
    # Cottage with sound waves shouting RAMA!
    b += '<rect x="270" y="88" width="180" height="92" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
    b += '<polygon points="254,90 360,46 466,90" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>'
    b += '<text x="360" y="138" font-size="18" font-weight="700" fill="#dc2626" text-anchor="middle">RAMA! RAMA!</text>'
    for bx, t, col in [(124, 'Quiet Alert at Night', '#f59e0b'), (360, 'Clever Baby Name Signal', '#dc2626'), (596, 'Kotwal Rama Arrests Thief', '#22c55e')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    flow = [
        (114, '1. Hear Intruder', 'Husband &amp; wife spot thief quietly', '#ea580c', '#fff7ed'),
        (330, '2. Call "Rama!"', 'Pretend naming child -> loud alarm', '#2563eb', '#eff6ff'),
        (546, '3. Kotwal Arrives', 'Thief thinks Rama is a child, caught!', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(flow):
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
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#334155" stroke-width="3"/>'
    save('rescue_plan', 660, 186, b2, '')

    save('cottage_night', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="48" width="68" height="50" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>'
         '<polygon points="18,50 60,24 102,50" fill="#dc2626"/>', '')
    save('voice_signal', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="40" cy="58" r="14" fill="#2563eb"/><path d="M62 42 a20 20 0 0 1 0 32 M74 30 a34 34 0 0 1 0 56" fill="none" stroke="#1e40af" stroke-width="4" stroke-linecap="round"/>', '')
    save('kotwal_rama', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#fed7aa"/><rect x="40" y="58" width="40" height="40" rx="8" fill="#15803d"/>', '')
    save('caught_thief', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#334155"/><rect x="44" y="34" width="32" height="10" fill="#ffffff"/>'
         '<rect x="42" y="58" width="36" height="40" rx="8" fill="#1e293b"/>', '')


if __name__ == '__main__':
    build()
