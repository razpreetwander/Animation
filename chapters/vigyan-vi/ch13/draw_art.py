#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 13."""
from pathlib import Path
import math
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'ch13_'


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


def bar_magnet(x: float, y: float, w: float = 130, h: float = 36, left: str = 'N', right: str = 'S') -> str:
    c_l = '#dc2626' if left == 'N' else '#2563eb'
    c_r = '#2563eb' if right == 'S' else '#dc2626'
    s = f'<rect x="{x}" y="{y}" width="{w/2}" height="{h}" rx="4" fill="{c_l}" stroke="#1e293b" stroke-width="2.2"/>'
    s += f'<rect x="{x + w/2}" y="{y}" width="{w/2}" height="{h}" rx="4" fill="{c_r}" stroke="#1e293b" stroke-width="2.2"/>'
    s += f'<rect x="{x + w/2 - 3}" y="{y}" width="6" height="{h}" fill="#e2e8f0"/>'
    s += f'<text x="{x + w*0.25}" y="{y + h*0.67}" font-size="{int(h*0.52)}" font-weight="700" fill="#ffffff" text-anchor="middle">{left}</text>'
    s += f'<text x="{x + w*0.75}" y="{y + h*0.67}" font-size="{int(h*0.52)}" font-weight="700" fill="#ffffff" text-anchor="middle">{right}</text>'
    return s


def build_hero() -> None:
    defs = lgrad('hero_bg', '#0c4a6e', '#1e3a8a', 1, 1) + lgrad('hero_iron', '#e2e8f0', '#64748b')
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_bg)"/>'
    # Field lines aura
    for rx, ry in ((145, 58), (165, 76), (185, 94)):
        b += f'<ellipse cx="340" cy="138" rx="{rx}" ry="{ry}" fill="none" stroke="#38bdf8" stroke-width="1.6" stroke-dasharray="6 5" opacity="0.55"/>'
    # U-shaped magnet left-center
    b += '<g transform="translate(150 135) rotate(-18)">'
    b += '<path d="M-42 -55 V12 A42 42 0 0 0 42 12 V-55 H20 V12 A20 20 0 0 1 -20 12 V-55 Z" fill="#dc2626" stroke="#0f172a" stroke-width="2.5"/>'
    b += '<rect x="20" y="-55" width="22" height="36" fill="#2563eb" stroke="#0f172a" stroke-width="2"/>'
    b += '<rect x="-42" y="-55" width="22" height="16" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/>'
    b += '<rect x="20" y="-55" width="22" height="16" fill="#e2e8f0" stroke="#0f172a" stroke-width="1.8"/>'
    b += '<text x="-31" y="-22" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">N</text>'
    b += '<text x="31" y="-22" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">S</text>'
    b += '</g>'
    # Floating iron nails attracted toward U-magnet
    for nx, ny, ang in ((232, 92, -35), (255, 118, -20), (242, 146, -10)):
        b += f'<g transform="translate({nx} {ny}) rotate({ang})"><rect x="0" y="-3" width="32" height="6" rx="2" fill="url(#{PREFIX}hero_iron)" stroke="#1e293b" stroke-width="1.5"/><rect x="-3" y="-6" width="5" height="12" rx="1" fill="#94a3b8" stroke="#1e293b" stroke-width="1.4"/></g>'
    # Bar magnet center
    b += bar_magnet(290, 120, 150, 42, 'N', 'S')
    # Compass right
    b += '<circle cx="568" cy="138" r="52" fill="#f8fafc" stroke="#f59e0b" stroke-width="6"/>'
    b += '<circle cx="568" cy="138" r="44" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>'
    b += '<text x="568" y="106" font-size="12" font-weight="700" fill="#dc2626" text-anchor="middle">N</text>'
    b += '<text x="568" y="178" font-size="12" font-weight="700" fill="#1e293b" text-anchor="middle">S</text>'
    b += '<text x="534" y="142" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">W</text>'
    b += '<text x="602" y="142" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">E</text>'
    b += '<polygon points="568,108 575,138 561,138" fill="#dc2626"/>'
    b += '<polygon points="568,168 575,138 561,138" fill="#2563eb"/>'
    b += '<circle cx="568" cy="138" r="5" fill="#fbbf24" stroke="#78350f" stroke-width="1.5"/>'
    # Top badges
    b += pill(145, 34, 'प्राकृतिक व कृत्रिम चुंबक', 195, '#991b1b', '#ef4444', 12.5, '#fff1f2')
    b += pill(365, 34, 'उत्तरी व दक्षिणी ध्रुव', 175, '#1e3a8a', '#60a5fa', 12.5, '#eff6ff')
    b += pill(575, 34, 'दिकसूचक व दिशा ज्ञान', 180, '#854d0e', '#facc15', 12.5, '#fefce8')
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Magnus Shepherd Discovery
    defs1 = lgrad('md_sky', '#e0f2fe', '#bae6fd') + lgrad('md_rock', '#475569', '#1e293b')
    b1 = f'<rect x="8" y="8" width="624" height="184" rx="14" fill="url(#{PREFIX}md_sky)" stroke="#0284c7" stroke-width="2"/>'
    b1 += '<path d="M8 145 Q170 95 360 138 T632 125 V192 H8Z" fill="#86efac"/>'
    b1 += '<path d="M8 166 Q220 142 460 166 T632 158 V192 H8Z" fill="#4ade80"/>'
    # Shepherd Magnus
    b1 += '<circle cx="170" cy="74" r="16" fill="#fde68a" stroke="#78350f" stroke-width="2"/>'
    b1 += '<path d="M154 68 Q170 52 186 68Z" fill="#7c2d12"/>'
    b1 += '<rect x="155" y="92" width="30" height="48" rx="8" fill="#ea580c" stroke="#7c2d12" stroke-width="2"/>'
    b1 += '<line x1="162" y1="140" x2="158" y2="170" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'
    b1 += '<line x1="178" y1="140" x2="182" y2="170" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'
    # Wooden stick with iron cap stuck to magnetite rock
    b1 += '<line x1="184" y1="106" x2="262" y2="148" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>'
    b1 += '<rect x="255" y="142" width="16" height="12" rx="2" transform="rotate(28 263 148)" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
    # Magnetite rock
    b1 += f'<polygon points="258,168 278,136 322,132 346,158 332,178 268,178" fill="url(#{PREFIX}md_rock)" stroke="#0f172a" stroke-width="2.5"/>'
    b1 += '<path d="M276 130 Q262 120 278 110 M292 126 Q304 114 290 104" stroke="#dc2626" stroke-width="2.2" fill="none"/>'
    # Leaders & Labels
    b1 += leader(188, 72, 425, 50, '#9a3412')
    b1 += pill(490, 50, 'गड़रिया : मैग्नस (प्राचीन यूनान)', 225, '#9a3412', '#ea580c', 12.5)
    b1 += leader(264, 146, 425, 102, '#1558b0')
    b1 += pill(490, 102, 'छड़ी के सिरे पर लोहा चिपका', 225, '#1e40af', '#1558b0', 12.5)
    b1 += leader(325, 156, 425, 154, '#1e293b')
    b1 += pill(490, 154, 'मैग्नेटाइट पत्थर (प्राकृतिक चुंबक)', 235, '#0f172a', '#334155', 12.5)
    save('magnus_discovery', 640, 200, b1, defs1)

    # 2. Natural vs Artificial Magnets
    b2 = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # Left Natural
    b2 += '<rect x="22" y="22" width="210" height="156" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2"/>'
    b2 += pill(127, 42, 'प्राकृतिक चुंबक', 150, '#166534', '#15803d', 13)
    b2 += '<polygon points="75,134 95,82 148,76 178,108 162,144 88,146" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>'
    b2 += '<text x="127" y="168" font-size="13" font-weight="700" fill="#14532d" text-anchor="middle">मैग्नेटाइट (प्रकृति से प्राप्त)</text>'
    # Right Artificial
    b2 += '<rect x="246" y="22" width="372" height="156" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2"/>'
    b2 += pill(432, 42, 'कृत्रिम चुंबक (लोहे से निर्मित)', 225, '#1e40af', '#1d4ed8', 13)
    b2 += bar_magnet(272, 74, 105, 30, 'N', 'S')
    b2 += '<text x="324" y="128" font-size="12.5" font-weight="700" fill="#1e293b" text-anchor="middle">छड़ चुंबक</text>'
    # Cylindrical / Ring
    b2 += '<circle cx="440" cy="88" r="24" fill="#dc2626" stroke="#1e293b" stroke-width="2.2"/>'
    b2 += '<circle cx="440" cy="88" r="10" fill="#eff6ff" stroke="#1e293b" stroke-width="2"/>'
    b2 += '<text x="440" y="128" font-size="12.5" font-weight="700" fill="#1e293b" text-anchor="middle">गोलंत चुंबक</text>'
    # Horseshoe
    b2 += '<g transform="translate(550 96) scale(0.75)"><path d="M-30 -40 V10 A30 30 0 0 0 30 10 V-40 H15 V10 A15 15 0 0 1 -15 10 V-40 Z" fill="#dc2626" stroke="#1e293b" stroke-width="2.5"/><rect x="15" y="-40" width="15" height="26" fill="#2563eb" stroke="#1e293b" stroke-width="2"/></g>'
    b2 += '<text x="550" y="128" font-size="12.5" font-weight="700" fill="#1e293b" text-anchor="middle">नाल चुंबक</text>'
    b2 += '<text x="432" y="164" font-size="12" font-weight="500" fill="#334155" text-anchor="middle">विभिन्न आकारों में बनाए जाते हैं</text>'
    save('magnet_types', 640, 200, b2)

    # 3. Magnet Poles + Iron Filings at ends
    b3 = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#faf5ff" stroke="#c084fc" stroke-width="2"/>'
    # Stand & suspended bar magnet on left
    b3 += '<rect x="42" y="172" width="130" height="12" rx="4" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
    b3 += '<rect x="64" y="34" width="10" height="138" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
    b3 += '<rect x="64" y="34" width="104" height="10" rx="3" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
    b3 += '<line x1="158" y1="44" x2="158" y2="96" stroke="#475569" stroke-width="2"/>'
    b3 += bar_magnet(98, 96, 120, 32, 'N', 'S')
    b3 += pill(158, 152, 'सदैव उत्तर-दक्षिण दिशा', 175, '#5b21b6', '#7c3aed', 12)
    # Right side: Iron filings concentrated on ends
    b3 += '<rect x="310" y="24" width="300" height="162" rx="12" fill="#ffffff" stroke="#a855f7" stroke-width="2"/>'
    b3 += pill(460, 46, 'दोनों सिरों पर अधिक आकर्षण शक्ति', 240, '#6b21a8', '#9333ea', 12.5)
    b3 += bar_magnet(370, 92, 180, 36, 'N', 'S')
    # Iron filings clustered at N and S ends
    for dx, dy in ((-8, -4), (-12, 8), (-6, 18), (-10, 28), (-2, 36), (4, -6), (8, 38), (182, -4), (186, 8), (184, 20), (188, 30), (176, 38), (174, -6)):
        b3 += f'<circle cx="{370+dx}" cy="{92+dy}" r="3.5" fill="#1e293b"/>'
    b3 += '<text x="378" y="166" font-size="12" font-weight="700" fill="#dc2626" text-anchor="middle">उत्तरी ध्रुव</text>'
    b3 += '<text x="542" y="166" font-size="12" font-weight="700" fill="#2563eb" text-anchor="middle">दक्षिणी ध्रुव</text>'
    save('magnet_poles', 640, 210, b3)

    # 4. Compass & Ancient Thread Navigation
    b4 = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    # Left panel: Ancient traveler hanging magnet
    b4 += '<rect x="24" y="22" width="276" height="156" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2"/>'
    b4 += pill(162, 42, 'धागे से लटका चुंबक (प्राचीन)', 220, '#92400e', '#d97706', 12.5)
    b4 += '<line x1="80" y1="68" x2="244" y2="68" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
    b4 += '<line x1="162" y1="68" x2="162" y2="108" stroke="#334155" stroke-width="2"/>'
    b4 += bar_magnet(108, 108, 108, 30, 'N', 'S')
    b4 += '<text x="162" y="162" font-size="12" font-weight="700" fill="#78350f" text-anchor="middle">यात्रियों द्वारा दिशा-निर्धारण</text>'
    # Right panel: Modern Compass
    b4 += '<rect x="318" y="22" width="298" height="156" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b4 += pill(467, 42, 'दिकसूचक (कम्पास)', 170, '#1e40af', '#1558b0', 13)
    b4 += '<circle cx="467" cy="112" r="52" fill="#f8fafc" stroke="#d97706" stroke-width="6"/>'
    b4 += '<text x="467" y="76" font-size="11.5" font-weight="700" fill="#dc2626" text-anchor="middle">उत्तर (N)</text>'
    b4 += '<text x="467" y="156" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">दक्षिण (S)</text>'
    b4 += '<text x="427" y="116" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">W</text>'
    b4 += '<text x="507" y="116" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">E</text>'
    b4 += '<polygon points="467,82 474,112 460,112" fill="#dc2626"/>'
    b4 += '<polygon points="467,142 474,112 460,112" fill="#2563eb"/>'
    b4 += '<circle cx="467" cy="112" r="4.5" fill="#facc15" stroke="#78350f" stroke-width="1.5"/>'
    save('compass', 640, 200, b4)

    # 5. Cards: Attract vs Repel (300 x 185)
    ca = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#ecfdf5" stroke="#16a34a" stroke-width="2"/>'
    ca += pill(150, 30, 'असमान ध्रुव : आकर्षण', 185, '#166534', '#16a34a', 13)
    ca += bar_magnet(24, 82, 102, 34, 'S', 'N')
    ca += bar_magnet(174, 82, 102, 34, 'S', 'N')
    ca += '<path d="M132 99 H146 M138 92 L147 99 L138 106" stroke="#16a34a" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    ca += '<path d="M168 99 H154 M162 92 L153 99 L162 106" stroke="#16a34a" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    ca += '<text x="150" y="152" font-size="13" font-weight="700" fill="#14532d" text-anchor="middle">N और S एक-दूसरे को खींचते हैं</text>'
    save('attract', 300, 185, ca)

    cr = '<rect x="6" y="6" width="288" height="173" rx="12" fill="#fef2f2" stroke="#dc2626" stroke-width="2"/>'
    cr += pill(150, 30, 'समान ध्रुव : प्रतिकर्षण', 185, '#991b1b', '#dc2626', 13)
    cr += bar_magnet(18, 82, 98, 34, 'S', 'N')
    cr += bar_magnet(184, 82, 98, 34, 'N', 'S')
    cr += '<path d="M144 99 H124 M133 92 L123 99 L133 106" stroke="#dc2626" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    cr += '<path d="M156 99 H176 M167 92 L177 99 L167 106" stroke="#dc2626" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    cr += '<text x="150" y="152" font-size="13" font-weight="700" fill="#991b1b" text-anchor="middle">N और N दूर धकेलते हैं</text>'
    save('repel', 300, 185, cr)

    # 6. Separation of iron from mixture
    b6 = '<rect x="8" y="8" width="624" height="179" rx="14" fill="#fff7ed" stroke="#fb923c" stroke-width="2"/>'
    # Tray with sand and iron particles
    b6 += '<polygon points="100,132 340,132 325,168 115,168" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    for sx, sy in ((135, 148), (175, 152), (245, 154), (290, 148), (210, 158)):
        b6 += f'<circle cx="{sx}" cy="{sy}" r="3" fill="#d97706"/>'
    # Horseshoe magnet above tray pulling iron filings
    b6 += '<g transform="translate(220 66) scale(0.9)"><path d="M-34 -34 V10 A34 34 0 0 0 34 10 V-34 H16 V10 A16 16 0 0 1 -16 10 V-34 Z" fill="#dc2626" stroke="#1e293b" stroke-width="2.5" transform="rotate(180)"/><rect x="-34" y="12" width="18" height="22" fill="#dc2626" stroke="#1e293b" stroke-width="2"/><rect x="16" y="12" width="18" height="22" fill="#2563eb" stroke="#1e293b" stroke-width="2"/></g>'
    # Iron particles leaping up to poles
    for ix, iy in ((195, 108), (204, 118), (212, 102), (235, 106), (244, 116), (228, 122)):
        b6 += f'<circle cx="{ix}" cy="{iy}" r="3.5" fill="#1e293b"/>'
        b6 += f'<line x1="{ix}" y1="{iy+4}" x2="{ix}" y2="132" stroke="#475569" stroke-width="1.4" stroke-dasharray="3 2"/>'
    b6 += leader(255, 76, 420, 64, '#dc2626')
    b6 += pill(485, 64, 'लौह पदार्थ चुंबक की ओर खिंचे', 235, '#991b1b', '#dc2626', 12.5)
    b6 += leader(315, 148, 420, 134, '#b45309')
    b6 += pill(485, 134, 'रेत / अचुंबकीय मिश्रण शेष', 225, '#92400e', '#d97706', 12.5)
    save('magnet_separation', 640, 195, b6)


def build_icons() -> None:
    save('magnetite', 120, 120,
         shadow() + '<polygon points="24,84 36,36 74,26 98,58 84,92 36,96" fill="url(#ch13_mg)" stroke="#0f172a" stroke-width="2.5"/>'
         '<path d="M44 48 L66 42 M54 68 L78 62" stroke="#94a3b8" stroke-width="2.5"/>',
         lgrad('mg', '#64748b', '#1e293b', 1, 1))

    save('bar_magnet', 120, 120,
         shadow() + '<g transform="rotate(-18 60 62)">' + bar_magnet(14, 46, 92, 30, 'N', 'S') + '</g>')

    save('ring_magnet', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="36" fill="#dc2626" stroke="#1e293b" stroke-width="2.5"/>'
         '<path d="M60 24 A36 36 0 0 1 60 96 Z" fill="#2563eb" stroke="#1e293b" stroke-width="2"/>'
         '<circle cx="60" cy="60" r="14" fill="#ffffff" stroke="#1e293b" stroke-width="2.5"/>')

    save('horseshoe_magnet', 120, 120,
         shadow() + '<g transform="translate(60 58)"><path d="M-32 -34 V8 A32 32 0 0 0 32 8 V-34 H16 V8 A16 16 0 0 1 -16 8 V-34 Z" fill="#dc2626" stroke="#1e293b" stroke-width="2.5"/>'
         '<rect x="16" y="-34" width="16" height="24" fill="#2563eb" stroke="#1e293b" stroke-width="2"/>'
         '<rect x="-32" y="-34" width="16" height="10" fill="#e2e8f0" stroke="#1e293b" stroke-width="1.5"/>'
         '<rect x="16" y="-34" width="16" height="10" fill="#e2e8f0" stroke="#1e293b" stroke-width="1.5"/></g>')

    save('iron', 120, 120,
         shadow() + '<rect x="26" y="42" width="66" height="10" rx="3" fill="#64748b" stroke="#1e293b" stroke-width="2" transform="rotate(-12 60 47)"/>'
         '<rect x="24" y="66" width="70" height="10" rx="3" fill="#94a3b8" stroke="#1e293b" stroke-width="2" transform="rotate(14 60 71)"/>'
         '<circle cx="28" cy="48" r="7" fill="#475569" stroke="#1e293b" stroke-width="2"/>')

    save('nickel', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="32" fill="url(#ch13_nk)" stroke="#475569" stroke-width="3"/>'
         '<circle cx="60" cy="60" r="22" fill="none" stroke="#ffffff" stroke-width="2" stroke-dasharray="4 3"/>'
         '<text x="60" y="66" font-size="18" font-weight="700" fill="#334155" text-anchor="middle">Ni</text>',
         lgrad('nk', '#f8fafc', '#94a3b8', 1, 1))

    save('cobalt', 120, 120,
         shadow() + '<polygon points="28,74 44,32 82,36 94,76 62,94" fill="url(#ch13_cb)" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="18" font-weight="700" fill="#ffffff" text-anchor="middle">Co</text>',
         lgrad('cb', '#60a5fa', '#1e40af', 1, 1))

    save('cloth', 120, 120,
         shadow() + '<path d="M24 44 Q60 30 96 44 L90 88 Q60 76 30 88 Z" fill="#f43f5e" stroke="#881337" stroke-width="2.5"/>'
         '<path d="M34 54 Q60 44 86 54 M32 70 Q60 60 88 70" stroke="#fda4af" stroke-width="2.5" fill="none"/>')

    save('wood', 120, 120,
         shadow() + '<path d="M22 54 H84 A14 20 0 0 1 84 94 H22 A14 20 0 0 1 22 54Z" fill="#b45309" stroke="#451a03" stroke-width="2.5"/>'
         '<ellipse cx="22" cy="74" rx="12" ry="20" fill="#fde68a" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="22" cy="74" rx="5" ry="10" fill="none" stroke="#92400e" stroke-width="1.8"/>')

    save('leather', 120, 120,
         shadow() + '<path d="M24 38 Q60 28 92 42 L86 88 Q54 96 26 84 Z" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<path d="M32 46 Q58 38 82 48 L78 80 Q54 86 34 76 Z" fill="none" stroke="#fcd34d" stroke-width="1.8" stroke-dasharray="4 3"/>')

    save('plastic', 120, 120,
         shadow() + '<rect x="34" y="34" width="46" height="58" rx="8" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<path d="M80 44 H94 A10 14 0 0 1 94 74 H80" fill="none" stroke="#0369a1" stroke-width="5"/>'
         '<ellipse cx="57" cy="34" rx="23" ry="6" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
