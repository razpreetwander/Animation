#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 3 (तंतु से वस्त्र)."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".8">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 110, rx: float = 36) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('ch3_hero_sky', '#fff3bf', '#d3f9d8')
        + lgrad('ch3_hero_wood', '#d9a066', '#8d5524')
        + lgrad('ch3_hero_cloth', '#ff922b', '#e8590c')
        + rgrad('ch3_hero_cot', '#ffffff', '#e9ecef')
    )
    b = '<rect width="720" height="230" fill="url(#ch3_hero_sky)"/>'
    b += '<path d="M0 155 Q190 120 380 152 T720 138 V230 H0Z" fill="#74c69d"/>'
    b += '<path d="M0 182 Q240 156 480 184 T720 172 V230 H0Z" fill="#40916c"/>'
    # Sun
    b += '<circle cx="655" cy="46" r="24" fill="#ffd43b"/>'

    # Left: Cotton plant + bolls
    b += '<path d="M88 208 Q84 148 92 98" stroke="#2b8a3e" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += '<path d="M88 158 Q60 142 46 122 M90 132 Q122 116 136 100" stroke="#2b8a3e" stroke-width="4" fill="none" stroke-linecap="round"/>'
    for bx, by in ((46, 118), (92, 92), (138, 96)):
        b += f'<path d="M{bx-14} {by+6} l14 10 l14 -10 l-6 14 h-16Z" fill="#5c3d1e"/>'
        for dx, dy, r in ((-7, -4, 10), (7, -4, 10), (0, -10, 11), (0, 2, 9)):
            b += f'<circle cx="{bx+dx}" cy="{by+dy}" r="{r}" fill="url(#ch3_hero_cot)" stroke="#ced4da" stroke-width="1.2"/>'

    # Tall Jute stalks beside cotton
    for jx in (170, 184, 198):
        b += f'<line x1="{jx}" y1="210" x2="{jx+4}" y2="95" stroke="#b08938" stroke-width="4.5" stroke-linecap="round"/>'
        b += f'<ellipse cx="{jx+10}" cy="112" rx="9" ry="3.5" transform="rotate(-25 {jx+10} 112)" fill="#52b788"/>'

    # Center: Classic Charkha spinning wheel
    b += '<rect x="248" y="190" width="188" height="14" rx="5" fill="url(#ch3_hero_wood)" stroke="#5c3310" stroke-width="2.5"/>'
    b += '<rect x="275" y="128" width="12" height="64" rx="4" fill="url(#ch3_hero_wood)" stroke="#5c3310" stroke-width="2"/>'
    b += '<rect x="404" y="152" width="10" height="40" rx="3" fill="url(#ch3_hero_wood)" stroke="#5c3310" stroke-width="2"/>'
    # Drive belt
    b += '<line x1="281" y1="86" x2="412" y2="156" stroke="#495057" stroke-width="2"/>'
    b += '<line x1="281" y1="168" x2="412" y2="162" stroke="#495057" stroke-width="2"/>'
    # Spoked wheel
    b += '<circle cx="281" cy="127" r="41" fill="none" stroke="#8d5524" stroke-width="7"/>'
    b += '<circle cx="281" cy="127" r="41" fill="none" stroke="#e6b875" stroke-width="2"/>'
    for k in range(6):
        a = k * math.pi / 3
        b += f'<line x1="281" y1="127" x2="{281+math.cos(a)*39:.1f}" y2="{127+math.sin(a)*39:.1f}" stroke="#7f4f24" stroke-width="2.5"/>'
    b += '<circle cx="281" cy="127" r="7" fill="#5c3310"/>'
    # Spindle + white yarn cone
    b += '<line x1="395" y1="159" x2="444" y2="159" stroke="#343a40" stroke-width="3.5" stroke-linecap="round"/>'
    b += '<ellipse cx="424" cy="159" rx="14" ry="8" fill="#ffffff" stroke="#adb5bd" stroke-width="1.8"/>'

    # Right: Woven cloth + wool ball + cocoon
    b += '<rect x="520" y="96" width="104" height="86" rx="8" fill="url(#ch3_hero_cloth)" stroke="#9c360c" stroke-width="2.5"/>'
    for gx in range(534, 620, 18):
        b += f'<line x1="{gx}" y1="98" x2="{gx}" y2="180" stroke="#ffd8a8" stroke-width="5" opacity=".75"/>'
    for gy in range(110, 178, 18):
        b += f'<line x1="522" y1="{gy}" x2="622" y2="{gy}" stroke="#fff4e6" stroke-width="4" opacity=".6"/>'
    # Wool ball
    b += '<circle cx="654" cy="176" r="24" fill="#a61e4d" stroke="#5f0f40" stroke-width="2.5"/>'
    b += '<path d="M636 168 q18 -10 34 2 M634 180 q20 8 36 -4" stroke="#ffdeeb" stroke-width="2.5" fill="none"/>'
    b += '<path d="M666 196 q18 12 30 -2" stroke="#a61e4d" stroke-width="3" fill="none" stroke-linecap="round"/>'

    # Top badges
    badges = [
        (135, 34, 'तंतु (रेशे)', '#1f7a3a', '#ebfbee'),
        (290, 34, 'कताई', '#1558b0', '#eef5ff'),
        (430, 34, 'बुनाई व बंधाई', '#6b3fa0', '#f6f0ff'),
        (575, 34, 'वस्त्र', '#b4232c', '#fff1f1'),
    ]
    for bx, by, lbl, st, bg in badges:
        b += pill(bx, by, lbl, len(lbl) * 9.2 + 26, st, st, bg, 14)

    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Fiber -> Yarn -> Fabric flow
    defs1 = (
        lgrad('ch3_flow_bg', '#f8fafc', '#eef5ff')
        + lgrad('ch3_flow_yarn', '#339af0', '#1864ab')
        + lgrad('ch3_flow_cloth', '#f06595', '#a61e4d')
    )
    b1 = '<rect x="6" y="6" width="648" height="173" rx="14" fill="url(#ch3_flow_bg)" stroke="#93c5fd" stroke-width="2"/>'
    xs = [92, 265, 438, 578]
    # Stage 1: Raw fibers
    b1 += '<rect x="22" y="22" width="140" height="140" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    for dy in (-10, 0, 10, 18):
        b1 += f'<path d="M46 {78+dy} Q92 {64+dy} 138 {78+dy}" stroke="#64748b" stroke-width="3" fill="none"/>'
    b1 += pill(92, 134, 'तंतु (रेशे)', 112, '#1558b0', '#1558b0', '#eef5ff', 13)

    # Stage 2: Spinning (कताई)
    b1 += '<rect x="195" y="22" width="140" height="140" rx="12" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b1 += '<path d="M230 56 Q265 44 265 88" stroke="#94a3b8" stroke-width="4" fill="none"/>'
    b1 += '<line x1="265" y1="42" x2="265" y2="108" stroke="#475569" stroke-width="3"/>'
    b1 += '<circle cx="265" cy="92" r="10" fill="#1f7a3a"/>'
    b1 += pill(265, 134, 'कताई से तागा', 118, '#1f7a3a', '#1f7a3a', '#eefaf0', 13)

    # Stage 3: Yarn Spool
    b1 += '<rect x="368" y="22" width="140" height="140" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2"/>'
    b1 += '<rect x="418" y="46" width="40" height="58" rx="4" fill="url(#ch3_flow_yarn)" stroke="#1864ab" stroke-width="2"/>'
    b1 += '<ellipse cx="438" cy="46" rx="24" ry="6" fill="#d9a066" stroke="#78350f" stroke-width="2"/>'
    b1 += '<ellipse cx="438" cy="104" rx="24" ry="6" fill="#d9a066" stroke="#78350f" stroke-width="2"/>'
    b1 += pill(438, 134, 'तागा / धागा', 112, '#b85c00', '#b85c00', '#fff6e8', 13)

    # Stage 4: Fabric
    b1 += '<rect x="526" y="22" width="114" height="140" rx="12" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b1 += '<rect x="550" y="42" width="66" height="60" rx="6" fill="url(#ch3_flow_cloth)" stroke="#881337" stroke-width="2"/>'
    for gx in (564, 578, 592, 606):
        b1 += f'<line x1="{gx}" y1="44" x2="{gx}" y2="100" stroke="#ffe3ec" stroke-width="2.5"/>'
    for gy in (56, 72, 88):
        b1 += f'<line x1="552" y1="{gy}" x2="614" y2="{gy}" stroke="#ffdeeb" stroke-width="2.5"/>'
    b1 += pill(583, 134, 'वस्त्र', 84, '#b4232c', '#b4232c', '#fff1f1', 13)

    for ax in (166, 339, 510):
        b1 += f'<path d="M{ax} 86 h18 m-6 -6 l6 6 l-6 6" stroke="#1d2330" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    save('fiber_to_fabric_flow', 660, 185, b1, defs1)

    # 2. Silkworm & Cocoon
    defs2 = lgrad('ch3_silk_leaf', '#8ce99a', '#2b8a3e') + rgrad('ch3_silk_coc', '#fff9db', '#fcc419')
    b2 = '<rect x="6" y="6" width="628" height="183" rx="14" fill="#fff9f0" stroke="#ffd8a8" stroke-width="2"/>'
    # Leaf + Silkworm
    b2 += '<path d="M36 125 Q115 48 205 95 Q130 165 36 125Z" fill="url(#ch3_silk_leaf)" stroke="#1b4332" stroke-width="2.5"/>'
    for i, (cx, cy) in enumerate(((72, 102), (92, 96), (112, 94), (132, 96), (150, 101))):
        b2 += f'<circle cx="{cx}" cy="{cy}" r="{10-i*0.3}" fill="#d8f3dc" stroke="#2d6a4f" stroke-width="2"/>'
    b2 += '<circle cx="155" cy="99" r="2.2" fill="#1b1b1b"/>'
    b2 += pill(120, 158, 'रेशम-कीट', 120, '#1f7a3a', '#1f7a3a', '#ffffff', 13)

    # Cocoon
    b2 += '<ellipse cx="320" cy="92" rx="46" ry="30" fill="url(#ch3_silk_coc)" stroke="#e67700" stroke-width="2.5"/>'
    for d in (-18, -6, 6, 18):
        b2 += f'<path d="M{300+d} 70 Q{320} {92+d*0.5} {340-d} 114" stroke="#f08c00" stroke-width="1.6" fill="none" opacity=".6"/>'
    b2 += pill(320, 158, 'कोकून', 100, '#b85c00', '#b85c00', '#ffffff', 13)

    # Unwinding silk reel
    b2 += '<path d="M366 90 C410 72 440 112 486 88" stroke="#f59f00" stroke-width="3" fill="none"/>'
    b2 += '<rect x="488" y="54" width="66" height="72" rx="10" fill="#ffe066" stroke="#b85c00" stroke-width="2.5"/>'
    for ry in range(66, 120, 10):
        b2 += f'<line x1="490" y1="{ry}" x2="552" y2="{ry}" stroke="#f08c00" stroke-width="2"/>'
    b2 += pill(521, 158, 'रेशमी तंतु', 124, '#b4232c', '#b4232c', '#ffffff', 13)

    b2 += '<path d="M214 96 h38 m-6 -6 l6 6 l-6 6" stroke="#b85c00" stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    b2 += '<path d="M405 70 h48 m-6 -6 l6 6 l-6 6" stroke="#b85c00" stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    save('silkworm_cocoon', 640, 195, b2, defs2)

    # 3. Cotton Crop + Ginning (कपास ओटना)
    defs3 = lgrad('ch3_gin_soil', '#495057', '#212529') + rgrad('ch3_gin_ball', '#ffffff', '#e9ecef')
    b3 = '<rect x="6" y="6" width="648" height="198" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # Left panel: Cotton plant on black soil + sun
    b3 += '<rect x="18" y="18" width="295" height="174" rx="12" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2"/>'
    b3 += '<circle cx="278" cy="48" r="18" fill="#ffd43b" stroke="#f08c00" stroke-width="2"/>'
    b3 += '<rect x="20" y="150" width="291" height="40" rx="8" fill="url(#ch3_gin_soil)"/>'
    b3 += '<path d="M125 150 Q122 105 130 68 M126 114 Q96 96 86 80 M128 96 Q165 82 182 70" stroke="#2b8a3e" stroke-width="5" fill="none" stroke-linecap="round"/>'
    for bx, by in ((86, 78), (182, 68)):
        b3 += f'<path d="M{bx-12} {by+4} l12 8 l12 -8" stroke="#5c3d1e" stroke-width="3" fill="none"/>'
        for dx, dy, r in ((-6, -4, 9), (6, -4, 9), (0, -9, 10)):
            b3 += f'<circle cx="{bx+dx}" cy="{by+dy}" r="{r}" fill="url(#ch3_gin_ball)" stroke="#adb5bd" stroke-width="1.2"/>'
    b3 += pill(105, 42, 'कपास गोलक', 112, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    b3 += pill(222, 170, 'काली मृदा · उष्ण जलवायु', 164, '#1d2330', '#495057', '#ffffff', 11)

    # Right panel: Cotton Ginning (कंकतन)
    b3 += '<rect x="330" y="18" width="312" height="174" rx="12" fill="#fff6e8" stroke="#b85c00" stroke-width="2"/>'
    # Fluffy cotton mass
    for cx, cy, r in ((405, 86, 22), (430, 82, 24), (452, 92, 20), (420, 102, 20)):
        b3 += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffffff" stroke="#adb5bd" stroke-width="1.5"/>'
    # Steel comb
    b3 += '<rect x="462" y="64" width="68" height="16" rx="5" fill="#495057"/>'
    for tx in range(468, 528, 9):
        b3 += f'<line x1="{tx}" y1="80" x2="{tx}" y2="112" stroke="#343a40" stroke-width="3" stroke-linecap="round"/>'
    # Separated dark seeds falling
    for sx, sy in ((482, 128), (506, 134), (494, 146), (520, 142)):
        b3 += f'<ellipse cx="{sx}" cy="{sy}" rx="6" ry="4" transform="rotate(20 {sx} {sy})" fill="#3b2416"/>'
    b3 += pill(415, 168, 'रुई अलग', 94, '#1558b0', '#1558b0', '#ffffff', 12)
    b3 += pill(555, 168, 'बीज पृथक', 98, '#b4232c', '#b4232c', '#ffffff', 12)
    b3 += pill(486, 38, 'कंकतन द्वारा कपास ओटना', 194, '#b85c00', '#b85c00', '#ffffff', 13)
    save('cotton_ginning', 660, 210, b3, defs3)

    # 4. Jute Retting & Stripping (पटसन)
    defs4 = lgrad('ch3_jute_wat', '#a5d8ff', '#339af0') + lgrad('ch3_jute_fib', '#ffe066', '#d97706')
    b4 = '<rect x="6" y="6" width="648" height="188" rx="14" fill="#eefaf0" stroke="#8ce99a" stroke-width="2"/>'
    # Panel 1: Rainy season jute crop
    b4 += '<rect x="18" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b4 += '<path d="M58 46 Q68 30 88 36 Q104 26 118 42 Q128 46 116 56 H64 Q52 54 58 46Z" fill="#94a3b8"/>'
    for rx in (72, 90, 108):
        b4 += f'<line x1="{rx}" y1="60" x2="{rx-4}" y2="74" stroke="#339af0" stroke-width="2.5" stroke-linecap="round"/>'
    for sx in (80, 100, 120, 140):
        b4 += f'<line x1="{sx}" y1="142" x2="{sx}" y2="74" stroke="#2f9e44" stroke-width="5" stroke-linecap="round"/>'
    b4 += pill(117, 160, 'वर्षा ऋतु · तने की कटाई', 176, '#1f7a3a', '#1f7a3a', '#eefaf0', 11.5)

    # Panel 2: Retting in water
    b4 += '<rect x="231" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b4 += '<rect x="252" y="64" width="156" height="72" rx="10" fill="url(#ch3_jute_wat)" stroke="#1864ab" stroke-width="2"/>'
    for sy in (92, 102, 112):
        b4 += f'<line x1="272" y1="{sy}" x2="388" y2="{sy}" stroke="#8d6e36" stroke-width="6" stroke-linecap="round"/>'
    b4 += '<rect x="322" y="84" width="12" height="36" rx="3" fill="#c92a2a"/>'
    b4 += pill(330, 160, 'तने को जल में डुबाना', 166, '#1558b0', '#1558b0', '#eef5ff', 12)

    # Panel 3: Stripping fibers
    b4 += '<rect x="444" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2"/>'
    b4 += '<rect x="480" y="72" width="126" height="14" rx="5" fill="#c9a36b" stroke="#78350f" stroke-width="2"/>'
    for fy in (94, 104, 114, 124):
        b4 += f'<path d="M510 84 Q545 {fy} 608 {fy+4}" stroke="url(#ch3_jute_fib)" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b4 += pill(543, 160, 'हाथों द्वारा तंतु पृथक', 166, '#b85c00', '#b85c00', '#fff6e8', 12)

    for ax in (218, 431):
        b4 += f'<path d="M{ax} 96 h10" stroke="#1d2330" stroke-width="3"/>'
    save('jute_retting', 660, 200, b4, defs4)

    # 5. Spinning Devices: Takli + Charkha
    defs5 = lgrad('ch3_spin_wood', '#e6b875', '#8d5524')
    b5 = '<rect x="6" y="6" width="648" height="198" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    # Left: Takli
    b5 += '<rect x="18" y="18" width="295" height="174" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b5 += '<ellipse cx="115" cy="54" rx="34" ry="18" fill="#f1f5f9" stroke="#94a3b8" stroke-width="2"/>'
    b5 += '<path d="M148 54 Q175 68 175 96" stroke="#334155" stroke-width="2.5" fill="none"/>'
    b5 += '<line x1="175" y1="88" x2="175" y2="150" stroke="#495057" stroke-width="4" stroke-linecap="round"/>'
    b5 += '<ellipse cx="175" cy="134" rx="22" ry="6" fill="url(#ch3_spin_wood)" stroke="#5c3310" stroke-width="2"/>'
    b5 += '<path d="M196 112 a16 10 0 0 1 0 22" stroke="#1558b0" stroke-width="2" fill="none" stroke-dasharray="3 2"/>'
    b5 += pill(100, 102, 'रुई का पुंज', 100, '#495057', '#64748b', '#f8fafc', 12)
    b5 += pill(165, 170, 'तकली (हस्त तकुआ)', 166, '#1558b0', '#1558b0', '#eef5ff', 13)

    # Right: Charkha
    b5 += '<rect x="330" y="18" width="312" height="174" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
    b5 += '<rect x="366" y="140" width="220" height="12" rx="4" fill="url(#ch3_spin_wood)" stroke="#5c3310" stroke-width="2"/>'
    b5 += '<circle cx="420" cy="96" r="36" fill="none" stroke="#8d5524" stroke-width="6"/>'
    for k in range(6):
        a = k * math.pi / 3
        b5 += f'<line x1="420" y1="96" x2="{420+math.cos(a)*34:.1f}" y2="{96+math.sin(a)*34:.1f}" stroke="#7f4f24" stroke-width="2"/>'
    b5 += '<line x1="420" y1="60" x2="546" y2="112" stroke="#475569" stroke-width="1.8"/>'
    b5 += '<line x1="420" y1="132" x2="546" y2="118" stroke="#475569" stroke-width="1.8"/>'
    b5 += '<rect x="536" y="102" width="10" height="38" fill="#8d5524"/>'
    b5 += '<line x1="530" y1="115" x2="578" y2="115" stroke="#1e293b" stroke-width="3"/>'
    b5 += '<ellipse cx="562" cy="115" rx="12" ry="7" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>'
    b5 += pill(486, 170, 'चरखा (हाथ से कताई)', 176, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    save('spinning_devices', 660, 210, b5, defs5)

    # 6. Weaving vs Knitting (बुनाई तथा बंधाई)
    defs6 = lgrad('ch3_weave_loom', '#d9a066', '#7f4f24')
    b6 = '<rect x="6" y="6" width="648" height="193" rx="14" fill="#fff1f1" stroke="#fca5a5" stroke-width="2"/>'
    # Left: Weaving (2 sets of yarn)
    b6 += '<rect x="18" y="18" width="295" height="169" rx="12" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b6 += '<rect x="78" y="34" width="174" height="106" rx="6" fill="none" stroke="url(#ch3_weave_loom)" stroke-width="7"/>'
    for i, wx in enumerate(range(98, 240, 22)):
        b6 += f'<line x1="{wx}" y1="38" x2="{wx}" y2="136" stroke="#1558b0" stroke-width="6"/>'
    for j, wy in enumerate(range(54, 130, 20)):
        b6 += f'<line x1="82" y1="{wy}" x2="248" y2="{wy}" stroke="#f59f00" stroke-width="6" stroke-dasharray="16 6" stroke-dashoffset="{(j%2)*11}"/>'
    b6 += pill(165, 164, 'बुनाई (तागों के दो सेट)', 186, '#b4232c', '#b4232c', '#fff1f1', 12.5)

    # Right: Knitting (1 single yarn)
    b6 += '<rect x="330" y="18" width="312" height="169" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
    # Knitting needles
    b6 += '<line x1="398" y1="36" x2="518" y2="116" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>'
    b6 += '<circle cx="398" cy="36" r="6" fill="#6b3fa0"/>'
    b6 += '<line x1="574" y1="36" x2="454" y2="116" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>'
    b6 += '<circle cx="574" cy="36" r="6" fill="#6b3fa0"/>'
    # Single purple knitted fabric loops
    b6 += '<path d="M432 82 H540 L534 134 H438 Z" fill="#f3f0ff" stroke="#7048e8" stroke-width="2.5"/>'
    for ky in (96, 112, 126):
        b6 += f'<path d="M446 {ky} q12 -10 24 0 q12 -10 24 0 q12 -10 24 0" stroke="#7048e8" stroke-width="3" fill="none"/>'
    b6 += pill(486, 164, 'बंधाई (एकल तागा)', 170, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12.5)
    save('weaving_knitting', 660, 205, b6, defs6)


def build_icons() -> None:
    # 1. cotton_plant (कपास)
    save('cotton_plant', 120, 120,
         shadow() + '<path d="M60 106 V48 M60 80 L34 62 M60 70 L88 54" stroke="#2b8a3e" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="30" cy="60" rx="12" ry="7" transform="rotate(-25 30 60)" fill="#40c057" stroke="#1b4332" stroke-width="2"/>'
         '<ellipse cx="92" cy="54" rx="12" ry="7" transform="rotate(25 92 54)" fill="#40c057" stroke="#1b4332" stroke-width="2"/>'
         '<circle cx="52" cy="40" r="12" fill="#fff" stroke="#adb5bd" stroke-width="2"/>'
         '<circle cx="68" cy="40" r="12" fill="#fff" stroke="#adb5bd" stroke-width="2"/>'
         '<circle cx="60" cy="28" r="13" fill="#fff" stroke="#adb5bd" stroke-width="2"/>'
         '<path d="M44 48 l16 10 l16 -10" stroke="#5c3d1e" stroke-width="3.5" fill="none"/>')

    # 2. cotton_boll (रुई)
    save('cotton_boll', 120, 120,
         shadow() + '<path d="M26 74 Q36 52 54 58 Q66 36 84 52 Q98 62 88 82 Q60 94 26 74Z" fill="url(#ch3_ic_cot)" stroke="#94a3b8" stroke-width="2.5"/>'
         '<circle cx="48" cy="64" r="16" fill="#ffffff"/><circle cx="72" cy="66" r="15" fill="#ffffff"/>',
         rgrad('ch3_ic_cot', '#ffffff', '#e2e8f0'))

    # 3. jute_bundle (जुट)
    save('jute_bundle', 120, 120,
         shadow() + '<path d="M32 96 Q42 54 38 22 L82 22 Q78 54 88 96 Z" fill="url(#ch3_ic_jute)" stroke="#92400e" stroke-width="2.5"/>'
         '<rect x="34" y="54" width="52" height="10" rx="4" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
         '<path d="M48 24 v68 M60 24 v68 M72 24 v68" stroke="#b45309" stroke-width="1.8"/>',
         lgrad('ch3_ic_jute', '#fde68a', '#d97706'))

    # 4. patsan_stem (पटसन)
    save('patsan_stem', 120, 120,
         shadow() + '<line x1="46" y1="104" x2="46" y2="20" stroke="#40c057" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="64" y1="104" x2="64" y2="16" stroke="#2f9e44" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="80" y1="104" x2="80" y2="26" stroke="#51cf66" stroke-width="6" stroke-linecap="round"/>'
         '<ellipse cx="30" cy="48" rx="14" ry="6" transform="rotate(-30 30 48)" fill="#2b8a3e"/>'
         '<ellipse cx="94" cy="56" rx="14" ry="6" transform="rotate(30 94 56)" fill="#2b8a3e"/>')

    # 5. sheep (भेड़)
    save('sheep', 120, 120,
         shadow() + '<line x1="42" y1="80" x2="42" y2="106" stroke="#343a40" stroke-width="4.5" stroke-linecap="round"/>'
         '<line x1="78" y1="80" x2="78" y2="106" stroke="#343a40" stroke-width="4.5" stroke-linecap="round"/>'
         '<circle cx="44" cy="56" r="18" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
         '<circle cx="76" cy="56" r="18" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
         '<circle cx="60" cy="44" r="20" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
         '<circle cx="60" cy="70" r="20" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
         '<ellipse cx="60" cy="58" rx="17" ry="18" fill="#343a40"/>'
         '<ellipse cx="38" cy="52" rx="9" ry="5" transform="rotate(-25 38 52)" fill="#495057"/>'
         '<ellipse cx="82" cy="52" rx="9" ry="5" transform="rotate(25 82 52)" fill="#495057"/>'
         '<circle cx="53" cy="55" r="3" fill="#fff"/><circle cx="67" cy="55" r="3" fill="#fff"/>')

    # 6. goat (बकरी)
    save('goat', 120, 120,
         shadow() + '<path d="M44 30 Q36 14 28 16 M76 30 Q84 14 92 16" stroke="#8d6e36" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="30" cy="50" rx="13" ry="5" transform="rotate(-35 30 50)" fill="#d6c2a8" stroke="#6b5030" stroke-width="2"/>'
         '<ellipse cx="90" cy="50" rx="13" ry="5" transform="rotate(35 90 50)" fill="#d6c2a8" stroke="#6b5030" stroke-width="2"/>'
         '<path d="M38 42 Q60 24 82 42 L74 86 Q60 96 46 86 Z" fill="url(#ch3_ic_goat)" stroke="#6b5030" stroke-width="2.5"/>'
         '<path d="M56 88 L60 104 L64 88 Z" fill="#a88c68"/>'
         '<circle cx="49" cy="54" r="3.5" fill="#1b1b1b"/><circle cx="71" cy="54" r="3.5" fill="#1b1b1b"/>',
         lgrad('ch3_ic_goat', '#f5ebe0', '#d5bdaf'))

    # 7. yak (याक)
    save('yak', 120, 120,
         shadow() + '<path d="M38 36 Q16 26 20 12 M82 36 Q104 26 100 12" stroke="#dee2e6" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="60" cy="64" rx="34" ry="30" fill="url(#ch3_ic_yak)" stroke="#111827" stroke-width="2.5"/>'
         '<path d="M36 74 Q60 92 84 74 Q78 98 60 102 Q42 98 36 74Z" fill="#374151"/>'
         '<circle cx="48" cy="52" r="3.5" fill="#fff"/><circle cx="72" cy="52" r="3.5" fill="#fff"/>'
         '<circle cx="48" cy="52" r="1.8" fill="#000"/><circle cx="72" cy="52" r="1.8" fill="#000"/>'
         '<ellipse cx="60" cy="70" rx="14" ry="8" fill="#6b7280"/>',
         lgrad('ch3_ic_yak', '#4b5563', '#1f2937'))

    # 8. polyester (पुलिएस्टर)
    save('polyester', 120, 120,
         shadow() + '<rect x="34" y="26" width="52" height="68" rx="8" fill="url(#ch3_ic_poly)" stroke="#5f3dc4" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="26" rx="28" ry="7" fill="#d9a066" stroke="#78350f" stroke-width="2"/>'
         '<ellipse cx="60" cy="94" rx="28" ry="7" fill="#d9a066" stroke="#78350f" stroke-width="2"/>'
         '<path d="M36 48 H84 M36 62 H84 M36 76 H84" stroke="#e5dbff" stroke-width="2.5"/>',
         lgrad('ch3_ic_poly', '#b197fc', '#7048e8'))

    # 9. nylon (नायलॉन)
    save('nylon', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="34" fill="none" stroke="url(#ch3_ic_nyl)" stroke-width="14"/>'
         '<circle cx="60" cy="60" r="22" fill="none" stroke="#1864ab" stroke-width="2.5" stroke-dasharray="6 4"/>'
         '<path d="M84 72 Q102 86 98 102" stroke="#339af0" stroke-width="7" fill="none" stroke-linecap="round"/>',
         lgrad('ch3_ic_nyl', '#74c0fc', '#1971c2'))

    # 10. acrylic (एक्रिलिक)
    save('acrylic', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="33" fill="url(#ch3_ic_acr)" stroke="#a61e4d" stroke-width="2.5"/>'
         '<path d="M32 52 Q60 36 88 52 M30 66 Q60 82 90 66 M44 34 Q60 62 46 88" stroke="#ffdeeb" stroke-width="3" fill="none"/>'
         '<path d="M84 82 Q98 94 94 106" stroke="#d6336c" stroke-width="4" fill="none" stroke-linecap="round"/>',
         rgrad('ch3_ic_acr', '#ff8787', '#c92a2a'))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
