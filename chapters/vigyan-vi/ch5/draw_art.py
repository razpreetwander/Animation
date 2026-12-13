#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 5."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    (OUT / f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>',
        encoding='utf-8',
    )


def lgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 160, col: str = '#1f7a3a') -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#fff" stroke="{col}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{text}</text>'
    )


def main() -> None:
    # Hero: Farm winnowing + sieve + evaporation pan
    defs_h = lgrad('ch5_hsky', '#e6fcf5', '#96f2d7') + lgrad('ch5_sand', '#f3d9a4', '#d9a45b')
    bh = '<rect width="720" height="230" fill="url(#ch5_hsky)"/>'
    bh += '<path d="M0 165 Q240 130 480 160 T720 150 V230 H0Z" fill="#74c69d"/>'
    # Sieve on left
    bh += '<ellipse cx="170" cy="128" rx="68" ry="22" fill="#e9ecef" stroke="#495057" stroke-width="3"/>'
    bh += '<path d="M102 128 v24 a68 22 0 0 0 136 0 v-24" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
    for d in (-32, -12, 8, 28):
        bh += f'<circle cx="{170+d}" cy="176" r="3" fill="#b45309"/><circle cx="{165+d}" cy="190" r="2.5" fill="#b45309"/>'
    # Funnel filtration center
    bh += '<polygon points="325,58 395,58 368,112 352,112" fill="#ffffff" stroke="#1864ab" stroke-width="3"/>'
    bh += '<rect x="332" y="120" width="56" height="68" rx="8" fill="#e7f5ff" stroke="#1864ab" stroke-width="2.5"/>'
    bh += '<rect x="334" y="150" width="52" height="36" rx="6" fill="#4dabf7"/>'
    bh += '<path d="M360 112 v26" stroke="#339af0" stroke-width="3" stroke-dasharray="4 3"/>'
    # Sun evaporating salt pan right
    bh += '<circle cx="565" cy="48" r="24" fill="#ffd43b"/>'
    bh += '<ellipse cx="565" cy="166" rx="95" ry="26" fill="#a5d8ff" stroke="#1864ab" stroke-width="2.5"/>'
    for x in (535, 565, 595):
        bh += f'<path d="M{x} 135 q-8 -15 0 -30 q8 -15 0 -28" stroke="#0ca678" stroke-width="2.5" fill="none"/>'
    bh += pill(170, 54, 'चालन / निष्पावन', 150, '#b85c00')
    bh += pill(360, 32, 'निस्यंदन', 120, '#1558b0')
    bh += pill(565, 96, 'वाष्पन व नमक', 145, '#1f7a3a')
    save('hero', 720, 230, bh, defs_h)

    # Diagram 1: Handpicking & Threshing & Winnowing (cards SVGs)
    save('handpick', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#fff4e6" stroke="#d97706" stroke-width="2"/>'
         '<ellipse cx="110" cy="86" rx="70" ry="30" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
         '<polygon points="90,78 98,70 105,82" fill="#64748b"/><polygon points="122,86 132,76 138,90" fill="#64748b"/>'
         '<path d="M185 36 q-32 10 -46 38 l8 6 q18 -18 42 -26Z" fill="#f1c27d" stroke="#8c5a2b" stroke-width="2"/>'
         + pill(130, 24, 'हस्त चयन', 110, '#b85c00'))

    save('threshing', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#ebfbee" stroke="#2f9e44" stroke-width="2"/>'
         '<ellipse cx="145" cy="96" rx="75" ry="22" fill="#d8f5a2" stroke="#5c940d" stroke-width="2"/>'
         '<path d="M55 96 L95 42 L135 55 L85 106 Z" fill="#f59f00" stroke="#9c4221" stroke-width="2"/>'
         '<circle cx="155" cy="86" r="4" fill="#d97706"/><circle cx="170" cy="92" r="4" fill="#d97706"/><circle cx="185" cy="84" r="4" fill="#d97706"/>'
         + pill(130, 24, 'थ्रेशिंग', 100, '#1f7a3a'))

    save('winnowing', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#eef5ff" stroke="#1558b0" stroke-width="2"/>'
         '<path d="M24 44 h65 M24 60 h75" stroke="#339af0" stroke-width="3" stroke-dasharray="5 3"/>'
         '<path d="M85 32 h52 l-12 24 h-40Z" fill="#eab308" stroke="#854d0e" stroke-width="2"/>'
         '<ellipse cx="110" cy="108" rx="34" ry="14" fill="#d97706"/><ellipse cx="195" cy="108" rx="32" ry="12" fill="#fde68a"/>'
         '<path d="M110 58 v42 M132 58 Q170 76 195 100" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="3 3" fill="none"/>'
         + pill(165, 24, 'निष्पावन (पवन)', 135, '#1558b0'))

    save('sieving', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#f6f0ff" stroke="#6b3fa0" stroke-width="2"/>'
         '<ellipse cx="130" cy="64" rx="58" ry="16" fill="#fff" stroke="#495057" stroke-width="3"/>'
         '<path d="M72 64 v18 a58 16 0 0 0 116 0 v-18" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<circle cx="118" cy="60" r="5" fill="#64748b"/><circle cx="142" cy="62" r="5" fill="#64748b"/>'
         '<ellipse cx="130" cy="116" rx="45" ry="10" fill="#fef3c7"/>'
         + pill(130, 24, 'चालन', 95, '#6b3fa0'))

    # Diagram 2: Sedimentation, Decantation & Filtration flow (figure)
    defs_sd = lgrad('ch5_mud', '#d9a45b', '#8c5a2b')
    bsd = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # 3 beakers left->right
    for idx, (bx, lbl, desc, col) in enumerate([
        (110, '1. अवसादन', 'भारी कण तली में', '#b85c00'),
        (320, '2. निस्तारण', 'साफ जल अलग', '#1558b0'),
        (530, '3. निस्यंदन', 'छानकर स्वच्छ जल', '#1f7a3a'),
    ]):
        bsd += f'<rect x="{bx-45}" y="52" width="90" height="92" rx="8" fill="#e7f5ff" stroke="{col}" stroke-width="2.5"/>'
        if idx == 0:
            bsd += f'<rect x="{bx-42}" y="76" width="84" height="46" fill="#74c0fc"/><rect x="{bx-42}" y="122" width="84" height="20" rx="4" fill="url(#ch5_mud)"/>'
        elif idx == 1:
            bsd += f'<rect x="{bx-42}" y="74" width="84" height="66" rx="4" fill="#a5d8ff"/>'
        else:
            bsd += f'<polygon points="{bx-26},40 {bx+26},40 {bx},76" fill="#fff" stroke="#1f7a3a" stroke-width="2"/><rect x="{bx-42}" y="88" width="84" height="52" rx="4" fill="#74c0fc"/>'
        bsd += pill(bx, 168, lbl, 140, col)
    bsd += '<path d="M168 98 h90 M378 98 h90" stroke="#475569" stroke-width="3" stroke-dasharray="5 3"/>'
    save('sed_dec_filt', 640, 210, bsd, defs_sd)

    # Diagram 3: Evaporation + Salt Extraction + Saturated Solution
    bev = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#fff9f0" stroke="#fdba74" stroke-width="2"/>'
    bev += '<circle cx="110" cy="48" r="22" fill="#facc15"/><path d="M135 128 a75 22 0 0 0 150 0 z" fill="#bae6fd" stroke="#0369a1" stroke-width="2.5"/>'
    for wx in (175, 210, 245):
        bev += f'<path d="M{wx} 102 q-6 -12 0 -24 q6 -12 0 -22" stroke="#0284c7" stroke-width="2.5" fill="none"/>'
    bev += pill(210, 164, 'वाष्पन व नमक निर्माण', 180, '#b85c00')
    bev += '<rect x="380" y="54" width="90" height="86" rx="8" fill="#e0f2fe" stroke="#6b3fa0" stroke-width="2.5"/>'
    bev += '<rect x="383" y="76" width="84" height="61" fill="#93c5fd"/><ellipse cx="425" cy="130" rx="26" ry="7" fill="#ffffff" stroke="#cbd5e1"/>'
    bev += '<path d="M398 150 q27 12 54 0" stroke="#dc2626" stroke-width="4" fill="none"/>'
    bev += pill(425, 164, 'संतृप्त विलयन (गर्म करने पर अधिक घुलता)', 240, '#6b3fa0')
    save('evap_sol', 640, 200, bev)

    # Small icons (air, stone, salt/sugar)
    save('air', 120, 120,
         '<ellipse cx="60" cy="60" rx="44" ry="30" fill="#e0f2fe" stroke="#0284c7" stroke-width="3"/>'
         '<path d="M26 54 h52 a10 10 0 1 0 -10 -10 M24 72 h62 a10 10 0 1 1 -10 10" stroke="#0369a1" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    save('stone_chaff', 120, 120,
         '<ellipse cx="42" cy="72" rx="24" ry="18" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>'
         '<ellipse cx="78" cy="68" rx="22" ry="16" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="52" rx="18" ry="12" fill="#eab308" stroke="#854d0e" stroke-width="2"/>')


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
