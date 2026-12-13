#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 12."""
from pathlib import Path
import math
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'ch12_'


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    ET.fromstring(svg)
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{PREFIX}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{PREFIX}{gid}" cx=".4" cy=".35" r=".7">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330', stroke: str = '#1558b0', size: int = 13, bg: str = '#ffffff') -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#334155') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.6" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 106, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#0000001a"/>'


def draw_bulb(cx: float, cy: float, scale: float = 1.0, lit: bool = True) -> str:
    glow = ''
    if lit:
        glow += f'<circle cx="{cx}" cy="{cy - 18*scale}" r="{42*scale:.1f}" fill="#fde047" opacity="0.35"/>'
        glow += f'<circle cx="{cx}" cy="{cy - 18*scale}" r="{28*scale:.1f}" fill="#fef08a" opacity="0.55"/>'
        for a in range(-150, -20, 26):
            rad = math.radians(a)
            x1 = cx + math.cos(rad) * 30 * scale
            y1 = (cy - 18 * scale) + math.sin(rad) * 30 * scale
            x2 = cx + math.cos(rad) * 42 * scale
            y2 = (cy - 18 * scale) + math.sin(rad) * 42 * scale
            glow += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#facc15" stroke-width="{2.6*scale:.1f}" stroke-linecap="round"/>'
    glass_fill = '#fef9c3' if lit else '#e2e8f0'
    glass_stroke = '#ca8a04' if lit else '#64748b'
    fil_col = '#ea580c' if lit else '#475569'
    s = glow
    s += f'<g transform="translate({cx} {cy}) scale({scale})">'
    # glass globe
    s += f'<path d="M-22 -12 C-24 -40 24 -40 22 -12 C21 0 13 6 12 16 H-12 C-13 6 -21 0 -22 -12Z" fill="{glass_fill}" stroke="{glass_stroke}" stroke-width="2.5"/>'
    # support rods + tungsten filament
    s += '<path d="M-6 16 L-8 -10 M6 16 L8 -10" stroke="#475569" stroke-width="2" fill="none"/>'
    s += f'<path d="M-8 -10 l3 -6 l3 6 l3 -6 l3 6 l2 -6" stroke="{fil_col}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # metal base & bottom tip
    s += '<rect x="-12" y="16" width="24" height="14" rx="3" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
    s += '<line x1="-11" y1="21" x2="11" y2="21" stroke="#475569" stroke-width="1.5"/>'
    s += '<line x1="-11" y1="26" x2="11" y2="26" stroke="#475569" stroke-width="1.5"/>'
    s += '<path d="M-7 30 L7 30 L4 36 H-4 Z" fill="#334155"/>'
    s += '</g>'
    return s


def draw_cell(cx: float, cy: float, scale: float = 1.0, horiz: bool = False) -> str:
    rot = ' rotate(90)' if horiz else ''
    s = f'<g transform="translate({cx} {cy}) scale({scale}){rot}">'
    # cap (+)
    s += '<rect x="-9" y="-44" width="18" height="9" rx="2" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    # top band (red +)
    s += '<rect x="-20" y="-35" width="40" height="22" rx="4" fill="#dc2626" stroke="#1e293b" stroke-width="2.2"/>'
    # body (navy/gold)
    s += '<rect x="-20" y="-15" width="40" height="48" fill="#1e3a8a" stroke="#1e293b" stroke-width="2.2"/>'
    s += '<rect x="-20" y="31" width="40" height="7" rx="2" fill="#94a3b8" stroke="#1e293b" stroke-width="2"/>'
    # + and - marks
    s += '<text x="0" y="-19" font-size="16" font-weight="700" fill="#ffffff" text-anchor="middle">+</text>'
    s += '<text x="0" y="20" font-size="18" font-weight="700" fill="#fbbf24" text-anchor="middle">-</text>'
    s += '</g>'
    return s


def build_hero() -> None:
    defs = (
        lgrad('hero_bg', '#0f172a', '#1e3a8a', 1, 1)
        + rgrad('hero_glow', '#fef08a', '#facc1500')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_bg)"/>'
    # subtle grid lines
    for x in range(40, 720, 60):
        b += f'<line x1="{x}" y1="0" x2="{x}" y2="230" stroke="#ffffff10" stroke-width="1"/>'
    for y in range(40, 230, 50):
        b += f'<line x1="0" y1="{y}" x2="720" y2="{y}" stroke="#ffffff10" stroke-width="1"/>'
    # glow behind bulb
    b += f'<circle cx="360" cy="108" r="88" fill="url(#{PREFIX}hero_glow)"/>'
    # circuit wires
    b += '<path d="M160 112 V72 H348 M160 190 V204 H560 V145 H485 M430 145 H372 V144" fill="none" stroke="#ef4444" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b += '<path d="M160 185 V204 H560 V145" fill="none" stroke="#38bdf8" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b += '<path d="M160 112 V72 H348 V140" fill="none" stroke="#f87171" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    # cell on left, bulb center, switch on right
    b += draw_cell(160, 148, 0.95)
    b += draw_bulb(360, 114, 1.35, lit=True)
    # closed knife switch on right
    b += '<rect x="422" y="138" width="70" height="14" rx="5" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
    b += '<circle cx="434" cy="145" r="5" fill="#f59e0b" stroke="#78350f" stroke-width="1.5"/>'
    b += '<circle cx="480" cy="145" r="5" fill="#f59e0b" stroke="#78350f" stroke-width="1.5"/>'
    b += '<line x1="434" y1="145" x2="480" y2="145" stroke="#16a34a" stroke-width="4.5" stroke-linecap="round"/>'
    # Top badges
    b += pill(150, 32, 'विद्युत सेल', 135, '#991b1b', '#ef4444', 13, '#fff1f2')
    b += pill(360, 26, 'तंतु व बल्ब', 140, '#854d0e', '#facc15', 13, '#fefce8')
    b += pill(555, 32, 'विद्युत् परिपथ व स्विच', 175, '#1e40af', '#60a5fa', 13, '#eff6ff')
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Static vs Current Electricity
    defs1 = lgrad('et_l', '#fff1f2', '#ffe4e6') + lgrad('et_r', '#eff6ff', '#dbeafe')
    b1 = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # Left panel: Static
    b1 += f'<rect x="24" y="22" width="286" height="166" rx="12" fill="url(#{PREFIX}et_l)" stroke="#e11d48" stroke-width="2.2"/>'
    b1 += pill(167, 44, 'स्थिर विद्युत', 140, '#9f1239', '#e11d48', 14)
    # Comb attracting paper bits
    b1 += '<rect x="78" y="82" width="160" height="16" rx="6" fill="#f97316" stroke="#7c2d12" stroke-width="2"/>'
    for tx in range(88, 232, 12):
        b1 += f'<line x1="{tx}" y1="98" x2="{tx}" y2="112" stroke="#7c2d12" stroke-width="2.5"/>'
    for px, py, rot in ((105, 146, 12), (140, 134, -18), (175, 144, 24), (205, 136, -10)):
        b1 += f'<rect x="{px}" y="{py}" width="14" height="10" rx="2" fill="#ffffff" stroke="#64748b" stroke-width="1.5" transform="rotate({rot} {px} {py})"/>'
        b1 += f'<line x1="{px+6}" y1="{py-2}" x2="{px+6}" y2="115" stroke="#e11d48" stroke-width="1.6" stroke-dasharray="3 2"/>'
    b1 += '<text x="167" y="176" font-size="12.5" font-weight="700" fill="#881337" text-anchor="middle">आवेश के रूप में (कम मात्रा)</text>'
    # Right panel: Dynamic
    b1 += f'<rect x="330" y="22" width="286" height="166" rx="12" fill="url(#{PREFIX}et_r)" stroke="#1d4ed8" stroke-width="2.2"/>'
    b1 += pill(473, 44, 'गतिशील विद्युत', 155, '#1e3a8a', '#1d4ed8', 14)
    b1 += '<path d="M362 115 H584" stroke="#2563eb" stroke-width="10" stroke-linecap="round"/>'
    b1 += '<path d="M362 115 H584" stroke="#93c5fd" stroke-width="4" stroke-dasharray="10 8" stroke-linecap="round"/>'
    for ex in (395, 445, 495, 545):
        b1 += f'<circle cx="{ex}" cy="115" r="8" fill="#facc15" stroke="#854d0e" stroke-width="1.8"/>'
        b1 += f'<text x="{ex}" y="119" font-size="11" font-weight="700" fill="#1e293b" text-anchor="middle">-</text>'
    b1 += '<path d="M565 100 L588 115 L565 130" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    b1 += '<text x="473" y="176" font-size="12.5" font-weight="700" fill="#1e3a8a" text-anchor="middle">लगातार प्रवाह (अधिक उत्पादन)</text>'
    save('electric_types', 640, 210, b1, defs1)

    # 2. Electric Cell Cutaway & Terminals
    defs2 = lgrad('cell_bg', '#fff7ed', '#ffedd5') + lgrad('cell_chem', '#94a3b8', '#475569')
    b2 = f'<rect x="8" y="8" width="624" height="214" rx="14" fill="url(#{PREFIX}cell_bg)" stroke="#ea580c" stroke-width="2"/>'
    # Large detailed cutaway cell on left-center
    b2 += '<rect x="172" y="34" width="32" height="16" rx="4" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
    b2 += '<rect x="148" y="50" width="80" height="136" rx="10" fill="#1e3a8a" stroke="#0f172a" stroke-width="3"/>'
    # Cutaway chemical chamber
    b2 += f'<rect x="158" y="66" width="60" height="106" rx="6" fill="url(#{PREFIX}cell_chem)" stroke="#cbd5e1" stroke-width="1.8"/>'
    b2 += '<rect x="182" y="50" width="12" height="114" rx="3" fill="#1e293b"/>'
    # bottom zinc disc
    b2 += '<rect x="148" y="182" width="80" height="12" rx="4" fill="#e2e8f0" stroke="#334155" stroke-width="2.5"/>'
    b2 += '<text x="168" y="110" font-size="15" font-weight="700" fill="#ffffff">+</text>'
    b2 += '<text x="206" y="175" font-size="18" font-weight="700" fill="#fde047">-</text>'
    # Leaders + Pills
    b2 += leader(206, 42, 390, 46, '#dc2626')
    b2 += pill(455, 46, 'धातु की टॉपी : धनात्मक (+)', 240, '#991b1b', '#dc2626', 13)
    b2 += leader(214, 118, 390, 115, '#6b3fa0')
    b2 += pill(455, 115, 'रासायनिक पदार्थ (विद्युत स्रोत)', 240, '#5b21b6', '#7c3aed', 13)
    b2 += leader(226, 188, 390, 184, '#1558b0')
    b2 += pill(455, 184, 'धातु की डिस्क : ऋणात्मक (-)', 240, '#1e40af', '#1558b0', 13)
    save('electric_cell', 640, 230, b2, defs2)

    # 3. Bulb Filament Labelled
    defs3 = rgrad('bf_glow', '#fef08a', '#fef9c300')
    b3 = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#fefce8" stroke="#eab308" stroke-width="2"/>'
    b3 += f'<circle cx="190" cy="92" r="70" fill="url(#{PREFIX}bf_glow)"/>'
    b3 += draw_bulb(190, 112, 1.55, lit=True)
    b3 += leader(205, 92, 395, 56, '#b85c00')
    b3 += pill(460, 56, 'तंतु (प्रकाश उत्सर्जित पतला तार)', 255, '#9a3412', '#ea580c', 13)
    b3 += leader(222, 74, 395, 108, '#ca8a04')
    b3 += pill(460, 108, 'काँच का आवरण', 195, '#854d0e', '#ca8a04', 13)
    b3 += leader(208, 160, 395, 160, '#1558b0')
    b3 += pill(460, 160, 'बल्ब के दो टर्मिनल', 210, '#1e40af', '#1558b0', 13)
    save('bulb_filament', 640, 210, b3, defs3)

    # 4. Four Circuit Cards (300 x 185 each)
    # 4a Open Circuit
    c1 = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>'
    c1 += '<path d="M72 56 V36 H228 V86 M72 132 V154 H130 M184 154 H228 V130" fill="none" stroke="#475569" stroke-width="3.5" stroke-linecap="round"/>'
    c1 += draw_cell(72, 94, 0.72)
    c1 += draw_bulb(228, 92, 0.78, lit=False)
    # Open switch gap
    c1 += '<circle cx="130" cy="154" r="4" fill="#dc2626"/><circle cx="184" cy="154" r="4" fill="#dc2626"/>'
    c1 += '<line x1="130" y1="154" x2="174" y2="128" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/>'
    c1 += pill(150, 24, 'स्विच खुला · बल्ब बंद', 175, '#475569', '#64748b', 12)
    save('circuit_open', 300, 185, c1)

    # 4b Closed Circuit
    c2 = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#f0fdf4" stroke="#4ade80" stroke-width="2"/>'
    c2 += '<path d="M72 56 V36 H228 V86 M72 132 V154 H228 V130" fill="none" stroke="#16a34a" stroke-width="3.5" stroke-linecap="round"/>'
    c2 += draw_cell(72, 94, 0.72)
    c2 += draw_bulb(228, 92, 0.78, lit=True)
    c2 += '<circle cx="130" cy="154" r="4" fill="#15803d"/><circle cx="184" cy="154" r="4" fill="#15803d"/>'
    c2 += '<line x1="130" y1="154" x2="184" y2="154" stroke="#15803d" stroke-width="4.5" stroke-linecap="round"/>'
    c2 += '<path d="M142 30 l14 6 l-14 6" fill="none" stroke="#dc2626" stroke-width="3" stroke-linecap="round"/>'
    c2 += pill(150, 24, 'स्विच बंद · बल्ब दीप्तिमान', 190, '#166534', '#16a34a', 12)
    save('circuit_closed', 300, 185, c2)

    # 4c Short Circuit
    c3 = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#fef2f2" stroke="#f87171" stroke-width="2"/>'
    c3 += '<path d="M72 56 V36 H228 V86 M72 132 V154 H228 V130" fill="none" stroke="#64748b" stroke-width="3" stroke-linecap="round"/>'
    c3 += '<line x1="145" y1="36" x2="145" y2="154" stroke="#dc2626" stroke-width="4.5"/>'
    c3 += draw_cell(72, 94, 0.72)
    c3 += draw_bulb(228, 92, 0.78, lit=False)
    # Spark burst at short
    c3 += '<polygon points="145,76 153,88 166,85 156,96 164,108 150,104 142,116 138,103 125,105 135,94 128,82 140,87" fill="#facc15" stroke="#dc2626" stroke-width="1.8"/>'
    c3 += pill(150, 24, 'सीधा छोटा पथ · शॉर्ट सर्किट', 200, '#991b1b', '#dc2626', 12)
    save('circuit_short', 300, 185, c3)

    # 4d Leakage Circuit
    c4 = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#fffbeb" stroke="#fbbf24" stroke-width="2"/>'
    c4 += '<path d="M72 56 V36 H228 V86 M72 132 V154 H228 V130" fill="none" stroke="#0284c7" stroke-width="3.5" stroke-linecap="round"/>'
    c4 += draw_cell(72, 94, 0.72)
    c4 += draw_bulb(228, 92, 0.78, lit=True)
    # Leakage path down into earth
    c4 += '<path d="M148 154 L148 166 M136 166 H160 M140 171 H156 M145 176 H151" stroke="#dc2626" stroke-width="2.4" stroke-linecap="round"/>'
    c4 += '<path d="M148 142 q-8 8 0 12" stroke="#f97316" stroke-width="2.5" fill="none"/>'
    c4 += pill(150, 24, 'बाहरी रिसाव · धारा लीकेज', 190, '#9a3412', '#d97706', 12)
    save('circuit_leakage', 300, 185, c4)

    # 5. Current Direction (+) to (-) + Bulb Lighting
    b5 = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    b5 += '<path d="M150 64 V40 H470 V84" fill="none" stroke="#dc2626" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b5 += '<path d="M150 156 V174 H470 V142" fill="none" stroke="#1d4ed8" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>'
    b5 += draw_cell(150, 108, 1.0)
    b5 += draw_bulb(470, 100, 1.25, lit=True)
    # Direction arrows
    for ax in (250, 340):
        b5 += f'<polygon points="{ax},32 {ax+16},40 {ax},48" fill="#dc2626"/>'
        b5 += f'<polygon points="{ax+16},166 {ax},174 {ax+16},182" fill="#1d4ed8"/>'
    b5 += pill(310, 82, 'धारा की दिशा : (+) से (-)', 220, '#991b1b', '#dc2626', 13)
    b5 += pill(310, 134, 'तंतु से धारा -> बल्ब दीप्तिमान', 225, '#1e40af', '#1d4ed8', 13)
    save('current_flow_bulb', 640, 210, b5)

    # 6. Switch ON / OFF Diagram
    b6 = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # OFF panel
    b6 += '<rect x="24" y="22" width="286" height="156" rx="12" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>'
    b6 += pill(167, 44, 'स्विच ऑफ (OFF)', 155, '#991b1b', '#dc2626', 13)
    b6 += draw_cell(84, 118, 0.72)
    b6 += draw_bulb(250, 110, 0.8, lit=False)
    b6 += '<path d="M84 82 V68 H134 M192 94 H250" stroke="#475569" stroke-width="3" fill="none"/>'
    b6 += '<path d="M84 150 V162 H250 V142" stroke="#475569" stroke-width="3" fill="none"/>'
    b6 += '<line x1="134" y1="94" x2="184" y2="72" stroke="#dc2626" stroke-width="5" stroke-linecap="round"/>'
    b6 += '<circle cx="134" cy="94" r="5" fill="#1e293b"/><circle cx="192" cy="94" r="5" fill="#1e293b"/>'
    # ON panel
    b6 += '<rect x="330" y="22" width="286" height="156" rx="12" fill="#f0fdf4" stroke="#16a34a" stroke-width="2"/>'
    b6 += pill(473, 44, 'स्विच ऑन (ON)', 155, '#166534', '#16a34a', 13)
    b6 += draw_cell(390, 118, 0.72)
    b6 += draw_bulb(556, 110, 0.8, lit=True)
    b6 += '<path d="M390 82 V68 H440 M498 94 H556" stroke="#15803d" stroke-width="3" fill="none"/>'
    b6 += '<path d="M390 150 V162 H556 V142" stroke="#15803d" stroke-width="3" fill="none"/>'
    b6 += '<line x1="440" y1="94" x2="498" y2="94" stroke="#16a34a" stroke-width="5" stroke-linecap="round"/>'
    b6 += '<circle cx="440" cy="94" r="5" fill="#1e293b"/><circle cx="498" cy="94" r="5" fill="#1e293b"/>'
    save('electric_switch', 640, 200, b6)

    # 7. Conductor vs Insulator
    b7 = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
    # Conductor left
    b7 += '<rect x="24" y="22" width="286" height="156" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>'
    b7 += pill(167, 44, 'विद्युत् चालक (धातु की चाबी)', 205, '#166534', '#15803d', 12.5)
    b7 += draw_cell(76, 118, 0.68)
    b7 += draw_bulb(256, 112, 0.76, lit=True)
    b7 += '<path d="M76 82 V68 H256 V84 M76 150 V160 H132 M200 160 H256 V142" stroke="#15803d" stroke-width="3" fill="none"/>'
    # Key in gap
    b7 += '<circle cx="140" cy="160" r="8" fill="#eab308" stroke="#78350f" stroke-width="2"/><rect x="148" y="157" width="48" height="6" rx="2" fill="#eab308" stroke="#78350f" stroke-width="1.5"/>'
    # Insulator right
    b7 += '<rect x="330" y="22" width="286" height="156" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>'
    b7 += pill(473, 44, 'अचालक / रोधक (रबर या लकड़ी)', 225, '#9a3412', '#ea580c', 12.5)
    b7 += draw_cell(382, 118, 0.68)
    b7 += draw_bulb(562, 112, 0.76, lit=False)
    b7 += '<path d="M382 82 V68 H562 V84 M382 150 V160 H438 M506 160 H562 V142" stroke="#64748b" stroke-width="3" fill="none"/>'
    b7 += '<rect x="440" y="151" width="64" height="18" rx="4" fill="#fb7185" stroke="#9f1239" stroke-width="2"/>'
    save('conductor_insulator', 640, 200, b7)


def build_icons() -> None:
    # 1. silver (चांदी)
    save('silver', 120, 120,
         shadow() + '<polygon points="24,78 44,52 96,52 76,78" fill="url(#ch12_sil)" stroke="#475569" stroke-width="2.5"/>'
         '<polygon points="24,78 76,78 76,94 24,94" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
         '<polygon points="76,78 96,52 96,68 76,94" fill="#94a3b8" stroke="#475569" stroke-width="2.5"/>'
         '<circle cx="48" cy="40" r="14" fill="#e2e8f0" stroke="#64748b" stroke-width="2.2"/><path d="M40 34 l16 12" stroke="#fff" stroke-width="2.5"/>',
         lgrad('sil', '#ffffff', '#cbd5e1', 1, 1))

    # 2. copper (तांबा)
    save('copper', 120, 120,
         shadow() + '<ellipse cx="60" cy="64" rx="34" ry="26" fill="none" stroke="#c2410c" stroke-width="11"/>'
         '<ellipse cx="60" cy="64" rx="34" ry="26" fill="none" stroke="#fb923c" stroke-width="5"/>'
         '<path d="M26 64 L16 92 M94 64 L104 92" stroke="#c2410c" stroke-width="6" stroke-linecap="round"/>')

    # 3. aluminium (एल्युमीनियम)
    save('aluminium', 120, 120,
         shadow() + '<path d="M24 38 L86 30 L96 86 L34 94 Z" fill="url(#ch12_alu)" stroke="#475569" stroke-width="2.5"/>'
         '<path d="M36 52 L80 46 M40 68 L84 62" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.8"/>',
         lgrad('alu', '#f1f5f9', '#94a3b8', 1, 1))

    # 4. rubber (रबर)
    save('rubber', 120, 120,
         shadow() + '<polygon points="22,70 64,34 98,54 56,90" fill="#f43f5e" stroke="#881337" stroke-width="2.5"/>'
         '<polygon points="22,70 56,90 56,102 22,82" fill="#e11d48" stroke="#881337" stroke-width="2.5"/>'
         '<polygon points="56,90 98,54 98,66 56,102" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>')

    # 5. plastic (प्लास्टिक)
    save('plastic', 120, 120,
         shadow() + '<rect x="44" y="22" width="32" height="12" rx="3" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
         '<path d="M40 34 H80 L88 52 V96 Q88 102 80 102 H40 Q32 102 32 96 V52 Z" fill="url(#ch12_pl)" stroke="#0369a1" stroke-width="2.5"/>'
         '<rect x="34" y="60" width="52" height="22" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5"/>',
         lgrad('pl', '#bae6fd', '#38bdf8'))

    # 6. glass (कांच)
    save('glass', 120, 120,
         shadow() + '<polygon points="34,26 86,26 78,98 42,98" fill="url(#ch12_gl)" stroke="#0284c7" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="26" rx="26" ry="6" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
         '<line x1="44" y1="38" x2="49" y2="88" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
         lgrad('gl', '#ffffff', '#bae6fd'))

    # 7. wood (लकड़ी)
    save('wood', 120, 120,
         shadow() + '<path d="M22 54 H84 A14 20 0 0 1 84 94 H22 A14 20 0 0 1 22 54Z" fill="url(#ch12_wd)" stroke="#451a03" stroke-width="2.5"/>'
         '<ellipse cx="22" cy="74" rx="12" ry="20" fill="#fde68a" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="22" cy="74" rx="6" ry="11" fill="none" stroke="#92400e" stroke-width="1.8"/>'
         '<path d="M42 66 H78 M46 80 H72" stroke="#78350f" stroke-width="2" stroke-linecap="round"/>',
         lgrad('wd', '#b45309', '#78350f'))

    # 8. paper (कागज)
    save('paper', 120, 120,
         shadow() + '<path d="M30 22 H74 L92 40 V98 H30 Z" fill="#ffffff" stroke="#475569" stroke-width="2.5"/>'
         '<path d="M74 22 V40 H92" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>'
         '<path d="M42 54 H80 M42 68 H80 M42 82 H68" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>')

    # 9. air (वायु)
    save('air', 120, 120,
         shadow() + '<path d="M20 48 H78 C92 48 92 30 78 30 C68 30 66 40 72 42" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M16 66 H94 C106 66 106 84 92 84 C82 84 80 74 86 72" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M26 84 H68" fill="none" stroke="#7dd3fc" stroke-width="5" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
