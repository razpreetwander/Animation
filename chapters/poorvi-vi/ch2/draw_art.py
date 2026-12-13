#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 2 (The Raven and the Fox)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch2_bg', '#fff7ed', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch2_bg)"/>'
    b += '<rect x="0" y="172" width="720" height="58" fill="#4ade80"/>'
    # Tree branch &amp; Raven above, Fox below
    b += '<rect x="170" y="96" width="16" height="82" fill="#78350f"/>'
    b += '<line x1="178" y1="108" x2="310" y2="108" stroke="#78350f" stroke-width="10" stroke-linecap="round"/>'
    b += '<ellipse cx="268" cy="88" rx="20" ry="14" fill="#1e293b"/><circle cx="284" cy="74" r="10" fill="#1e293b"/>'
    b += '<polygon points="292,72 308,76 292,80" fill="#f59e0b"/>'
    # Fox below
    b += '<ellipse cx="470" cy="158" rx="34" ry="16" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>'
    b += '<circle cx="440" cy="138" r="14" fill="#ea580c"/><polygon points="432,126 438,112 446,126" fill="#9a3412"/>'
    for bx, t, col in [(124, 'Mr Raven on Branch', '#1e293b'), (360, 'False Flattery Trap', '#dc2626'), (596, 'Reynard Gets the Morsel', '#ea580c')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fff7ed" stroke="#fdba74" stroke-width="2"/>'
    steps = [
        (114, '1. Sweet Flattery', 'Fox praises feathers and voice', '#ea580c', '#ffffff'),
        (330, '2. Pride Takes Over', 'Raven opens beak to sing "CAW!"', '#dc2626', '#fff1f2'),
        (546, '3. Lesson Learned', 'Morsel drops · beware sweet fools', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(steps):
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
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#9a3412" stroke-width="3"/>'
    save('flattery_trap', 660, 186, b2, '')

    save('raven_bird', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="56" cy="64" rx="24" ry="18" fill="#1e293b"/><circle cx="74" cy="44" r="12" fill="#1e293b"/>'
         '<polygon points="84,40 100,46 84,52" fill="#f59e0b"/>', '')
    save('sly_fox', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="30,36 44,54 76,54 90,36 80,82 60,94 40,82" fill="#ea580c" stroke="#9a3412" stroke-width="2.5"/>'
         '<circle cx="50" cy="64" r="3.5" fill="#0f172a"/><circle cx="70" cy="64" r="3.5" fill="#0f172a"/>', '')
    save('cheese_morsel', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<polygon points="24,78 60,34 96,78" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         '<circle cx="56" cy="62" r="5" fill="#f59e0b"/><circle cx="72" cy="70" r="4" fill="#f59e0b"/>', '')
    save('wise_mind', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="54" r="24" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         '<rect x="50" y="78" width="20" height="12" rx="4" fill="#475569"/>', '')


if __name__ == '__main__':
    build()
