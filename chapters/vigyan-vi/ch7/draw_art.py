#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams for Vigyan VI Chapter 7 (पौधों को जानिए)."""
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
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".75">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330', stroke: str = '#1f7a3a', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def leaf_shape(x: float, y: float, ang: float, L: float, fill: str, vein: str = '#d8f3dc') -> str:
    W = L * 0.36
    veins = ''.join(
        f'<path d="M{L*f:.1f} 0 q{L*.1:.1f} {-W*.32:.1f} {L*.18:.1f} {-W*.56:.1f} '
        f'M{L*f:.1f} 0 q{L*.1:.1f} {W*.32:.1f} {L*.18:.1f} {W*.56:.1f}"/>'
        for f in (0.22, 0.44, 0.66)
    )
    return (
        f'<g transform="translate({x} {y}) rotate({ang})">'
        f'<path d="M0 0 C{L*.26:.1f} {-W*1.3:.1f} {L*.76:.1f} {-W:.1f} {L:.1f} 0 '
        f'C{L*.76:.1f} {W:.1f} {L*.26:.1f} {W*1.3:.1f} 0 0Z" fill="{fill}" stroke="#1b4332" stroke-width="1.4"/>'
        f'<g stroke="{vein}" stroke-width="1.2" fill="none"><path d="M0 0 H{L*.9:.1f}"/>{veins}</g></g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('ch7_hero_sky', '#d8f3dc', '#95d5b2')
        + lgrad('ch7_hero_soil', '#8d5b32', '#5c3a1e')
        + lgrad('ch7_hero_trunk', '#8d5524', '#5c3310')
        + rgrad('ch7_hero_canopy', '#52b788', '#1b4332')
    )
    b = '<rect width="720" height="230" fill="url(#ch7_hero_sky)"/>'
    # Sun + rays
    b += '<circle cx="676" cy="48" r="22" fill="#ffd43b" stroke="#f59f00" stroke-width="2"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += f'<line x1="{676+math.cos(a)*27:.0f}" y1="{48+math.sin(a)*27:.0f}" x2="{676+math.cos(a)*35:.0f}" y2="{48+math.sin(a)*35:.0f}" stroke="#fcc419" stroke-width="2.6" stroke-linecap="round"/>'
    # Rolling hills + rich soil band
    b += '<path d="M0 154 Q180 120 380 150 T720 138 V192 H0Z" fill="#74c69d"/>'
    b += '<rect x="0" y="182" width="720" height="48" fill="url(#ch7_hero_soil)"/>'
    b += '<path d="M0 182 H720" stroke="#4a2c11" stroke-width="3"/>'

    # 1. Herb (शाक) on left with roots underground
    b += '<path d="M90 182 v-42 M90 162 l-14 -12 M90 152 l15 -10" stroke="#40c057" stroke-width="4" fill="none" stroke-linecap="round"/>'
    b += leaf_shape(90, 162, -145, 28, '#51cf66') + leaf_shape(90, 152, -35, 28, '#51cf66') + leaf_shape(90, 140, -90, 26, '#69db7c')
    b += '<circle cx="90" cy="116" r="6" fill="#ff8787" stroke="#c92a2a" stroke-width="1.5"/>'
    for dx in (-12, -4, 4, 12):
        b += f'<path d="M90 184 Q{90+dx} 200 {90+dx*1.4:.0f} 218" stroke="#e9c46a" stroke-width="2" fill="none"/>'

    # 2. Shrub (झाड़ी) branching from base
    for ang, ln in ((-125, 58), (-100, 68), (-75, 68), (-50, 56)):
        x2 = 215 + math.cos(math.radians(ang)) * ln
        y2 = 182 + math.sin(math.radians(ang)) * ln
        b += f'<path d="M215 182 Q{(215+x2)/2:.1f} {y2+14:.1f} {x2:.1f} {y2:.1f}" stroke="#7f4f24" stroke-width="3.5" fill="none"/>'
        b += f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="18" fill="#2d6a4f" opacity="0.9"/>'
    b += '<circle cx="202" cy="135" r="20" fill="#40916c"/><circle cx="228" cy="136" r="20" fill="#52b788"/>'
    b += '<circle cx="215" cy="120" r="22" fill="#2d6a4f"/>'

    # 3. Tree (वृक्ष) center
    b += '<path d="M356 182 L362 98 L384 98 L390 182Z" fill="url(#ch7_hero_trunk)" stroke="#3e2209" stroke-width="2"/>'
    b += '<path d="M373 108 L345 86 M373 105 L402 84" stroke="#6f4219" stroke-width="5" stroke-linecap="round"/>'
    for cx, cy, r in ((342, 82, 34), (404, 82, 34), (373, 56, 40), (324, 96, 24), (420, 96, 24)):
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ch7_hero_canopy)"/>'
    # Taproot underground
    b += '<path d="M373 182 v38" stroke="#e9c46a" stroke-width="5" stroke-linecap="round"/>'
    b += '<path d="M373 196 l-18 14 M373 204 l18 14" stroke="#e9c46a" stroke-width="2.5" stroke-linecap="round"/>'

    # 4. Creeper (लता) & Climber (आरोही) right
    b += '<path d="M470 180 Q505 170 545 180 T600 176" stroke="#2b8a3e" stroke-width="4" fill="none"/>'
    b += '<circle cx="535" cy="172" r="14" fill="#f59f00" stroke="#b45309" stroke-width="2"/>'
    b += leaf_shape(492, 176, -120, 26, '#51cf66') + leaf_shape(570, 178, -60, 26, '#40c057')
    # Trellis + Climber
    b += '<path d="M640 182 v-95 M670 182 v-95 M634 148 h42 M634 114 h42" stroke="#9c6644" stroke-width="3.5" stroke-linecap="round"/>'
    b += '<path d="M640 182 C628 160 682 148 642 124 C625 108 676 96 655 78" stroke="#2f9e44" stroke-width="4" fill="none"/>'
    b += leaf_shape(636, 154, -145, 24, '#69db7c') + leaf_shape(666, 128, -25, 24, '#51cf66') + leaf_shape(648, 92, -135, 24, '#40c057')

    # Top badges
    badges = [
        (82, 30, 'शाक व झाड़ी', 118, '#1f7a3a', '#ebfbee'),
        (220, 30, 'वृक्ष व लता', 118, '#b85c00', '#fff4e6'),
        (390, 30, 'पत्ती व शिरा-विन्यास', 184, '#1558b0', '#eef5ff'),
        (560, 30, 'रन्ध्र व जड़ें', 124, '#6b3fa0', '#f6f0ff'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += f'<rect x="{bx-bw/2:.1f}" y="{by-15}" width="{bw:.1f}" height="30" rx="15" fill="{bg}" stroke="{st}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="{by+5}" font-size="13" font-weight="700" fill="{st}" text-anchor="middle">{lbl}</text>'
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. plant_types.svg: शाक vs झाड़ी vs वृक्ष
    defs1 = (
        lgrad('ch7_pt_bg', '#f4fce3', '#e6fcf5')
        + lgrad('ch7_pt_soil', '#9c6644', '#6f4522')
        + lgrad('ch7_pt_trunk', '#8d5524', '#5c3310')
        + rgrad('ch7_pt_leaf', '#51cf66', '#2b8a3e')
    )
    b1 = '<rect x="6" y="6" width="668" height="238" rx="14" fill="url(#ch7_pt_bg)" stroke="#b2f2bb" stroke-width="2"/>'
    b1 += '<rect x="16" y="178" width="648" height="32" rx="8" fill="url(#ch7_pt_soil)"/>'
    # Dividers
    b1 += '<line x1="215" y1="22" x2="215" y2="174" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'
    b1 += '<line x1="445" y1="22" x2="445" y2="174" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'

    # Panel 1: शाक
    b1 += '<path d="M110 178 C108 145 112 120 110 92" stroke="#40c057" stroke-width="5" fill="none" stroke-linecap="round"/>'
    b1 += leaf_shape(110, 150, -145, 42, '#69db7c') + leaf_shape(110, 134, -35, 42, '#51cf66')
    b1 += leaf_shape(110, 114, -135, 34, '#69db7c') + '<circle cx="110" cy="86" r="10" fill="#ffd43b" stroke="#e67700" stroke-width="2"/>'
    b1 += pill(110, 40, 'शाक (Herb)', 140, '#1f7a3a', '#1f7a3a', 14)
    b1 += pill(110, 224, 'हरा व कोमल तना', 165, '#1f7a3a', '#40c057', 12)

    # Panel 2: झाड़ी
    for ang, ln in ((-130, 68), (-105, 84), (-75, 84), (-50, 68)):
        x2 = 330 + math.cos(math.radians(ang)) * ln
        y2 = 178 + math.sin(math.radians(ang)) * ln
        b1 += f'<path d="M330 178 Q{(330+x2)/2:.1f} {y2+18:.1f} {x2:.1f} {y2:.1f}" stroke="#7f4f24" stroke-width="4" fill="none"/>'
        b1 += f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="22" fill="url(#ch7_pt_leaf)"/>'
    b1 += '<circle cx="330" cy="108" r="24" fill="#2b8a3e"/><circle cx="305" cy="126" r="18" fill="#40c057"/><circle cx="355" cy="126" r="18" fill="#40c057"/>'
    b1 += leader(330, 168, 396, 152, '#b85c00')
    b1 += pill(330, 40, 'झाड़ी (Shrub)', 146, '#b85c00', '#b85c00', 14)
    b1 += pill(330, 224, 'आधार के समीप शाखाएँ', 188, '#b85c00', '#f59f00', 12)

    # Panel 3: वृक्ष
    b1 += '<path d="M542 178 L548 106 L568 106 L574 178Z" fill="url(#ch7_pt_trunk)" stroke="#3e2209" stroke-width="2"/>'
    b1 += '<path d="M558 112 L530 92 M558 108 L588 90" stroke="#6f4219" stroke-width="5" stroke-linecap="round"/>'
    for cx, cy, r in ((525, 88, 32), (590, 88, 32), (558, 66, 36), (558, 92, 30)):
        b1 += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ch7_pt_leaf)"/>'
    b1 += pill(558, 28, 'वृक्ष (Tree)', 140, '#b4232c', '#b4232c', 14)
    b1 += pill(558, 224, 'सुदृढ़ भूरा तना · ऊँचा', 184, '#b4232c', '#e03131', 12)
    save('plant_types', 680, 250, b1, defs1)

    # 2. creeper.svg (लता card)
    defs2 = lgrad('ch7_cr_bg', '#ebfbee', '#d3f9d8') + lgrad('ch7_cr_soil', '#a47148', '#6f4522')
    b2 = '<rect width="320" height="200" rx="12" fill="url(#ch7_cr_bg)"/>'
    b2 += '<rect x="0" y="138" width="320" height="62" fill="url(#ch7_cr_soil)"/>'
    b2 += '<path d="M26 138 Q86 116 146 136 T288 130" stroke="#2f9e44" stroke-width="5" fill="none" stroke-linecap="round"/>'
    b2 += leaf_shape(68, 128, -110, 38, '#51cf66') + leaf_shape(156, 134, -70, 38, '#40c057') + leaf_shape(244, 130, -100, 34, '#51cf66')
    # Pumpkin/watermelon on ground
    b2 += '<ellipse cx="198" cy="134" rx="28" ry="20" fill="#f59f00" stroke="#b45309" stroke-width="2.5"/>'
    b2 += '<ellipse cx="198" cy="134" rx="12" ry="20" fill="none" stroke="#d97706" stroke-width="1.8"/>'
    b2 += pill(160, 34, 'लता : भूमि पर फैली हुई', 210, '#1f7a3a', '#1f7a3a', 13)
    save('creeper', 320, 200, b2, defs2)

    # 3. climber.svg (आरोही card)
    defs3 = lgrad('ch7_cl_bg', '#e7f5ff', '#d0ebff') + lgrad('ch7_cl_soil', '#a47148', '#6f4522')
    b3 = '<rect width="320" height="200" rx="12" fill="url(#ch7_cl_bg)"/>'
    b3 += '<rect x="0" y="160" width="320" height="40" fill="url(#ch7_cl_soil)"/>'
    # Bamboo/wooden support frame
    b3 += '<path d="M128 160 V48 M192 160 V48 M116 124 H204 M116 86 H204" stroke="#8d5524" stroke-width="5" stroke-linecap="round"/>'
    # Climbing stem + tendrils + money plant heart leaves
    b3 += '<path d="M132 160 C112 140 202 126 132 104 C112 88 202 74 162 50" stroke="#2f9e44" stroke-width="4.5" fill="none"/>'
    for lx, ly, ang in ((118, 136, -155), (194, 120, -20), (124, 96, -155), (188, 72, -25), (156, 54, -95)):
        b3 += leaf_shape(lx, ly, ang, 34, '#51cf66')
    b3 += pill(160, 26, 'आरोही : ढाँचे के सहारे ऊपर', 228, '#1558b0', '#1558b0', 13)
    save('climber', 320, 200, b3, defs3)

    # 4. leaf_anatomy.svg (फलक, शिरा, पर्णवृन्त + समांतर शिरा-विन्यास)
    defs4 = lgrad('ch7_la_bg', '#f8fafc', '#ebfbee') + lgrad('ch7_la_leaf', '#69db7c', '#2f9e44', 1, 1)
    b4 = '<rect x="6" y="6" width="648" height="228" rx="14" fill="url(#ch7_la_bg)" stroke="#b2f2bb" stroke-width="2"/>'
    # Stem on left + petiole + large dicot leaf
    b4 += '<path d="M62 210 C58 145 64 90 62 34" stroke="#5c940d" stroke-width="11" fill="none" stroke-linecap="round"/>'
    b4 += '<path d="M64 134 Q108 134 138 124" stroke="#37b24d" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b4 += '<path d="M136 124 C174 52 296 42 356 124 C296 206 174 196 136 124Z" fill="url(#ch7_la_leaf)" stroke="#1b4332" stroke-width="2.5"/>'
    # Midrib + side veins
    b4 += '<path d="M136 124 Q245 122 350 124" stroke="#d8f3dc" stroke-width="3" fill="none"/>'
    for vx, vy1, vy2 in ((176, 90, 158), (218, 76, 172), (262, 78, 170), (304, 92, 156)):
        b4 += f'<path d="M{vx-18} 124 Q{vx} {(124+vy1)/2:.0f} {vx+16} {vy1} M{vx-18} 124 Q{vx} {(124+vy2)/2:.0f} {vx+16} {vy2}" stroke="#d8f3dc" stroke-width="1.8" fill="none"/>'

    # Labels on left leaf
    b4 += leader(102, 134, 128, 198, '#1f7a3a') + pill(128, 206, 'पर्णवृन्त', 106, '#1f7a3a', '#1f7a3a', 13)
    b4 += leader(238, 92, 232, 34, '#1558b0') + pill(232, 34, 'फलक (चपटा हरा भाग)', 190, '#1558b0', '#1558b0', 13)
    b4 += leader(278, 156, 316, 204, '#1558b0') + pill(316, 206, 'शिरा (रेखित संरचना)', 186, '#1558b0', '#1558b0', 13)

    # Divider + Grass parallel venation on right
    b4 += '<line x1="422" y1="24" x2="422" y2="214" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'
    b4 += '<path d="M510 202 C482 130 500 72 544 42 C552 94 552 146 534 202Z" fill="#51cf66" stroke="#1b4332" stroke-width="2.2"/>'
    for off in (-10, -3, 4, 11):
        b4 += f'<path d="M{522+off} 198 C{500+off} 135 {512+off} 85 {540+off*0.2:.1f} 52" stroke="#d8f3dc" stroke-width="1.4" fill="none"/>'
    b4 += pill(540, 204, 'समांतर शिरा-विन्यास (घास)', 212, '#6b3fa0', '#6b3fa0', 12)
    save('leaf_anatomy', 660, 240, b4, defs4)

    # 5. stomata.svg (रन्ध्र + वाष्पोत्सर्जन व गैसों का आदान-प्रदान)
    defs5 = lgrad('ch7_st_bg', '#f8f0fc', '#f3f0ff') + rgrad('ch7_st_cell', '#8ce99a', '#2b8a3e')
    b5 = '<rect x="6" y="6" width="628" height="198" rx="14" fill="url(#ch7_st_bg)" stroke="#d0bfff" stroke-width="2"/>'
    # Leaf thumbnail on left -> zoom lines -> magnified stoma
    b5 += leaf_shape(42, 118, -32, 108, '#40c057')
    b5 += '<circle cx="88" cy="96" r="14" fill="none" stroke="#6b3fa0" stroke-width="2.2"/>'
    b5 += '<line x1="98" y1="86" x2="215" y2="42" stroke="#6b3fa0" stroke-width="1.8" stroke-dasharray="4 3"/>'
    b5 += '<line x1="98" y1="106" x2="215" y2="168" stroke="#6b3fa0" stroke-width="1.8" stroke-dasharray="4 3"/>'
    # Magnified circular viewport
    b5 += '<circle cx="280" cy="105" r="76" fill="#d8f3dc" stroke="#6b3fa0" stroke-width="3.5"/>'
    # Two kidney-shaped guard cells framing pore
    b5 += '<path d="M278 52 C240 54 234 156 278 158 C264 134 264 76 278 52Z" fill="url(#ch7_st_cell)" stroke="#1b4332" stroke-width="2.5"/>'
    b5 += '<path d="M282 52 C320 54 326 156 282 158 C296 134 296 76 282 52Z" fill="url(#ch7_st_cell)" stroke="#1b4332" stroke-width="2.5"/>'
    b5 += '<ellipse cx="280" cy="105" rx="10" ry="36" fill="#1e293b"/>'
    # Water vapor droplets + gas exchange arrows
    for dx, dy in ((270, 88), (290, 96), (275, 118)):
        b5 += f'<path d="M{dx} {dy-8} q-5 7 0 11 q5 -4 0 -11Z" fill="#74c0fc"/>'
    b5 += leader(280, 105, 448, 52, '#6b3fa0') + pill(490, 52, 'रन्ध्र (छोटा छिद्र)', 185, '#6b3fa0', '#6b3fa0', 13)
    b5 += leader(290, 96, 448, 105, '#1558b0') + pill(490, 105, 'गैसों का आदान-प्रदान', 200, '#1558b0', '#1558b0', 13)
    b5 += leader(275, 122, 448, 158, '#1f7a3a') + pill(490, 158, 'वाष्पोत्सर्जन की क्रिया', 200, '#1f7a3a', '#1f7a3a', 13)
    save('stomata', 640, 210, b5, defs5)

    # 6. fibrous_root.svg (रेशेदार जड़ card)
    defs6 = lgrad('ch7_fr_bg', '#fff9db', '#fff4e6') + lgrad('ch7_fr_soil', '#a47148', '#5c3a1e')
    b6 = '<rect width="320" height="200" rx="12" fill="url(#ch7_fr_bg)"/>'
    b6 += '<rect x="0" y="96" width="320" height="104" fill="url(#ch7_fr_soil)"/>'
    b6 += '<path d="M0 96 H320" stroke="#4a2c11" stroke-width="3"/>'
    # Grass blades above
    for ang, ln in ((-115, 70), (-98, 78), (-82, 78), (-65, 68)):
        x2 = 160 + math.cos(math.radians(ang)) * ln
        y2 = 96 + math.sin(math.radians(ang)) * ln
        b6 += f'<path d="M160 96 Q{(160+x2)/2-6:.1f} {(96+y2)/2:.1f} {x2:.1f} {y2:.1f}" stroke="#37b24d" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # Dense equal fibrous roots
    for ang in range(32, 150, 11):
        rad = math.radians(ang)
        x2 = 160 + math.cos(rad) * 76
        y2 = 96 + math.sin(rad) * 72
        b6 += f'<path d="M160 96 Q{160+math.cos(rad)*36:.1f} {96+math.sin(rad)*42:.1f} {x2:.1f} {y2:.1f}" stroke="#f3d9a4" stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    b6 += pill(160, 178, 'एकसमान दिखाई देने वाली जड़ें', 230, '#b85c00', '#b85c00', 12)
    save('fibrous_root', 320, 200, b6, defs6)

    # 7. tap_root.svg (मूसला जड़ card)
    defs7 = lgrad('ch7_tr_bg', '#fff5f5', '#ffe3e3') + lgrad('ch7_tr_soil', '#a47148', '#5c3a1e')
    b7 = '<rect width="320" height="200" rx="12" fill="url(#ch7_tr_bg)"/>'
    b7 += '<rect x="0" y="96" width="320" height="104" fill="url(#ch7_tr_soil)"/>'
    b7 += '<path d="M0 96 H320" stroke="#4a2c11" stroke-width="3"/>'
    # Stem + leaves above
    b7 += '<path d="M160 96 V42" stroke="#2f9e44" stroke-width="6" stroke-linecap="round"/>'
    b7 += leaf_shape(160, 74, -145, 42, '#51cf66') + leaf_shape(160, 66, -35, 42, '#40c057') + leaf_shape(160, 48, -90, 32, '#69db7c')
    # Thick main taproot going straight down + thin side rootlets
    b7 += '<path d="M152 96 Q158 145 160 188 Q162 145 168 96 Z" fill="#f3d9a4" stroke="#c98a4b" stroke-width="1.8"/>'
    for yy, side, ln in ((114, -1, 48), (122, 1, 52), (138, -1, 42), (146, 1, 44), (162, -1, 28), (168, 1, 26)):
        b7 += f'<path d="M160 {yy} Q{160+side*ln*.5:.1f} {yy+6} {160+side*ln:.1f} {yy+16}" stroke="#f3d9a4" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    b7 += pill(234, 178, 'मुख्य जड़ सीधे नीचे', 162, '#b4232c', '#b4232c', 12)
    save('tap_root', 320, 200, b7, defs7)


def main() -> None:
    build_hero()
    build_diagrams()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
