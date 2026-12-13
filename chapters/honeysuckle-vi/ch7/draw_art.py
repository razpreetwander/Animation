#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Honeysuckle Ch 7 (Fair Play)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 12) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # hero: Banyan Tree Panchayat & Scales of Justice
    defs = lg('hs_ch7_hero_sky', '#ebfbee', '#fff9db') + lg('hs_ch7_hero_canopy', '#40c057', '#2b8a3e')
    b = '<rect width="720" height="230" fill="url(#hs_ch7_hero_sky)"/>'
    b += '<rect x="0" y="182" width="720" height="48" fill="#8ce99a"/>'
    # Ancient banyan tree on left
    b += '<rect x="132" y="100" width="32" height="86" fill="#7c4a1d"/>'
    b += '<path d="M110 100 v86 M180 105 v81" stroke="#8d5524" stroke-width="6" stroke-linecap="round"/>'
    b += '<ellipse cx="148" cy="78" rx="88" ry="46" fill="url(#hs_ch7_hero_canopy)" stroke="#1f7a3a" stroke-width="2.5"/>'
    # Scales of Justice center-right
    b += '<line x1="470" y1="42" x2="470" y2="178" stroke="#5c3310" stroke-width="6"/>'
    b += '<rect x="430" y="174" width="80" height="12" rx="5" fill="#7c4a1d"/>'
    b += '<line x1="395" y1="68" x2="545" y2="68" stroke="#d97706" stroke-width="5" stroke-linecap="round"/>'
    for px in (395, 545):
        b += f'<line x1="{px}" y1="68" x2="{px-24}" y2="118" stroke="#6c757d" stroke-width="2"/>'
        b += f'<line x1="{px}" y1="68" x2="{px+24}" y2="118" stroke="#6c757d" stroke-width="2"/>'
        b += f'<path d="M{px-28} 118 q28 22 56 0z" fill="#fcc419" stroke="#b07a00" stroke-width="2"/>'
    b += pill(148, 36, 'Village Panchayat', 155, '#1f7a3a', '#1f7a3a', 12)
    b += pill(470, 32, 'Justice Above Friendship', 190, '#b4232c', '#b4232c', 12)
    b += pill(620, 152, 'Algu &amp; Jumman', 140, '#1d4ed8', '#1d4ed8', 12)
    save('hero', 720, 230, b, defs)

    # Turning Points Diagram
    b2 = '<rect x="8" y="8" width="664" height="190" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    steps = [
        (118, 'Part I', 'Property &amp; Aunt\'s Plea', '#b45309', '#fef3c7'),
        (340, 'Part II', 'Algu Rules Fairly', '#1d4ed8', '#dbeafe'),
        (562, 'Part III', 'Jumman Upholds Justice', '#15803d', '#dcfce7'),
    ]
    for i, (sx, hd, tx, col, bg) in enumerate(steps):
        b2 += f'<rect x="{sx - 92}" y="42" width="184" height="122" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{sx}" y="76" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{sx}" y="114" font-size="13" fill="#1e293b" text-anchor="middle">{tx}</text>'
        if i < 2:
            b2 += f'<line x1="{sx + 94}" y1="103" x2="{sx + 128}" y2="103" stroke="#64748b" stroke-width="3"/>'
            b2 += f'<polygon points="{sx + 128},97 {sx + 138},103 {sx + 128},109" fill="#64748b"/>'
    save('panchayat_verdicts', 680, 206, b2, '')

    # Custom 120x120 icons
    save('banyan_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="36" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="44" fill="#8d5524"/>'
         '<path d="M40 66 v42 M80 66 v42" stroke="#8d5524" stroke-width="4"/>'
         '<ellipse cx="60" cy="46" rx="40" ry="26" fill="url(#hs_ch7_ic_bn)" stroke="#2b8a3e" stroke-width="2.5"/>',
         lg('hs_ch7_ic_bn', '#69db7c', '#2b8a3e'))
    save('justice_scales', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="60" y1="22" x2="60" y2="102" stroke="#5c3310" stroke-width="5"/>'
         '<line x1="24" y1="38" x2="96" y2="38" stroke="#d97706" stroke-width="4"/>'
         '<path d="M16 74 q14 14 28 0z M76 74 q14 14 28 0z" fill="#fcc419" stroke="#b07a00" stroke-width="2"/>'
         '<line x1="30" y1="38" x2="18" y2="74" stroke="#6c757d" stroke-width="2"/><line x1="30" y1="38" x2="42" y2="74" stroke="#6c757d" stroke-width="2"/>'
         '<line x1="90" y1="38" x2="78" y2="74" stroke="#6c757d" stroke-width="2"/><line x1="90" y1="38" x2="102" y2="74" stroke="#6c757d" stroke-width="2"/>', '')
    save('bullock_cart', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="48" width="54" height="28" rx="5" fill="#e9c46a" stroke="#8d5524" stroke-width="2.5"/>'
         '<circle cx="42" cy="88" r="16" fill="none" stroke="#5c3310" stroke-width="4"/><circle cx="72" cy="88" r="16" fill="none" stroke="#5c3310" stroke-width="4"/>', '')
    save('friendship_hug', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="44" cy="40" r="14" fill="#ffe0bd" stroke="#5c3310" stroke-width="2"/>'
         '<circle cx="76" cy="40" r="14" fill="#ffe0bd" stroke="#5c3310" stroke-width="2"/>'
         '<path d="M26 100 c0 -28 20 -38 34 -32 c14 -6 34 4 34 32z" fill="#4dabf7" stroke="#1864ab" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
