#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and food icons for Vigyan VI Ch 2."""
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


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#d8f3dc', '#74c69d')
        + lgrad('hero_plate', '#f8f9fa', '#ced4da')
        + lgrad('hero_gold', '#ffe066', '#f08c00')
    )
    b = '<rect width="720" height="230" fill="url(#hero_sky)"/>'
    b += '<path d="M0 150 Q180 110 360 148 T720 132 V230 H0Z" fill="#52b788"/>'
    b += '<path d="M0 175 Q220 145 450 175 T720 165 V230 H0Z" fill="#2d6a4f"/>'
    # Sun + rays
    b += '<circle cx="80" cy="48" r="28" fill="#ffd43b"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += f'<line x1="{80+math.cos(a)*34:.0f}" y1="{48+math.sin(a)*34:.0f}" x2="{80+math.cos(a)*44:.0f}" y2="{48+math.sin(a)*44:.0f}" stroke="#fcc419" stroke-width="3" stroke-linecap="round"/>'
    # Balanced Diet Thali center
    b += '<ellipse cx="360" cy="148" rx="168" ry="62" fill="url(#hero_plate)" stroke="#6c757d" stroke-width="3"/>'
    b += '<ellipse cx="360" cy="145" rx="146" ry="50" fill="#f1f3f5"/>'
    # Dal, Sabzi, Curd bowls
    for cx, c in ((276, '#f59f00'), (342, '#2f9e44'), (406, '#fff9db')):
        b += f'<ellipse cx="{cx}" cy="124" rx="28" ry="17" fill="#adb5bd"/><ellipse cx="{cx}" cy="122" rx="23" ry="12" fill="{c}"/>'
    # Roti + Rice
    for i in range(2):
        b += f'<ellipse cx="{304+i*8}" cy="{168-i*5}" rx="50" ry="20" fill="#e6b875" stroke="#b07d38" stroke-width="2"/>'
    b += '<ellipse cx="426" cy="164" rx="46" ry="20" fill="#ffffff" stroke="#dee2e6" stroke-width="2"/>'
    # Fresh fruit & milk glass beside thali
    b += '<path d="M555 110 h34 l-4 58 h-26 z" fill="#e7f5ff" stroke="#4dabf7" stroke-width="2.5"/>'
    b += '<path d="M557 125 h30 l-3 41 h-24 z" fill="#ffffff"/>'
    b += '<circle cx="152" cy="154" r="22" fill="#e03131" stroke="#a61e4d" stroke-width="2"/>'
    b += '<path d="M152 132 q10 -12 20 -2 q-10 8 -20 2Z" fill="#2b8a3e"/>'
    # 5 Nutrient Orb Badges floating neatly across top arc
    badges = [
        (165, 58, 'कार्बोहाइड्रेट', '#b85c00', '#fff4e6'),
        (295, 42, 'प्रोटीन', '#b4232c', '#fff0f3'),
        (425, 42, 'वसा', '#7048e8', '#f3f0ff'),
        (555, 58, 'विटामिन व खनिज', '#1f7a3a', '#ebfbee'),
    ]
    for bx, by, lbl, st, bg in badges:
        bw = len(lbl) * 9.5 + 30
        b += f'<rect x="{bx-bw/2:.1f}" y="{by-16}" width="{bw:.1f}" height="32" rx="16" fill="{bg}" stroke="{st}" stroke-width="2.5"/>'
        b += f'<text x="{bx}" y="{by+5}" font-size="14" font-weight="700" fill="{st}" text-anchor="middle">{lbl}</text>'
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Protein Violet Color Test
    defs1 = lgrad('pt_glass', '#e7f5ff', '#a5d8ff', 1, 0) + lgrad('pt_violet', '#9c36b5', '#6741d9')
    b1 = '<rect x="10" y="10" width="620" height="190" rx="14" fill="#f8f0fc" stroke="#d0bfff" stroke-width="2"/>'
    # Rack + Test Tube
    b1 += '<rect x="145" y="156" width="140" height="16" rx="5" fill="#b08968" stroke="#6f4e37" stroke-width="2.5"/>'
    b1 += '<path d="M192 48 v92 a22 22 0 0 0 44 0 v-92 z" fill="url(#pt_glass)" stroke="#1864ab" stroke-width="3"/>'
    b1 += '<path d="M196 92 v48 a18 18 0 0 0 36 0 v-48 z" fill="url(#pt_violet)"/>'
    b1 += '<ellipse cx="214" cy="48" rx="22" ry="5" fill="#d0ebff" stroke="#1864ab" stroke-width="2.5"/>'
    # Dropper adding CuSO4 + NaOH
    b1 += '<path d="M275 30 l28 -18 a10 10 0 0 1 12 16 l-28 18 z" fill="#e03131" stroke="#343a40" stroke-width="2"/>'
    b1 += '<path d="M275 30 l-36 24 l4 6 l36 -24 z" fill="#ffffff" stroke="#495057" stroke-width="2"/>'
    b1 += '<path d="M236 66 q-8 10 0 18 q8 -8 0 -18Z" fill="#339af0"/>'
    b1 += leader(230, 120, 415, 76, '#6b3fa0')
    b1 += pill(455, 76, 'बैंगनी रंग = प्रोटीन', 200, '#6b3fa0', '#6b3fa0', 14)
    b1 += leader(280, 45, 415, 134, '#1558b0')
    b1 += pill(455, 134, 'कॉपर सल्फेट + कास्टिक सोडा', 240, '#1558b0', '#1558b0', 13)
    save('protein_test', 640, 210, b1, defs1)

    # 2. Fat Translucent Oil Patch Test
    defs2 = lgrad('ft_paper', '#fff9db', '#f3d9a4')
    b2 = '<rect x="10" y="10" width="620" height="190" rx="14" fill="#fff9f0" stroke="#ffd8a8" stroke-width="2"/>'
    b2 += '<polygon points="120,38 295,28 310,168 135,178" fill="url(#ft_paper)" stroke="#8c5a2b" stroke-width="3"/>'
    b2 += '<ellipse cx="215" cy="105" rx="46" ry="34" fill="#fab005" opacity="0.52" stroke="#d97706" stroke-width="2" stroke-dasharray="4 3"/>'
    b2 += '<ellipse cx="222" cy="102" rx="22" ry="15" fill="#ffe066" opacity="0.78"/>'
    # Light rays through grease spot
    for y in (84, 105, 126):
        b2 += f'<line x1="65" y1="{y}" x2="155" y2="{y}" stroke="#f59f00" stroke-width="3" stroke-dasharray="5 3"/>'
    b2 += leader(258, 105, 425, 72, '#b85c00')
    b2 += pill(460, 72, 'कागज पर तेल का धब्बा', 210, '#b85c00', '#b85c00', 14)
    b2 += pill(460, 134, 'वसा की उपस्थिति दर्शाता है', 230, '#b4232c', '#b4232c', 13)
    save('fat_test', 640, 210, b2, defs2)

    # 3. Vitamins Overview Badges A, B-Complex, C, D, E, K
    b3 = '<rect x="8" y="8" width="664" height="234" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    vits = [
        (118, 72, 'विटामिन A', 'त्वचा तथा आँखें', '#ea580c', '#fff7ed'),
        (340, 72, 'विटामिन B-कॉम्प्लैक्स', 'विटामिन समूह', '#2563eb', '#eff6ff'),
        (562, 72, 'विटामिन C', 'रोगों से लड़ना', '#16a34a', '#f0fdf4'),
        (145, 174, 'विटामिन D', 'सूर्य प्रकाश · दाँत व हड्डी', '#ca8a04', '#fefce8'),
        (375, 174, 'विटामिन E', 'स्वस्थ कोशिकाएं', '#9333ea', '#faf5ff'),
        (555, 174, 'विटामिन K', 'शरीर सुरक्षा', '#dc2626', '#fef2f2'),
    ]
    for vx, vy, title, desc, col, bg in vits:
        bw = 186 if 'B-' not in title and 'D' not in title else 214
        b3 += f'<rect x="{vx-bw/2:.1f}" y="{vy-34}" width="{bw}" height="68" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b3 += f'<text x="{vx}" y="{vy-5}" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        b3 += f'<text x="{vx}" y="{vy+19}" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">{desc}</text>'
    save('vitamins_chart', 680, 250, b3, '')

    # 4. Roughage & Water Action Flow
    b4 = '<rect x="10" y="10" width="620" height="175" rx="14" fill="#f0f9ff" stroke="#bae6fd" stroke-width="2"/>'
    # Roughage block
    b4 += '<rect x="30" y="34" width="265" height="126" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2.5"/>'
    b4 += '<text x="162" y="66" font-size="17" font-weight="700" fill="#15803d" text-anchor="middle">रुक्षांश (आहारी रेशे)</text>'
    b4 += '<text x="162" y="98" font-size="13" fill="#1e293b" text-anchor="middle">बिना पचे भोजन को</text>'
    b4 += '<text x="162" y="122" font-size="13" fill="#1e293b" text-anchor="middle">बाहर निकालने में सहायता</text>'
    # Water block
    b4 += '<rect x="345" y="34" width="265" height="126" rx="12" fill="#eff6ff" stroke="#1d4ed8" stroke-width="2.5"/>'
    b4 += '<text x="477" y="66" font-size="17" font-weight="700" fill="#1d4ed8" text-anchor="middle">जल (Water)</text>'
    b4 += '<text x="477" y="98" font-size="13" fill="#1e293b" text-anchor="middle">पोषकों का अवशोषण +</text>'
    b4 += '<text x="477" y="122" font-size="13" fill="#1e293b" text-anchor="middle">मूत्र व पसीना बाहर निकालना</text>'
    save('water_fiber_role', 640, 195, b4, '')


def build_icons() -> None:
    # 1. potato
    save('potato', 120, 120,
         shadow() + '<ellipse cx="60" cy="64" rx="42" ry="30" transform="rotate(-12 60 64)" fill="url(#pot_g)" stroke="#8c5a2b" stroke-width="3"/>'
         '<circle cx="42" cy="54" r="3" fill="#7c4d21"/><circle cx="72" cy="58" r="2.8" fill="#7c4d21"/><circle cx="56" cy="76" r="3.2" fill="#7c4d21"/>',
         lgrad('pot_g', '#e9c46a', '#c98a4b'))

    # 2. sweet_potato
    save('sweet_potato', 120, 120,
         shadow() + '<path d="M18 76 Q58 26 102 48 Q72 96 18 76Z" fill="url(#sp_g)" stroke="#7f1d1d" stroke-width="3"/>'
         '<path d="M40 58 q12 8 22 4 M64 62 q10 6 16 2" stroke="#fca5a5" stroke-width="2" fill="none"/>',
         lgrad('sp_g', '#be185d', '#881337'))

    # 3. papaya
    save('papaya', 120, 120,
         shadow() + '<ellipse cx="60" cy="62" rx="40" ry="34" fill="#fb923c" stroke="#2f855a" stroke-width="4"/>'
         '<ellipse cx="60" cy="62" rx="22" ry="18" fill="#fed7aa"/>'
         + ''.join(f'<circle cx="{52+(i%3)*8}" cy="{52+(i//3)*8}" r="2.8" fill="#27272a"/>' for i in range(9)))

    # 4. chana
    save('chana', 120, 120,
         shadow() + '<ellipse cx="44" cy="66" rx="22" ry="20" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="76" cy="62" rx="22" ry="20" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M38 56 q6 -6 14 0 M70 52 q6 -6 14 0" stroke="#fde68a" stroke-width="2" fill="none"/>')

    # 5. pea
    save('pea', 120, 120,
         shadow() + '<path d="M18 68 Q60 32 104 52 Q72 96 18 68Z" fill="#40c057" stroke="#2b8a3e" stroke-width="3"/>'
         '<circle cx="42" cy="64" r="10" fill="#a9e34b" stroke="#2b8a3e" stroke-width="2"/>'
         '<circle cx="62" cy="60" r="10" fill="#a9e34b" stroke="#2b8a3e" stroke-width="2"/>'
         '<circle cx="82" cy="56" r="9.5" fill="#a9e34b" stroke="#2b8a3e" stroke-width="2"/>')

    # 6. rajma
    save('rajma', 120, 120,
         shadow() + '<path d="M22 66 h76 a34 26 0 0 1 -76 0Z" fill="#e5e7eb" stroke="#64748b" stroke-width="2.5"/>'
         '<ellipse cx="46" cy="56" rx="14" ry="8" transform="rotate(-20 46 56)" fill="#991b1b" stroke="#450a0a" stroke-width="2"/>'
         '<ellipse cx="72" cy="54" rx="14" ry="8" transform="rotate(15 72 54)" fill="#b91c1c" stroke="#450a0a" stroke-width="2"/>'
         '<ellipse cx="58" cy="46" rx="13" ry="7" fill="#7f1d1d" stroke="#450a0a" stroke-width="2"/>')

    # 7. moong
    save('moong', 120, 120,
         shadow() + '<path d="M22 66 h76 a34 26 0 0 1 -76 0Z" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
         '<circle cx="46" cy="54" r="7" fill="#16a34a"/><circle cx="60" cy="50" r="7" fill="#22c55e"/><circle cx="74" cy="55" r="7" fill="#15803d"/>'
         '<circle cx="54" cy="60" r="6" fill="#22c55e"/><circle cx="66" cy="60" r="6" fill="#16a34a"/>')

    # 8. soyabean
    save('soyabean', 120, 120,
         shadow() + '<ellipse cx="44" cy="62" rx="18" ry="13" fill="#fde68a" stroke="#a16207" stroke-width="2.5"/>'
         '<ellipse cx="74" cy="56" rx="18" ry="13" fill="#fef08a" stroke="#a16207" stroke-width="2.5"/>'
         '<ellipse cx="58" cy="76" rx="18" ry="13" fill="#fcd34d" stroke="#a16207" stroke-width="2.5"/>')

    # 9. peanut
    save('peanut', 120, 120,
         shadow() + '<path d="M26 66 c-6 -16 14 -28 28 -16 c10 -12 36 -8 38 8 c2 16 -20 26 -34 14 c-12 14 -28 8 -32 -6Z" fill="#e9c46a" stroke="#92400e" stroke-width="3"/>'
         '<path d="M36 56 h42 M38 66 h38" stroke="#b45309" stroke-width="1.5" stroke-dasharray="3 3"/>')

    # 10. sesame (तिल)
    save('sesame', 120, 120,
         shadow() + '<path d="M24 68 h72 a32 24 0 0 1 -72 0Z" fill="#dbeafe" stroke="#1e40af" stroke-width="2.5"/>'
         '<path d="M30 66 Q60 40 90 66Z" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
         + ''.join(f'<circle cx="{42+k*7}" cy="{58-(k%2)*6}" r="2.2" fill="#78350f"/>' for k in range(6)))

    # 11. giri (coconut kernel)
    save('giri', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="34" fill="#78350f" stroke="#451a03" stroke-width="3"/>'
         '<circle cx="60" cy="60" r="26" fill="#fffbeb"/><circle cx="60" cy="60" r="15" fill="#e0f2fe"/>')

    # 12. ghee jar
    save('ghee', 120, 120,
         shadow() + '<rect x="34" y="34" width="52" height="62" rx="10" fill="#fef08a" stroke="#b45309" stroke-width="3"/>'
         '<rect x="38" y="22" width="44" height="14" rx="5" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<rect x="42" y="52" width="36" height="22" rx="4" fill="#ffffff"/><text x="60" y="68" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">घी</text>')

    # 13. butter (मक्खन)
    save('butter', 120, 120,
         shadow() + '<ellipse cx="60" cy="84" rx="44" ry="12" fill="#e2e8f0" stroke="#64748b" stroke-width="2.5"/>'
         '<polygon points="32,74 78,74 90,52 44,52" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         '<polygon points="32,74 44,52 44,40 32,60" fill="#facc15" stroke="#ca8a04" stroke-width="2"/>')

    # 14. iodine dropper bottle
    save('iodine', 120, 120,
         shadow() + '<rect x="38" y="42" width="44" height="54" rx="8" fill="#78350f" stroke="#451a03" stroke-width="3"/>'
         '<rect x="48" y="24" width="24" height="18" rx="4" fill="#334155"/><rect x="44" y="58" width="32" height="20" fill="#fef3c7"/>'
         '<text x="60" y="72" font-size="11" font-weight="700" fill="#78350f" text-anchor="middle">I2</text>')

    # 15. ginger (अदरक)
    save('ginger', 120, 120,
         shadow() + '<path d="M24 72 Q34 42 54 52 Q66 30 82 46 Q98 48 92 68 Q78 86 58 76 Q38 88 24 72Z" fill="#e9c46a" stroke="#92400e" stroke-width="3"/>')

    # 16. crab (केकड़ा)
    save('crab', 120, 120,
         shadow() + '<ellipse cx="60" cy="68" rx="28" ry="20" fill="#ef4444" stroke="#7f1d1d" stroke-width="3"/>'
         '<circle cx="48" cy="52" r="5" fill="#fff"/><circle cx="72" cy="52" r="5" fill="#fff"/>'
         '<circle cx="48" cy="52" r="2.2" fill="#000"/><circle cx="72" cy="52" r="2.2" fill="#000"/>'
         '<path d="M32 62 q-16 -18 -4 -28 q8 10 2 20 M88 62 q16 -18 4 -28 q-8 10 -2 20" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<path d="M34 74 l-16 12 M36 80 l-12 14 M86 74 l16 12 M84 80 l12 14" stroke="#991b1b" stroke-width="3" stroke-linecap="round"/>')

    # 17. banana (केला)
    save('banana', 120, 120,
         shadow() + '<path d="M24 44 Q46 92 98 72 Q76 102 36 88 Q16 74 24 44Z" fill="#facc15" stroke="#a16207" stroke-width="3"/>'
         '<rect x="20" y="38" width="8" height="8" rx="2" fill="#78350f"/>')

    # 18. spinach (पालक)
    save('spinach', 120, 120,
         shadow() + '<path d="M60 94 V40" stroke="#15803d" stroke-width="5" stroke-linecap="round"/>'
         '<ellipse cx="46" cy="54" rx="20" ry="28" transform="rotate(-22 46 54)" fill="#22c55e" stroke="#14532d" stroke-width="2.5"/>'
         '<ellipse cx="74" cy="54" rx="20" ry="28" transform="rotate(22 74 54)" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>')

    # 19. apple (सेब)
    save('apple', 120, 120,
         shadow() + '<path d="M60 36 C40 24 22 42 26 68 C30 92 48 98 60 90 C72 98 90 92 94 68 C98 42 80 24 60 36Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="3"/>'
         '<path d="M60 36 q4 -12 12 -14" stroke="#78350f" stroke-width="3.5" fill="none"/><ellipse cx="72" cy="26" rx="10" ry="5" fill="#22c55e" stroke="#14532d" stroke-width="2"/>')

    # 20. liver (यकृत)
    save('liver', 120, 120,
         shadow() + '<path d="M22 66 Q22 34 62 36 Q96 36 96 54 Q96 74 60 76 Q34 86 22 66Z" fill="#9f1239" stroke="#4c0519" stroke-width="3"/>'
         '<path d="M58 38 q-2 22 -8 38" stroke="#fecdd3" stroke-width="2" fill="none"/>')

    # 21. grain (साबुत खाद्यान्न)
    save('grain', 120, 120,
         shadow() + '<path d="M30 88 Q24 44 46 36 h28 Q96 44 90 88Z" fill="#d97706" stroke="#78350f" stroke-width="3"/>'
         '<rect x="44" y="24" width="32" height="14" rx="4" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<circle cx="52" cy="60" r="4" fill="#fef3c7"/><circle cx="64" cy="54" r="4" fill="#fef3c7"/><circle cx="68" cy="68" r="4" fill="#fef3c7"/>')

    # 22. fruit (ताजे फल)
    save('fruit', 120, 120,
         shadow() + '<circle cx="48" cy="64" r="24" fill="#fb923c" stroke="#9a3412" stroke-width="3"/>'
         '<circle cx="76" cy="70" r="18" fill="#84cc16" stroke="#3f6212" stroke-width="3"/>'
         '<circle cx="64" cy="48" r="14" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>')

    # 23. sattu (सत्तू)
    save('sattu', 120, 120,
         shadow() + '<path d="M22 66 h76 a34 26 0 0 1 -76 0Z" fill="#e5e7eb" stroke="#475569" stroke-width="2.5"/>'
         '<path d="M28 66 Q60 32 92 66Z" fill="#eab308" stroke="#854d0e" stroke-width="2"/>')

    # 24. jaggery (गुड़)
    save('jaggery', 120, 120,
         shadow() + '<rect x="28" y="54" width="36" height="32" rx="6" fill="#b45309" stroke="#451a03" stroke-width="3"/>'
         '<rect x="54" y="42" width="38" height="34" rx="6" fill="#d97706" stroke="#451a03" stroke-width="3"/>')

    # 25. sprout_seed (अंकुरित बीज)
    save('sprout_seed', 120, 120,
         shadow() + '<ellipse cx="52" cy="68" rx="22" ry="16" fill="#22c55e" stroke="#14532d" stroke-width="3"/>'
         '<path d="M72 64 Q96 48 88 28" stroke="#f8fafc" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M72 64 Q96 48 88 28" stroke="#94a3b8" stroke-width="2" fill="none"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
