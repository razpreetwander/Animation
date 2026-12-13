#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG artwork for Poorvi VI Ch 13 (Hamara Bharat - Incredible India!)."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'poorvi_ch13_'


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def gid(svgname: str, key: str) -> str:
    return f'{PREFIX}{svgname}_{key}'


def lgrad(name: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{name}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330',
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w / 2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    s_sky = gid('hero', 'sky')
    s_hill = gid('hero', 'hill')
    s_riv = gid('hero', 'riv')
    s_gold = gid('hero', 'gold')
    defs = (
        lgrad(s_sky, '#fff7ed', '#fed7aa')
        + lgrad(s_hill, '#2f9e44', '#14532d')
        + lgrad(s_riv, '#74c0fc', '#1971c2', 1, 0)
        + lgrad(s_gold, '#ffd43b', '#e67700')
    )
    b = f'<rect width="720" height="230" fill="url(#{s_sky})"/>'
    # Sun + soft rays
    b += '<circle cx="88" cy="48" r="24" fill="#fcc419"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += (
            f'<line x1="{88 + math.cos(a) * 30:.0f}" y1="{48 + math.sin(a) * 30:.0f}" '
            f'x2="{88 + math.cos(a) * 40:.0f}" y2="{48 + math.sin(a) * 40:.0f}" '
            f'stroke="#f59f00" stroke-width="2.5" stroke-linecap="round"/>'
        )
    # Himalayan mountains + green hills + river
    b += '<polygon points="150,152 245,54 340,152" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'
    b += '<polygon points="245,54 218,92 238,86 248,96 266,82" fill="#ffffff"/>'
    b += '<polygon points="275,152 385,44 495,152" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
    b += '<polygon points="385,44 352,88 378,80 392,94 414,78" fill="#ffffff"/>'
    b += '<polygon points="430,152 525,68 625,152" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'
    b += f'<path d="M0 150 Q180 120 360 148 T720 134 V230 H0Z" fill="url(#{s_hill})"/>'
    b += f'<path d="M295 142 Q335 170 300 200 Q275 215 340 230 H405 Q350 208 368 182 Q392 158 348 142 Z" fill="url(#{s_riv})" opacity="0.88"/>'
    # Trees on green slopes
    for tx, ty in ((46, 152), (74, 160), (645, 146), (675, 154)):
        b += f'<rect x="{tx - 3}" y="{ty}" width="6" height="18" fill="#5c3a21"/>'
        b += f'<circle cx="{tx}" cy="{ty - 6}" r="14" fill="#15803d" stroke="#0f5132" stroke-width="1.5"/>'
    # Tricolour decorative unity ribbon arching above
    b += '<path d="M110 108 Q360 18 610 108" fill="none" stroke="#ea580c" stroke-width="4" stroke-linecap="round"/>'
    b += '<path d="M110 114 Q360 24 610 114" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
    b += '<path d="M110 120 Q360 30 610 120" fill="none" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
    # 4 Craft Medallions along foreground
    # 1. Aipan medallion
    b += '<circle cx="128" cy="166" r="34" fill="#991b1b" stroke="#ffffff" stroke-width="3"/>'
    b += '<rect x="108" y="146" width="40" height="40" fill="none" stroke="#ffffff" stroke-width="2"/>'
    b += '<polygon points="128,150 144,166 128,182 112,166" fill="none" stroke="#fde047" stroke-width="2"/>'
    b += '<circle cx="128" cy="166" r="5" fill="#ffffff"/>'
    b += pill(128, 211, 'Aipan · Uttarakhand', 132, '#991b1b', '#991b1b', '#fff1f2', 11)

    # 2. Dhokra brass medallion
    b += f'<circle cx="282" cy="166" r="34" fill="#fffbeb" stroke="#b45309" stroke-width="3"/>'
    b += f'<ellipse cx="282" cy="170" rx="16" ry="12" fill="url(#{s_gold})" stroke="#78350f" stroke-width="2"/>'
    b += f'<circle cx="297" cy="162" r="8" fill="url(#{s_gold})" stroke="#78350f" stroke-width="2"/>'
    b += '<path d="M304 162 q8 2 6 12" fill="none" stroke="#78350f" stroke-width="3" stroke-linecap="round"/>'
    b += '<rect x="270" y="178" width="5" height="10" fill="#b45309"/><rect x="288" y="178" width="5" height="10" fill="#b45309"/>'
    b += pill(282, 211, 'Dhokra · Odisha', 114, '#b45309', '#b45309', '#fffbeb', 11)

    # 3. Coconut shell bowl medallion
    b += '<circle cx="438" cy="166" r="34" fill="#f0fdf4" stroke="#15803d" stroke-width="3"/>'
    b += '<path d="M416 164 h44 a22 18 0 0 1 -44 0Z" fill="#7c2d12" stroke="#431407" stroke-width="2"/>'
    b += '<ellipse cx="438" cy="164" rx="22" ry="5" fill="#d97706" stroke="#431407" stroke-width="1.5"/>'
    b += '<rect x="430" y="181" width="16" height="6" rx="2" fill="#431407"/>'
    b += pill(438, 211, 'Coconut Craft · Kerala', 142, '#15803d', '#15803d', '#f0fdf4', 11)

    # 4. Kondapalli toy medallion
    b += '<circle cx="592" cy="166" r="34" fill="#eff6ff" stroke="#1d4ed8" stroke-width="3"/>'
    b += '<rect x="572" y="160" width="22" height="14" rx="3" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b += '<circle cx="583" cy="176" r="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b += '<ellipse cx="606" cy="166" rx="9" ry="7" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
    b += '<circle cx="614" cy="159" r="5" fill="#ffffff" stroke="#334155" stroke-width="1.8"/>'
    b += pill(592, 211, 'Kondapalli · AP', 116, '#1d4ed8', '#1d4ed8', '#eff6ff', 11)

    b += pill(360, 22, 'Unity in Diversity · Ek Bharat, Shreshtha Bharat', 350, '#14532d', '#15803d', '#ffffff', 13)
    save('hero', 720, 230, b, defs)


def build_cards_crafts() -> None:
    # 1. Aipan card (280x160)
    g_a = gid('aipan', 'red')
    d1 = lgrad(g_a, '#b91c1c', '#7f1d1d')
    b1 = '<rect width="280" height="160" rx="12" fill="#fff5f5"/>'
    b1 += f'<rect x="70" y="14" width="140" height="114" rx="6" fill="url(#{g_a})" stroke="#450a0a" stroke-width="2.5"/>'
    b1 += '<rect x="80" y="24" width="120" height="94" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-dasharray="5 3"/>'
    b1 += '<polygon points="140,34 176,71 140,108 104,71" fill="none" stroke="#ffffff" stroke-width="2.5"/>'
    b1 += '<polygon points="140,44 166,71 140,98 114,71" fill="none" stroke="#fef08a" stroke-width="2"/>'
    b1 += '<circle cx="140" cy="71" r="10" fill="#ffffff"/><circle cx="140" cy="71" r="4" fill="#b91c1c"/>'
    for dx, dy in ((92, 36), (188, 36), (92, 106), (188, 106)):
        b1 += f'<circle cx="{dx}" cy="{dy}" r="4" fill="#ffffff"/>'
    # Small rice flour paste bowl
    b1 += '<path d="M222 104 h36 a18 14 0 0 1 -36 0Z" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>'
    b1 += '<ellipse cx="240" cy="104" rx="18" ry="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
    b1 += pill(140, 144, 'Geru Red + White Rice Paste', 200, '#991b1b', '#b91c1c', '#ffffff', 11)
    save('craft_aipan', 280, 160, b1, d1)

    # 2. Dhokra card (280x160)
    g_d = gid('dhokra', 'brass')
    d2 = lgrad(g_d, '#fde047', '#b45309')
    b2 = '<rect width="280" height="160" rx="12" fill="#fffbeb"/>'
    b2 += '<ellipse cx="140" cy="122" rx="72" ry="11" fill="#00000015"/>'
    # Brass Dhokra elephant with coiled lines
    b2 += f'<rect x="92" y="54" width="76" height="44" rx="18" fill="url(#{g_d})" stroke="#78350f" stroke-width="2.5"/>'
    b2 += f'<circle cx="176" cy="64" r="18" fill="url(#{g_d})" stroke="#78350f" stroke-width="2.5"/>'
    b2 += '<path d="M192 66 q16 8 10 28 q-3 6 -8 2" fill="none" stroke="#b45309" stroke-width="7" stroke-linecap="round"/>'
    b2 += '<path d="M192 66 q16 8 10 28" fill="none" stroke="#78350f" stroke-width="2" stroke-linecap="round"/>'
    for lx in (100, 118, 142, 158):
        b2 += f'<rect x="{lx}" y="94" width="9" height="24" rx="3" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    # Coiled wire ornament on saddle
    b2 += '<rect x="114" y="48" width="34" height="24" rx="5" fill="#fef08a" stroke="#78350f" stroke-width="2"/>'
    b2 += '<circle cx="131" cy="60" r="6" fill="none" stroke="#92400e" stroke-width="2"/>'
    b2 += '<circle cx="182" cy="59" r="2.5" fill="#451a03"/>'
    b2 += '<path d="M188 74 q10 4 14 -2" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>'
    b2 += pill(140, 144, 'Lost-Wax Casting · Melted Brass', 214, '#92400e', '#d97706', '#ffffff', 11)
    save('craft_dhokra', 280, 160, b2, d2)

    # 3. Coconut shell craft card (280x160)
    g_c = gid('coconut', 'shell')
    d3 = lgrad(g_c, '#9a3412', '#431407')
    b3 = '<rect width="280" height="160" rx="12" fill="#f0fdf4"/>'
    b3 += '<ellipse cx="140" cy="122" rx="68" ry="10" fill="#00000015"/>'
    # Cup & saucer made from coconut shell
    b3 += f'<path d="M84 54 h86 a43 38 0 0 1 -86 0Z" fill="url(#{g_c})" stroke="#270e05" stroke-width="2.5"/>'
    b3 += '<ellipse cx="127" cy="54" rx="43" ry="11" fill="#b45309" stroke="#270e05" stroke-width="2"/>'
    b3 += '<ellipse cx="127" cy="55" rx="34" ry="7" fill="#fef3c7"/>'
    # Handle + wood base
    b3 += '<path d="M168 62 c22 -6 24 22 0 22" fill="none" stroke="#7c2d12" stroke-width="7" stroke-linecap="round"/>'
    b3 += '<rect x="108" y="92" width="38" height="14" rx="4" fill="#5c2d16" stroke="#270e05" stroke-width="2"/>'
    b3 += '<ellipse cx="127" cy="108" rx="48" ry="10" fill="#7c2d12" stroke="#270e05" stroke-width="2"/>'
    # Polish shine arc
    b3 += '<path d="M98 70 q6 14 18 18" fill="none" stroke="#fed7aa" stroke-width="2.5" stroke-linecap="round"/>'
    b3 += pill(140, 144, 'Polished Coconut Shell + Base', 206, '#15803d', '#15803d', '#ffffff', 11)
    save('craft_coconut', 280, 160, b3, d3)

    # 4. Kondapalli toys card (280x160)
    g_k = gid('kondapalli', 'wood')
    d4 = lgrad(g_k, '#fef08a', '#f59e0b')
    b4 = '<rect width="280" height="160" rx="12" fill="#eff6ff"/>'
    b4 += '<rect x="52" y="106" width="176" height="12" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    # Cart + blue wheel + bullock
    b4 += '<rect x="76" y="66" width="60" height="28" rx="4" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b4 += f'<path d="M82 66 Q106 34 130 66 Z" fill="url(#{g_k})" stroke="#b45309" stroke-width="2"/>'
    b4 += '<circle cx="106" cy="96" r="15" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
    b4 += '<circle cx="106" cy="96" r="4" fill="#ffffff"/>'
    for a in range(0, 180, 45):
        r = math.radians(a)
        b4 += f'<line x1="{106 - math.cos(r)*12:.1f}" y1="{96 - math.sin(r)*12:.1f}" x2="{106 + math.cos(r)*12:.1f}" y2="{96 + math.sin(r)*12:.1f}" stroke="#ffffff" stroke-width="1.5"/>'
    # Shaft + White ox
    b4 += '<line x1="136" y1="84" x2="180" y2="76" stroke="#78350f" stroke-width="3.5"/>'
    b4 += '<ellipse cx="188" cy="80" rx="24" ry="14" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
    b4 += '<circle cx="212" cy="68" r="10" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
    b4 += '<path d="M210 58 q-6 -10 -12 -6 M216 58 q6 -10 12 -6" fill="none" stroke="#dc2626" stroke-width="2.5" stroke-linecap="round"/>'
    b4 += '<rect x="174" y="92" width="5" height="14" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>'
    b4 += '<rect x="196" y="92" width="5" height="14" fill="#e2e8f0" stroke="#334155" stroke-width="1.5"/>'
    b4 += '<rect x="180" y="68" width="14" height="14" rx="2" fill="#ef4444"/>'
    b4 += pill(140, 144, 'Soft Wood + Makku + Colours', 200, '#1d4ed8', '#1d4ed8', '#ffffff', 11)
    save('craft_kondapalli', 280, 160, b4, d4)


def build_diagrams() -> None:
    # 1. Bharat nature + Ek Bharat video call classroom (640x210)
    g1 = gid('unity', 'bg')
    d1 = lgrad(g1, '#ecfdf5', '#d1fae5')
    b1 = f'<rect x="6" y="6" width="628" height="198" rx="14" fill="url(#{g1})" stroke="#15803d" stroke-width="2"/>'
    # Left panel: Bharat's natural wealth
    b1 += '<rect x="18" y="18" width="290" height="174" rx="10" fill="#ffffff" stroke="#86efac" stroke-width="2"/>'
    b1 += '<polygon points="36,128 95,52 154,128" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
    b1 += '<polygon points="95,52 76,78 96,72 114,78" fill="#ffffff"/>'
    b1 += '<polygon points="116,128 175,44 234,128" fill="#64748b" stroke="#334155" stroke-width="2"/>'
    b1 += '<polygon points="175,44 154,74 175,68 196,74" fill="#ffffff"/>'
    b1 += '<path d="M18 128 Q160 112 308 128 V162 H18 Z" fill="#22c55e"/>'
    b1 += '<path d="M142 126 Q180 140 164 162 H208 Q222 140 184 126 Z" fill="#38bdf8"/>'
    for tx in (44, 72, 246, 276):
        b1 += f'<rect x="{tx - 2}" y="114" width="4" height="14" fill="#78350f"/><circle cx="{tx}" cy="108" r="10" fill="#15803d"/>'
    b1 += pill(163, 174, 'Rivers, Lakes, Mountains &amp; Forests', 252, '#15803d', '#15803d', '#ecfdf5', 11)

    # Right panel: Video call classroom (4 state windows)
    b1 += '<rect x="328" y="18" width="294" height="174" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.5"/>'
    b1 += '<rect x="342" y="28" width="266" height="128" rx="8" fill="#1e293b"/>'
    wins = [
        (352, 36, 'Akanksha (UK)', '#ef4444'),
        (480, 36, 'Priyaranjan (OD)', '#f59e0b'),
        (352, 94, 'Chitra (KL)', '#22c55e'),
        (480, 94, 'Balamurali (AP)', '#3b82f6'),
    ]
    for wx, wy, lbl, col in wins:
        b1 += f'<rect x="{wx}" y="{wy}" width="118" height="50" rx="6" fill="#f8fafc" stroke="{col}" stroke-width="2"/>'
        b1 += f'<circle cx="{wx + 24}" cy="{wy + 20}" r="10" fill="#fed7aa" stroke="#78350f" stroke-width="1.5"/>'
        b1 += f'<path d="M{wx + 12} {wy + 40} q12 -12 24 0" fill="{col}"/>'
        b1 += f'<text x="{wx + 76}" y="{wy + 29}" font-size="9.5" font-weight="700" fill="#1e293b" text-anchor="middle">{lbl}</text>'
    b1 += pill(475, 174, 'Ek Bharat, Shreshtha Bharat Call', 246, '#1d4ed8', '#1d4ed8', '#ffffff', 11)
    save('bharat_unity_scene', 640, 210, b1, d1)

    # 2. Dhokra Lost-Wax Casting 4-step Diagram (640x210)
    g2 = gid('dhokra_proc', 'brass')
    d2 = lgrad(g2, '#fde047', '#d97706')
    b2 = '<rect x="6" y="6" width="628" height="198" rx="14" fill="#fffbeb" stroke="#b85c00" stroke-width="2"/>'
    steps = [
        (86, '1. Clay Core', '#a8a29e', '#57534e'),
        (238, '2. Wax + Carving', '#fde047', '#ca8a04'),
        (390, '3. Heat: Wax Out', '#fb923c', '#c2410c'),
        (546, '4. Brass Poured', '#f59e0b', '#78350f'),
    ]
    for i, (sx, lbl, fillc, strkc) in enumerate(steps):
        b2 += f'<rect x="{sx - 58}" y="24" width="116" height="122" rx="10" fill="#ffffff" stroke="{strkc}" stroke-width="2"/>'
        if i == 0:
            b2 += f'<ellipse cx="{sx}" cy="84" rx="26" ry="22" fill="{fillc}" stroke="{strkc}" stroke-width="2.5"/>'
        elif i == 1:
            b2 += f'<ellipse cx="{sx}" cy="84" rx="28" ry="24" fill="{fillc}" stroke="{strkc}" stroke-width="2.5"/>'
            b2 += '<path d="M220 78 h36 M220 90 h36" stroke="#92400e" stroke-width="2" stroke-dasharray="4 3"/>'
        elif i == 2:
            b2 += '<ellipse cx="390" cy="76" rx="28" ry="22" fill="#d6d3d1" stroke="#57534e" stroke-width="2.5"/>'
            b2 += '<path d="M390 98 v20" stroke="#facc15" stroke-width="5" stroke-linecap="round"/>'
            b2 += '<path d="M368 124 q10 -12 22 0 q10 -12 22 0" fill="#ef4444"/>'
        else:
            b2 += f'<ellipse cx="{sx}" cy="92" rx="24" ry="18" fill="url(#{g2})" stroke="{strkc}" stroke-width="2.5"/>'
            b2 += '<path d="M530 40 h32 l-8 24 h-16 z" fill="#78350f"/>'
            b2 += '<line x1="546" y1="64" x2="546" y2="76" stroke="#f59e0b" stroke-width="5"/>'
        b2 += pill(sx, 168, lbl, 128, '#1d2330', strkc, '#ffffff', 11)
        if i < 3:
            ax = sx + 62
            b2 += f'<path d="M{ax} 85 h22 l-6 -5 m6 5 l-6 5" fill="none" stroke="#b45309" stroke-width="2.5" stroke-linecap="round"/>'
    save('dhokra_process', 640, 210, b2, d2)

    # 3. Coconut Shell Craft & Kondapalli Toys Process (640x200)
    b3 = '<rect x="6" y="6" width="628" height="188" rx="14" fill="#f8fafc" stroke="#1558b0" stroke-width="2"/>'
    # Left: Coconut
    b3 += '<rect x="18" y="18" width="290" height="164" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="2"/>'
    b3 += '<text x="163" y="42" font-size="14" font-weight="700" fill="#15803d" text-anchor="middle">Coconut Shell Craft (Kerala)</text>'
    b3 += '<circle cx="66" cy="96" r="22" fill="#7c2d12" stroke="#431407" stroke-width="2"/>'
    b3 += '<path d="M96 96 h20 l-5 -4 m5 4 l-5 4" fill="none" stroke="#15803d" stroke-width="2.2"/>'
    b3 += '<rect x="122" y="76" width="42" height="36" rx="4" fill="#fde68a" stroke="#92400e" stroke-width="2"/>'
    b3 += '<text x="143" y="98" font-size="10" font-weight="700" fill="#78350f" text-anchor="middle">Sandpaper</text>'
    b3 += '<path d="M172 96 h20 l-5 -4 m5 4 l-5 4" fill="none" stroke="#15803d" stroke-width="2.2"/>'
    b3 += '<path d="M202 88 h54 a27 22 0 0 1 -54 0Z" fill="#9a3412" stroke="#431407" stroke-width="2"/>'
    b3 += '<rect x="218" y="110" width="22" height="8" fill="#431407"/>'
    b3 += pill(163, 156, 'Clean · Smooth · Base · Polish', 236, '#15803d', '#15803d', '#ffffff', 11)

    # Right: Kondapalli
    b3 += '<rect x="332" y="18" width="290" height="164" rx="10" fill="#fff7ed" stroke="#b85c00" stroke-width="2"/>'
    b3 += '<text x="477" y="42" font-size="14" font-weight="700" fill="#b85c00" text-anchor="middle">Kondapalli Toys (Andhra Pradesh)</text>'
    b3 += '<rect x="348" y="78" width="44" height="32" rx="4" fill="#e9c46a" stroke="#92400e" stroke-width="2"/>'
    b3 += '<text x="370" y="98" font-size="10" font-weight="700" fill="#78350f" text-anchor="middle">Wood</text>'
    b3 += '<text x="406" y="99" font-size="16" font-weight="700" fill="#b85c00" text-anchor="middle">+</text>'
    b3 += '<path d="M418 88 h56 a28 20 0 0 1 -56 0Z" fill="#fef3c7" stroke="#92400e" stroke-width="2"/>'
    b3 += '<text x="446" y="83" font-size="10" font-weight="700" fill="#92400e" text-anchor="middle">Makku</text>'
    b3 += '<path d="M482 96 h20 l-5 -4 m5 4 l-5 4" fill="none" stroke="#b85c00" stroke-width="2.2"/>'
    b3 += '<circle cx="536" cy="92" r="22" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>'
    b3 += '<rect x="522" y="84" width="28" height="16" rx="3" fill="#ef4444"/>'
    b3 += '<circle cx="536" cy="102" r="7" fill="#facc15" stroke="#1e293b" stroke-width="1.5"/>'
    b3 += pill(477, 156, 'Carve · Join (Makku) · Paint', 236, '#b85c00', '#b85c00', '#ffffff', 11)
    save('kondapalli_coconut_process', 640, 200, b3, '')

    # 4. Grammar chart: Sequence Words & Simple Present Tense (640x195)
    b4 = '<rect x="6" y="6" width="628" height="183" rx="14" fill="#f6f0ff" stroke="#6b3fa0" stroke-width="2"/>'
    b4 += '<text x="320" y="34" font-size="14" font-weight="700" fill="#6b3fa0" text-anchor="middle">Sequence Expressions (Order of Actions)</text>'
    seq = [
        (110, 64, 'to begin / first', '#15803d', '#ecfdf5', 146),
        (320, 64, 'then / after that / next', '#1558b0', '#eff6ff', 194),
        (530, 64, 'finally / at last', '#b4232c', '#fff1f1', 146),
    ]
    for sx, sy, lbl, col, bg, w in seq:
        b4 += pill(sx, sy, lbl, w, col, col, bg, 12)
    b4 += '<path d="M188 64 h26 l-5 -4 m5 4 l-5 4" fill="none" stroke="#6b3fa0" stroke-width="2"/>'
    b4 += '<path d="M422 64 h26 l-5 -4 m5 4 l-5 4" fill="none" stroke="#6b3fa0" stroke-width="2"/>'
    b4 += '<rect x="24" y="102" width="284" height="72" rx="10" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b4 += '<text x="166" y="128" font-size="13.5" font-weight="700" fill="#1558b0" text-anchor="middle">I / you / we / they + base verb</text>'
    b4 += '<text x="166" y="154" font-size="12" fill="#1d2330" text-anchor="middle">I know · We ask · They make</text>'
    b4 += '<rect x="332" y="102" width="284" height="72" rx="10" fill="#ffffff" stroke="#b85c00" stroke-width="2"/>'
    b4 += '<text x="474" y="128" font-size="13.5" font-weight="700" fill="#b85c00" text-anchor="middle">he / she / it + verb (-s / -es)</text>'
    b4 += '<text x="474" y="154" font-size="12" fill="#1d2330" text-anchor="middle">He speaks · She tells · It practises</text>'
    save('grammar_sequence_tense', 640, 195, b4, '')

    # 5. Gakkad Bharta Listening Flow (640x185)
    b5 = '<rect x="6" y="6" width="628" height="173" rx="14" fill="#fff6e8" stroke="#b85c00" stroke-width="2"/>'
    # Gakkad
    b5 += '<rect x="20" y="22" width="180" height="140" rx="10" fill="#ffffff" stroke="#d97706" stroke-width="2"/>'
    b5 += '<circle cx="88" cy="72" r="18" fill="#eab308" stroke="#92400e" stroke-width="2"/>'
    b5 += '<circle cx="128" cy="76" r="18" fill="#facc15" stroke="#92400e" stroke-width="2"/>'
    b5 += '<path d="M74 102 q14 -12 28 0 q14 -12 28 0" fill="#ef4444"/>'
    b5 += pill(110, 138, 'Wheat Gakkad (Roasted)', 160, '#92400e', '#d97706', '#fffbeb', 11)
    # Bharta
    b5 += '<rect x="230" y="22" width="180" height="140" rx="10" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
    b5 += '<ellipse cx="294" cy="74" rx="16" ry="22" fill="#7e22ce" stroke="#4c1d95" stroke-width="2"/>'
    b5 += '<circle cx="344" cy="78" r="16" fill="#ef4444" stroke="#991b1b" stroke-width="2"/>'
    b5 += '<circle cx="344" cy="62" r="4" fill="#15803d"/>'
    b5 += pill(320, 138, 'Roasted Brinjal &amp; Tomato', 164, '#6b3fa0', '#6b3fa0', '#faf5ff', 11)
    # Serve
    b5 += '<rect x="440" y="22" width="180" height="140" rx="10" fill="#ffffff" stroke="#15803d" stroke-width="2"/>'
    b5 += '<path d="M484 82 h92 a42 26 0 0 1 -92 0Z" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
    b5 += '<path d="M490 80 Q530 56 570 80 Z" fill="#f59e0b" stroke="#92400e" stroke-width="1.8"/>'
    b5 += '<circle cx="530" cy="68" r="7" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>'
    b5 += pill(530, 138, 'Crumble + Bharta + Ghee', 162, '#15803d', '#15803d', '#f0fdf4', 11)
    b5 += '<text x="215" y="96" font-size="18" font-weight="700" fill="#b85c00" text-anchor="middle">+</text>'
    b5 += '<path d="M414 90 h20 l-5 -4 m5 4 l-5 4" fill="none" stroke="#15803d" stroke-width="2.5"/>'
    save('gakkad_bharta_flow', 640, 185, b5, '')


def build_icons() -> None:
    # Custom 120x120 icons
    # 1. aipan_icon
    save('aipan_icon', 120, 120,
         shadow() + '<rect x="20" y="20" width="80" height="80" rx="8" fill="#b91c1c" stroke="#7f1d1d" stroke-width="3"/>'
         '<rect x="28" y="28" width="64" height="64" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="4 3"/>'
         '<polygon points="60,34 86,60 60,86 34,60" fill="none" stroke="#ffffff" stroke-width="2.5"/>'
         '<circle cx="60" cy="60" r="8" fill="#fef08a"/>')
    # 2. dhokra_icon
    save('dhokra_icon', 120, 120,
         shadow() + '<ellipse cx="56" cy="64" rx="28" ry="20" fill="#eab308" stroke="#78350f" stroke-width="3"/>'
         '<circle cx="84" cy="52" r="12" fill="#facc15" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M94 54 q10 6 6 20" fill="none" stroke="#b45309" stroke-width="4.5" stroke-linecap="round"/>'
         '<rect x="40" y="80" width="7" height="16" fill="#ca8a04" stroke="#78350f" stroke-width="2"/>'
         '<rect x="66" y="80" width="7" height="16" fill="#ca8a04" stroke="#78350f" stroke-width="2"/>')
    # 3. coconut_icon
    save('coconut_icon', 120, 120,
         shadow() + '<path d="M22 58 h76 a38 30 0 0 1 -76 0Z" fill="#7c2d12" stroke="#431407" stroke-width="3"/>'
         '<ellipse cx="60" cy="58" rx="38" ry="9" fill="#b45309" stroke="#431407" stroke-width="2"/>'
         '<rect x="44" y="88" width="32" height="9" rx="3" fill="#431407"/>')
    # 4. kondapalli_icon
    save('kondapalli_icon', 120, 120,
         shadow() + '<rect x="20" y="84" width="80" height="10" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
         '<rect x="28" y="48" width="38" height="24" rx="4" fill="#f59e0b" stroke="#78350f" stroke-width="2.5"/>'
         '<circle cx="47" cy="76" r="11" fill="#2563eb" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<ellipse cx="82" cy="62" rx="14" ry="10" fill="#ffffff" stroke="#334155" stroke-width="2.5"/>'
         '<circle cx="94" cy="50" r="7" fill="#ffffff" stroke="#334155" stroke-width="2"/>')
    # 5. madhubani_icon
    save('madhubani_icon', 120, 120,
         shadow() + '<rect x="18" y="20" width="84" height="80" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
         '<path d="M36 60 Q60 36 86 60 Q60 84 36 60 Z" fill="#ef4444" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="36,60 22,48 22,72" fill="#22c55e" stroke="#1e293b" stroke-width="2"/>'
         '<circle cx="74" cy="56" r="3" fill="#ffffff"/><path d="M52 48 v24 M62 46 v28" stroke="#facc15" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_cards_crafts()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
