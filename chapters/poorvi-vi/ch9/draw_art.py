#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG artwork for Poorvi (VI) Ch 9: Spices that Heal Us."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'poorvi_ch9_'


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(svgname: str, gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    full_id = f'{PREFIX}{svgname}_{gid}'
    return (
        f'<linearGradient id="{full_id}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(svgname: str, gid: str, c1: str, c2: str) -> str:
    full_id = f'{PREFIX}{svgname}_{gid}'
    return (
        f'<radialGradient id="{full_id}" cx="45%" cy="40%" r="60%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def gid_ref(svgname: str, gid: str) -> str:
    return f'url(#{PREFIX}{svgname}_{gid})'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330',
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


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    s = 'hero'
    defs = (
        lgrad(s, 'sky', '#fff7ed', '#fed7aa')
        + lgrad(s, 'table', '#d97706', '#92400e')
        + lgrad(s, 'dabba', '#e2e8f0', '#94a3b8')
        + lgrad(s, 'paper', '#fffbeb', '#fde68a')
        + rgrad(s, 'sun', '#fef08a', '#f59e0b')
    )
    b = f'<rect width="720" height="230" fill="{gid_ref(s, "sky")}"/>'
    # Rolling nature leaves backdrop (Nurturing Nature)
    b += '<path d="M0 165 Q180 120 360 160 T720 140 V230 H0Z" fill="#bbf7d0"/>'
    b += '<path d="M0 185 Q240 155 480 185 T720 175 V230 H0Z" fill="#86efac"/>'
    b += f'<rect x="0" y="182" width="720" height="48" fill="{gid_ref(s, "table")}" opacity="0.28"/>'

    # Warm morning sun + botanical leaf sprigs left & right
    b += f'<circle cx="72" cy="48" r="24" fill="{gid_ref(s, "sun")}"/>'
    for k in range(8):
        ang = k * math.pi / 4
        b += (
            f'<line x1="{72+math.cos(ang)*30:.1f}" y1="{48+math.sin(ang)*30:.1f}" '
            f'x2="{72+math.cos(ang)*39:.1f}" y2="{48+math.sin(ang)*39:.1f}" '
            f'stroke="#f59e0b" stroke-width="2.5" stroke-linecap="round"/>'
        )

    # Daadi's Letter on left
    b += f'<g transform="translate(86, 86) rotate(-6)">'
    b += f'<rect x="0" y="0" width="142" height="104" rx="10" fill="{gid_ref(s, "paper")}" stroke="#b45309" stroke-width="2.5"/>'
    b += '<path d="M0 8 L71 54 L142 8" fill="none" stroke="#d97706" stroke-width="2.2"/>'
    b += '<rect x="18" y="60" width="84" height="6" rx="3" fill="#d97706" opacity="0.55"/>'
    b += '<rect x="18" y="74" width="66" height="6" rx="3" fill="#d97706" opacity="0.45"/>'
    b += '<circle cx="116" cy="78" r="11" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b += '</g>'

    # Center Indian Spice Box (Masala Dabba)
    b += f'<ellipse cx="370" cy="148" rx="126" ry="54" fill="{gid_ref(s, "dabba")}" stroke="#475569" stroke-width="3"/>'
    b += '<ellipse cx="370" cy="142" rx="112" ry="44" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>'
    # 7 katoris inside masala dabba
    katoris = [
        (370, 142, '#f59e0b', 'Haldi'),
        (312, 126, '#d97706', 'Methi'),
        (428, 126, '#92400e', 'Jeera'),
        (294, 152, '#78350f', 'Laung'),
        (446, 152, '#15803d', 'Elaichi'),
        (338, 166, '#a16207', 'Saunf'),
        (404, 166, '#3f3f46', 'Pepper'),
    ]
    for kx, ky, kcol, _ in katoris:
        b += f'<ellipse cx="{kx}" cy="{ky}" rx="23" ry="14" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>'
        b += f'<ellipse cx="{kx}" cy="{ky-1}" rx="18" ry="10" fill="{kcol}"/>'

    # Mortar & pestle + Tulsi sprig on right
    b += '<path d="M548 134 h64 l-10 42 h-44 z" fill="#78716c" stroke="#44403c" stroke-width="2.5"/>'
    b += '<ellipse cx="580" cy="134" rx="32" ry="9" fill="#a8a29e" stroke="#44403c" stroke-width="2.5"/>'
    b += '<rect x="582" y="102" width="12" height="38" rx="6" transform="rotate(24 588 121)" fill="#d6d3d1" stroke="#44403c" stroke-width="2"/>'
    # Cinnamon & ginger accents
    b += '<rect x="218" y="176" width="42" height="10" rx="5" transform="rotate(-14 239 181)" fill="#9a3412" stroke="#431407" stroke-width="2"/>'
    b += '<rect x="224" y="186" width="40" height="10" rx="5" transform="rotate(6 244 191)" fill="#b45309" stroke="#431407" stroke-width="2"/>'
    # Tulsi leaves on right
    b += '<path d="M648 178 Q650 130 658 106" stroke="#15803d" stroke-width="3.5" fill="none"/>'
    b += '<ellipse cx="636" cy="138" rx="15" ry="9" transform="rotate(-30 636 138)" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
    b += '<ellipse cx="668" cy="130" rx="15" ry="9" transform="rotate(28 668 130)" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    b += '<ellipse cx="655" cy="108" rx="12" ry="8" fill="#4ade80" stroke="#14532d" stroke-width="2"/>'

    # Top pill badges
    b += pill(190, 42, "Daadi's Letter", 150, '#9a3412', '#ea580c', '#fff7ed', 13)
    b += pill(370, 36, 'Kitchen Spices', 155, '#15803d', '#16a34a', '#f0fdf4', 13)
    b += pill(550, 42, 'Shared Wisdom', 155, '#6b21a8', '#9333ea', '#faf5ff', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Knowledge Chain across Generations
    s1 = 'knowledge_chain'
    d1 = lgrad(s1, 'bg', '#fff7ed', '#fef3c7')
    b1 = f'<rect x="8" y="8" width="664" height="194" rx="14" fill="{gid_ref(s1, "bg")}" stroke="#fdba74" stroke-width="2"/>'
    nodes = [
        (115, 92, "Daadi's Grandmother", 'Kitchen cures source', '#9a3412', '#ffedd5'),
        (340, 92, 'Daadi', 'Learnt as a child &amp; shares', '#1558b0', '#eff6ff'),
        (565, 92, 'Vikram &amp; Vaibhavi', 'Identify &amp; consult elders', '#1f7a3a', '#f0fdf4'),
    ]
    b1 += '<line x1="205" y1="92" x2="255" y2="92" stroke="#ea580c" stroke-width="3.5" stroke-dasharray="5 3"/>'
    b1 += '<polygon points="255,85 268,92 255,99" fill="#ea580c"/>'
    b1 += '<line x1="425" y1="92" x2="475" y2="92" stroke="#1558b0" stroke-width="3.5" stroke-dasharray="5 3"/>'
    b1 += '<polygon points="475,85 488,92 475,99" fill="#1558b0"/>'
    for nx, ny, title, sub, col, fill in nodes:
        b1 += f'<rect x="{nx-86}" y="{ny-44}" width="172" height="88" rx="14" fill="{fill}" stroke="{col}" stroke-width="2.5"/>'
        b1 += f'<text x="{nx}" y="{ny-8}" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        b1 += f'<text x="{nx}" y="{ny+16}" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">{sub}</text>'
    b1 += pill(340, 174, 'Chain of family knowledge passed down with love &amp; guidance', 460, '#b4232c', '#b4232c', '#fff1f1', 12)
    save('knowledge_chain', 680, 210, b1, d1)

    # 2. Plant Parts of Spices Diagram
    s2 = 'plant_parts'
    d2 = lgrad(s2, 'soil', '#92400e', '#78350f') + lgrad(s2, 'sky', '#f0fdf4', '#dcfce7')
    b2 = f'<rect x="8" y="8" width="664" height="244" rx="14" fill="{gid_ref(s2, "sky")}" stroke="#86efac" stroke-width="2"/>'
    # Soil band
    b2 += f'<rect x="180" y="182" width="320" height="54" rx="10" fill="{gid_ref(s2, "soil")}"/>'
    # Stylized spice plant center
    b2 += '<path d="M340 192 V56" stroke="#15803d" stroke-width="8" stroke-linecap="round"/>'
    b2 += '<path d="M340 144 Q305 130 286 118" stroke="#15803d" stroke-width="4" fill="none"/>'
    b2 += '<path d="M340 112 Q378 96 398 84" stroke="#15803d" stroke-width="4" fill="none"/>'
    # Leaves, flower bud, fruit pod, bark patch, underground rhizome
    b2 += '<ellipse cx="282" cy="116" rx="22" ry="11" transform="rotate(-20 282 116)" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
    b2 += '<circle cx="340" cy="48" r="11" fill="#f97316" stroke="#9a3412" stroke-width="2.2"/>'
    b2 += '<ellipse cx="402" cy="82" rx="14" ry="9" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    b2 += '<rect x="334" y="132" width="12" height="32" rx="3" fill="#9a3412" stroke="#431407" stroke-width="1.8"/>'
    b2 += '<path d="M312 204 Q340 188 370 206 Q344 224 312 204Z" fill="#f59e0b" stroke="#92400e" stroke-width="2.2"/>'
    # Leaders + Pills
    b2 += leader(340, 48, 175, 44, '#b4232c')
    b2 += pill(118, 44, 'Flower bud: Clove', 180, '#b4232c', '#b4232c', '#fff1f1', 12)
    b2 += leader(402, 82, 505, 58, '#1f7a3a')
    b2 += pill(565, 58, 'Fruit/Pod: Pepper &amp; Cardamom', 206, '#1f7a3a', '#1f7a3a', '#f0fdf4', 11)
    b2 += leader(392, 108, 505, 118, '#b85c00')
    b2 += pill(565, 118, 'Seeds: Fenugreek, Cumin', 196, '#b85c00', '#b85c00', '#fff7ed', 12)
    b2 += leader(336, 148, 175, 140, '#9a3412')
    b2 += pill(118, 140, 'Bark: Cinnamon', 165, '#9a3412', '#9a3412', '#fff7ed', 12)
    b2 += leader(318, 206, 175, 208, '#ca8a04')
    b2 += pill(118, 208, 'Rhizome: Turmeric &amp; Ginger', 202, '#854d0e', '#ca8a04', '#fefce8', 11)
    save('plant_parts', 680, 260, b2, d2)

    # 3. Modals and Helping Expressions Chart
    s3 = 'modals_chart'
    b3 = '<rect x="8" y="8" width="664" height="234" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    modals = [
        (118, 70, 'may', 'Suggestion / permission', '#1558b0', '#eff6ff'),
        (340, 70, 'should', 'Advice', '#1f7a3a', '#f0fdf4'),
        (562, 70, 'can', 'Ability / possibility', '#b85c00', '#fff7ed'),
        (118, 174, 'must', 'Compulsion / strong need', '#b4232c', '#fff1f1'),
        (340, 174, 'need to', 'Necessity', '#6b3fa0', '#f6f0ff'),
        (562, 174, 'used to', 'Past habit', '#0f766e', '#f0fdfa'),
    ]
    for mx, my, word, fn, col, bg in modals:
        b3 += f'<rect x="{mx-96}" y="{my-38}" width="192" height="76" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b3 += f'<text x="{mx}" y="{my-6}" font-size="18" font-weight="700" fill="{col}" text-anchor="middle">{word}</text>'
        b3 += f'<text x="{mx}" y="{my+20}" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">{fn}</text>'
    save('modals_chart', 680, 250, b3, '')

    # 4. Tulsi Fact Sheet Visual
    s4 = 'tulsi_facts'
    d4 = lgrad(s4, 'bg', '#ecfdf5', '#d1fae5')
    b4 = f'<rect x="8" y="8" width="664" height="224" rx="14" fill="{gid_ref(s4, "bg")}" stroke="#6ee7b7" stroke-width="2"/>'
    # Center Tulsi plant illustration
    b4 += '<circle cx="340" cy="118" r="56" fill="#ffffff" stroke="#16a34a" stroke-width="3"/>'
    b4 += '<path d="M340 156 V80" stroke="#15803d" stroke-width="4.5" stroke-linecap="round"/>'
    b4 += '<ellipse cx="322" cy="118" rx="18" ry="11" transform="rotate(-25 322 118)" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
    b4 += '<ellipse cx="358" cy="114" rx="18" ry="11" transform="rotate(25 358 114)" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    b4 += '<ellipse cx="340" cy="88" rx="13" ry="17" fill="#4ade80" stroke="#14532d" stroke-width="2"/>'
    b4 += '<text x="340" y="196" font-size="14" font-weight="700" fill="#14532d" text-anchor="middle">Tulsi (Queen of Herbs)</text>'
    # 4 surrounding fact pills
    b4 += leader(292, 92, 224, 58, '#15803d')
    b4 += pill(122, 58, 'Family: Basil | Shrub', 190, '#14532d', '#16a34a', '#ffffff', 12)
    b4 += leader(292, 146, 224, 172, '#1558b0')
    b4 += pill(122, 172, 'North central India origin', 196, '#1558b0', '#1558b0', '#ffffff', 12)
    b4 += leader(388, 92, 456, 58, '#6b3fa0')
    b4 += pill(558, 58, 'Glucose &amp; cholesterol', 190, '#6b3fa0', '#6b3fa0', '#ffffff', 12)
    b4 += leader(388, 146, 456, 172, '#b85c00')
    b4 += pill(558, 172, 'Raw / tea; toothpaste', 190, '#b85c00', '#b85c00', '#ffffff', 12)
    save('tulsi_facts', 680, 240, b4, d4)

    # 5. Home Remedies Preparation Flow (Passage 1 & 2)
    s5 = 'cough_remedies'
    b5 = '<rect x="8" y="8" width="664" height="184" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    b5 += '<rect x="26" y="24" width="302" height="152" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2.5"/>'
    b5 += '<text x="177" y="54" font-size="15" font-weight="700" fill="#c2410c" text-anchor="middle">Remedy 1: Ginger + Honey</text>'
    b5 += '<text x="177" y="84" font-size="12.5" fill="#1e293b" text-anchor="middle">2 tsp grated ginger juice</text>'
    b5 += '<text x="177" y="108" font-size="12.5" fill="#1e293b" text-anchor="middle">+ 2.5 tsp honey, warm slightly</text>'
    b5 += '<text x="177" y="132" font-size="12.5" fill="#1e293b" text-anchor="middle">3 to 4 times/day for cough</text>'
    b5 += '<rect x="352" y="24" width="302" height="152" rx="12" fill="#f0fdf4" stroke="#16a34a" stroke-width="2.5"/>'
    b5 += '<text x="503" y="54" font-size="15" font-weight="700" fill="#15803d" text-anchor="middle">Remedy 2: Herbal Powder</text>'
    b5 += '<text x="503" y="84" font-size="12.5" fill="#1e293b" text-anchor="middle">10g each: long pepper, dry ginger,</text>'
    b5 += '<text x="503" y="108" font-size="12.5" fill="#1e293b" text-anchor="middle">basil leaves + 4-6 cardamoms</text>'
    b5 += '<text x="503" y="132" font-size="12.5" fill="#1e293b" text-anchor="middle">Grind fine + equal honey</text>'
    save('cough_remedies', 680, 200, b5, '')


def build_riddle_cards() -> None:
    # 4 custom 240x140 illustrations for the Riddles cards block
    # 1. Heeng riddle card
    s = 'card_heeng'
    d = lgrad(s, 'bg', '#fff7ed', '#ffedd5')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<ellipse cx="120" cy="112" rx="58" ry="12" fill="#00000014"/>'
    b += '<path d="M58 84 h124 a46 28 0 0 1 -124 0Z" fill="#e2e8f0" stroke="#475569" stroke-width="2.5"/>'
    b += '<polygon points="88,82 104,54 126,64 118,82" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
    b += '<polygon points="122,82 138,50 156,66 146,82" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
    b += pill(120, 26, 'Asafoetida (Heeng)', 150, '#9a3412', '#ea580c', '#ffffff', 12)
    save('card_heeng', 240, 140, b, d)

    # 2. Ginger riddle card
    s = 'card_ginger'
    d = lgrad(s, 'bg', '#fefce8', '#fef08a')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<ellipse cx="120" cy="114" rx="64" ry="11" fill="#78350f" opacity="0.25"/>'
    b += '<path d="M64 88 Q74 52 106 66 Q124 42 146 60 Q176 58 172 86 Q152 106 122 94 Q92 108 64 88Z" fill="#e9c46a" stroke="#92400e" stroke-width="3"/>'
    b += '<path d="M98 76 q10 8 20 2 M136 74 q10 6 16 2" stroke="#b45309" stroke-width="2" fill="none"/>'
    b += pill(120, 26, 'Ginger (Adrak)', 130, '#854d0e', '#ca8a04', '#ffffff', 12)
    save('card_ginger', 240, 140, b, d)

    # 3. Methi riddle card
    s = 'card_methi'
    d = lgrad(s, 'bg', '#fffbeb', '#fde68a')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<path d="M62 86 h116 a44 26 0 0 1 -116 0Z" fill="#f8fafc" stroke="#64748b" stroke-width="2.5"/>'
    b += '<path d="M72 84 Q120 48 168 84Z" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    for sx, sy in ((96, 74), (112, 66), (126, 72), (140, 68), (118, 78), (134, 78)):
        b += f'<rect x="{sx}" y="{sy}" width="7" height="5" rx="1.5" fill="#fef08a" stroke="#78350f" stroke-width="1"/>'
    b += pill(120, 26, 'Fenugreek (Methi)', 145, '#92400e', '#d97706', '#ffffff', 12)
    save('card_methi', 240, 140, b, d)

    # 4. Black pepper riddle card
    s = 'card_pepper'
    d = lgrad(s, 'bg', '#f8fafc', '#e2e8f0')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<ellipse cx="120" cy="112" rx="54" ry="10" fill="#00000018"/>'
    b += '<path d="M64 86 h112 a42 26 0 0 1 -112 0Z" fill="#ffffff" stroke="#475569" stroke-width="2.5"/>'
    for px, py in ((92, 74), (108, 66), (124, 62), (140, 68), (102, 80), (118, 76), (134, 80), (148, 78)):
        b += f'<circle cx="{px}" cy="{py}" r="7.5" fill="#1e293b" stroke="#09090b" stroke-width="1.5"/>'
        b += f'<circle cx="{px-2}" cy="{py-2}" r="1.8" fill="#64748b"/>'
    b += pill(120, 26, 'Black pepper', 126, '#1e293b', '#475569', '#ffffff', 12)
    save('card_pepper', 240, 140, b, d)


def build_icons() -> None:
    # 1. Turmeric (Haldi)
    s = 'turmeric'
    save(s, 120, 120,
         shadow()
         + f'<path d="M22 76 Q46 46 84 60 Q98 68 88 82 Q52 94 22 76Z" fill="{gid_ref(s, "g")}" stroke="#9a3412" stroke-width="2.5"/>'
         + '<ellipse cx="86" cy="72" rx="12" ry="10" fill="#facc15" stroke="#9a3412" stroke-width="2"/>'
         + '<path d="M44 64 v12 M62 62 v14" stroke="#92400e" stroke-width="1.8"/>',
         lgrad(s, 'g', '#fbbf24', '#d97706'))

    # 2. Fenugreek (Methi)
    s = 'fenugreek'
    save(s, 120, 120,
         shadow()
         + '<path d="M22 68 h76 a34 26 0 0 1 -76 0Z" fill="#f8fafc" stroke="#64748b" stroke-width="2.5"/>'
         + '<path d="M28 66 Q60 36 92 66Z" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         + ''.join(f'<rect x="{38+k*8}" y="{54-(k%2)*6}" width="6" height="5" rx="1.5" fill="#fde047" stroke="#78350f" stroke-width="1"/>' for k in range(6)))

    # 3. Cumin (Jeera)
    s = 'cumin'
    save(s, 120, 120,
         shadow()
         + '<path d="M22 68 h76 a34 26 0 0 1 -76 0Z" fill="#e2e8f0" stroke="#475569" stroke-width="2.5"/>'
         + '<path d="M30 66 Q60 38 90 66Z" fill="#a8a29e" stroke="#57534e" stroke-width="2"/>'
         + ''.join(f'<ellipse cx="{40+k*8}" cy="{56-(k%2)*6}" rx="4.5" ry="2" transform="rotate({-25+k*10} {40+k*8} {56-(k%2)*6})" fill="#57534e"/>' for k in range(6)))

    # 4. Asafoetida (Heeng)
    s = 'asafoetida'
    save(s, 120, 120,
         shadow()
         + '<ellipse cx="60" cy="86" rx="40" ry="12" fill="#e2e8f0" stroke="#64748b" stroke-width="2.5"/>'
         + '<polygon points="34,78 46,48 64,58 58,78" fill="#92400e" stroke="#451a03" stroke-width="2.2"/>'
         + '<path d="M62 78 Q76 52 90 78Z" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>')

    # 5. Cinnamon (Dalchini)
    s = 'cinnamon'
    save(s, 120, 120,
         shadow()
         + '<rect x="24" y="54" width="70" height="18" rx="8" transform="rotate(-18 59 63)" fill="#9a3412" stroke="#431407" stroke-width="2.5"/>'
         + '<rect x="28" y="64" width="70" height="18" rx="8" transform="rotate(8 63 73)" fill="#b45309" stroke="#431407" stroke-width="2.5"/>'
         + '<circle cx="94" cy="76" r="7" fill="#7c2d12" stroke="#431407" stroke-width="2"/>')

    # 6. Clove (Laung)
    s = 'clove'
    save(s, 120, 120,
         shadow()
         + '<g transform="rotate(-24 54 64)"><rect x="46" y="42" width="10" height="44" rx="4" fill="#57260b" stroke="#2d1305" stroke-width="2"/><circle cx="51" cy="40" r="8" fill="#78350f" stroke="#2d1305" stroke-width="2"/></g>'
         + '<g transform="rotate(20 72 64)"><rect x="66" y="44" width="10" height="44" rx="4" fill="#451a03" stroke="#2d1305" stroke-width="2"/><circle cx="71" cy="42" r="8" fill="#92400e" stroke="#2d1305" stroke-width="2"/></g>')

    # 7. Ginger (Adrak)
    s = 'ginger'
    save(s, 120, 120,
         shadow()
         + f'<path d="M22 74 Q32 42 54 54 Q66 32 82 48 Q98 50 92 70 Q76 88 56 76 Q38 88 22 74Z" fill="{gid_ref(s, "g")}" stroke="#92400e" stroke-width="2.8"/>'
         + '<path d="M44 64 q10 6 18 2 M68 60 q8 6 14 2" stroke="#b45309" stroke-width="2" fill="none"/>',
         lgrad(s, 'g', '#fde68a', '#d97706'))

    # 8. Black pepper (Kali mirch)
    s = 'black_pepper'
    save(s, 120, 120,
         shadow()
         + '<path d="M22 68 h76 a34 26 0 0 1 -76 0Z" fill="#f8fafc" stroke="#475569" stroke-width="2.5"/>'
         + ''.join(
             f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1e293b" stroke="#09090b" stroke-width="1.8"/>'
             f'<circle cx="{cx-2}" cy="{cy-2}" r="2" fill="#64748b"/>'
             for cx, cy in ((42, 60), (58, 52), (74, 58), (50, 66), (66, 66), (80, 64))
         ))

    # 9. Fennel (Saunf)
    s = 'fennel'
    save(s, 120, 120,
         shadow()
         + '<path d="M22 68 h76 a34 26 0 0 1 -76 0Z" fill="#f0fdf4" stroke="#15803d" stroke-width="2.5"/>'
         + '<path d="M28 66 Q60 36 92 66Z" fill="#84cc16" stroke="#3f6212" stroke-width="2"/>'
         + ''.join(f'<ellipse cx="{40+k*8}" cy="{56-(k%2)*6}" rx="4.5" ry="2.2" transform="rotate({-20+k*9} {40+k*8} {56-(k%2)*6})" fill="#3f6212"/>' for k in range(6)))

    # 10. Cardamom (Elaichi)
    s = 'cardamom'
    save(s, 120, 120,
         shadow()
         + '<ellipse cx="48" cy="66" rx="22" ry="14" transform="rotate(-24 48 66)" fill="#84cc16" stroke="#3f6212" stroke-width="2.5"/>'
         + '<ellipse cx="74" cy="60" rx="20" ry="13" transform="rotate(18 74 60)" fill="#a3e635" stroke="#3f6212" stroke-width="2.5"/>'
         + '<circle cx="62" cy="82" r="3.5" fill="#27272a"/><circle cx="70" cy="84" r="3.5" fill="#27272a"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_riddle_cards()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
