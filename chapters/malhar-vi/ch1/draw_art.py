#!/usr/bin/env python3
"""Generate custom AceYourExaam-style SVG artwork for Malhar VI Ch 1 (मातृभूमि)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)

MARKS = set(
    '\u0900\u0901\u0902\u0903\u093a\u093b\u093c\u093e\u093f\u0940\u0941\u0942'
    '\u0943\u0944\u0945\u0946\u0947\u0948\u0949\u094a\u094b\u094c\u094d\u094e'
    '\u094f\u0951\u0952\u0955\u0956\u0957\u0962\u0963'
)
WIDE_MATRAS = set('\u093e\u093f\u0940\u094b\u094c')


def est_w(txt: str, size: float) -> float:
    base = sum(1 for c in txt if c not in MARKS)
    wide = sum(1 for c in txt if c in WIDE_MATRAS)
    return (base * 0.72 + wide * 0.36) * size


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


def pill(x: float, y: float, text: str, w: float = 0, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 13) -> str:
    pw = max(w, est_w(text, size) + 34)
    return (
        f'<g><rect x="{x - pw/2:.1f}" y="{y - 15:.1f}" width="{pw:.1f}" height="30" rx="15" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{escape(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 36) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('mal_ch1_hero_sky', '#fff4cc', '#bce3ff')
        + lgrad('mal_ch1_hero_mtn', '#64748b', '#334155')
        + lgrad('mal_ch1_hero_land', '#95d5b2', '#2d6a4f')
        + lgrad('mal_ch1_hero_sea', '#38bdf8', '#0369a1')
        + lgrad('mal_ch1_hero_sun', '#ffe066', '#f59f00')
    )
    b = '<rect width="720" height="230" fill="url(#mal_ch1_hero_sky)"/>'
    # Rising sun
    b += '<circle cx="115" cy="64" r="32" fill="url(#mal_ch1_hero_sun)"/>'
    for k in range(10):
        a = k * math.pi / 5
        b += (
            f'<line x1="{115+math.cos(a)*38:.0f}" y1="{64+math.sin(a)*38:.0f}" '
            f'x2="{115+math.cos(a)*50:.0f}" y2="{64+math.sin(a)*50:.0f}" '
            f'stroke="#f59f00" stroke-width="3" stroke-linecap="round"/>'
        )
    # Himalayas touching sky
    b += '<polygon points="150,155 245,42 335,155" fill="url(#mal_ch1_hero_mtn)" stroke="#1e293b" stroke-width="2"/>'
    b += '<polygon points="275,155 365,30 455,155" fill="url(#mal_ch1_hero_mtn)" stroke="#1e293b" stroke-width="2"/>'
    b += '<polygon points="395,155 485,54 575,155" fill="url(#mal_ch1_hero_mtn)" stroke="#1e293b" stroke-width="2"/>'
    # Snow caps
    b += '<polygon points="216,78 245,42 272,78 258,72 245,82 232,72" fill="#ffffff"/>'
    b += '<polygon points="334,72 365,30 396,72 380,66 365,78 350,66" fill="#ffffff"/>'
    b += '<polygon points="459,84 485,54 511,84 498,79 485,88 472,79" fill="#ffffff"/>'
    # Green plains and hills
    b += '<path d="M0 150 Q180 120 360 148 T720 138 V230 H0Z" fill="url(#mal_ch1_hero_land)"/>'
    # Triveni / Ganga-Yamuna rivers flowing
    b += '<path d="M275 135 Q310 165 360 175 T415 198" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linecap="round"/>'
    b += '<path d="M350 135 Q360 160 360 175" fill="none" stroke="#7dd3fc" stroke-width="6" stroke-linecap="round"/>'
    b += '<path d="M430 138 Q390 162 360 175" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>'
    # Sindhu ocean at base
    b += '<path d="M0 192 Q90 182 180 192 T360 192 T540 192 T720 192 V230 H0Z" fill="url(#mal_ch1_hero_sea)"/>'
    for wx in range(30, 690, 90):
        b += f'<path d="M{wx} 210 q22 -7 44 0" stroke="#e0f2fe" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    # Mango grove & Koel on right
    b += '<path d="M620 188 v-48" stroke="#78350f" stroke-width="10" stroke-linecap="round"/>'
    b += '<circle cx="620" cy="122" r="34" fill="#15803d"/><circle cx="596" cy="134" r="24" fill="#22c55e"/><circle cx="644" cy="134" r="24" fill="#16a34a"/>'
    for mx, my in ((602, 126), (628, 114), (636, 138)):
        b += f'<ellipse cx="{mx}" cy="{my}" rx="5" ry="7" fill="#fbbf24" stroke="#b45309" stroke-width="1.2"/>'
    # Koel bird
    b += '<ellipse cx="576" cy="108" rx="12" ry="7" fill="#1e293b"/><circle cx="586" cy="103" r="5" fill="#1e293b"/><polygon points="591,102 598,104 591,106" fill="#f59f00"/><path d="M565 110 l-14 6" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>'
    # Malay breeze swirls on left
    for by in (104, 118):
        b += f'<path d="M35 {by} q35 -10 70 0 t50 -4" stroke="#0ea5e9" stroke-width="2.5" fill="none" stroke-dasharray="6 4" stroke-linecap="round"/>'
    # Top badges
    b += pill(145, 28, 'हिमालय व सिंधु', fg='#1558b0', stroke='#1558b0', bg='#eef5ff', size=13)
    b += pill(360, 22, 'मातृभूमि · भारत', fg='#1f7a3a', stroke='#1f7a3a', bg='#eefaf0', size=14)
    b += pill(580, 28, 'धर्म · कर्म · बुद्धभूमि', fg='#b85c00', stroke='#b85c00', bg='#fff6e8', size=13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Poetic Geography Diagram
    defs1 = (
        lgrad('mal_ch1_geo_bg', '#f0fdf4', '#dcfce7')
        + lgrad('mal_ch1_geo_mtn', '#64748b', '#475569')
        + lgrad('mal_ch1_geo_sea', '#38bdf8', '#0284c7')
    )
    b1 = '<rect x="8" y="8" width="644" height="244" rx="16" fill="url(#mal_ch1_geo_bg)" stroke="#16a34a" stroke-width="2.2"/>'
    # Mountain & Waterfall
    b1 += '<polygon points="60,185 135,58 210,185" fill="url(#mal_ch1_geo_mtn)" stroke="#1e293b" stroke-width="2"/>'
    b1 += '<polygon points="108,104 135,58 162,104 148,98 135,108 122,98" fill="#ffffff"/>'
    b1 += '<path d="M150 118 q10 30 6 65" stroke="#38bdf8" stroke-width="7" fill="none" stroke-linecap="round"/>'
    # Three rivers (Triveni)
    b1 += '<path d="M235 95 Q295 135 335 155" stroke="#0284c7" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b1 += '<path d="M325 85 Q332 125 335 155" stroke="#38bdf8" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b1 += '<path d="M415 95 Q365 135 335 155" stroke="#0ea5e9" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b1 += '<path d="M335 155 Q340 185 335 208" stroke="#0369a1" stroke-width="9" fill="none" stroke-linecap="round"/>'
    # Orchard & Breeze on right
    b1 += '<path d="M535 186 v-38" stroke="#78350f" stroke-width="9" stroke-linecap="round"/>'
    b1 += '<circle cx="535" cy="128" r="32" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
    b1 += '<path d="M455 68 q32 -12 64 0 t46 -4" stroke="#0284c7" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    # Ocean bar at bottom
    b1 += '<rect x="28" y="205" width="604" height="32" rx="10" fill="url(#mal_ch1_geo_sea)"/>'
    b1 += '<text x="330" y="226" font-size="14" font-weight="700" fill="#ffffff" text-anchor="middle">सिंधु (समुद्र) — भारत के चरणों में झुककर झूमता हुआ</text>'
    # Leaders & Pills
    b1 += leader(135, 58, 128, 34, '#1558b0')
    b1 += pill(128, 34, 'हिमालय (आकाश चूमता)', fg='#1558b0', stroke='#1558b0', size=12)
    b1 += leader(155, 148, 128, 178, '#0284c7')
    b1 += pill(128, 178, 'पहाड़ियों से झरने', fg='#0369a1', stroke='#0284c7', size=12)
    b1 += leader(335, 140, 335, 42, '#1f7a3a')
    b1 += pill(335, 42, 'गंगा · यमुना · त्रिवेणी', fg='#1f7a3a', stroke='#1f7a3a', size=13)
    b1 += leader(535, 118, 535, 38, '#b85c00')
    b1 += pill(535, 38, 'अमराइयाँ, कोयल व मलय पवन', fg='#b85c00', stroke='#b85c00', size=12)
    save('bharat_prakriti_map', 660, 260, b1, defs1)

    # 2. Values & Cultural Icons Diagram
    defs2 = lgrad('mal_ch1_val_bg', '#fff7ed', '#ffedd5')
    b2 = '<rect x="8" y="8" width="644" height="224" rx="16" fill="url(#mal_ch1_val_bg)" stroke="#ea580c" stroke-width="2.2"/>'
    # Center Emblem
    b2 += '<circle cx="330" cy="118" r="56" fill="#ffffff" stroke="#b85c00" stroke-width="3"/>'
    b2 += '<text x="330" y="106" font-size="15" font-weight="700" fill="#b85c00" text-anchor="middle">मातृभूमि</text>'
    b2 += '<text x="330" y="126" font-size="13" font-weight="700" fill="#1f7a3a" text-anchor="middle">जन्मभूमि</text>'
    b2 += '<text x="330" y="144" font-size="11" font-weight="500" fill="#475569" text-anchor="middle">पुण्य व स्वर्णभूमि</text>'
    nodes = [
        (145, 58, 'धर्मभूमि', 'सदाचार और जीवन मूल्य', '#1f7a3a', '#eefaf0', 278, 98),
        (515, 58, 'कर्मभूमि', 'परिश्रम और कर्तव्य', '#1558b0', '#eef5ff', 382, 98),
        (145, 178, 'युद्धभूमि', 'वीरता और साहस', '#b4232c', '#fff1f1', 278, 138),
        (515, 178, 'बुद्धभूमि', 'करुणा, दया और ज्ञान', '#6b3fa0', '#f6f0ff', 382, 138),
    ]
    for nx, ny, ttl, sub, col, bg, lx, ly in nodes:
        b2 += f'<line x1="{nx}" y1="{ny}" x2="{lx}" y2="{ly}" stroke="{col}" stroke-width="2.5" stroke-dasharray="5 3"/>'
        b2 += f'<rect x="{nx-105}" y="{ny-30}" width="210" height="60" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{nx}" y="{ny-4}" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{ttl}</text>'
        b2 += f'<text x="{nx}" y="{ny+18}" font-size="12" font-weight="500" fill="#1d2330" text-anchor="middle">{sub}</text>'
    save('bhumi_values_chakra', 660, 240, b2, defs2)

    # 3. 4 Cards for कविता की विशेषताएँ (300x155)
    card_specs = [
        ('card_laya', '#eef5ff', '#1558b0', 'यमुना  →  यमुन', 'काव्यात्मक प्रवाह व संगीतात्मकता'),
        ('card_tuk', '#f6f0ff', '#6b3fa0', 'पुकारती - सँवारती', 'बढ़ाया - दिखाया (समान ध्वनि)'),
        ('card_dohrav', '#fff1f1', '#b4232c', 'वह मातृभूमि मेरी', 'वह जन्मभूमि मेरी (प्रेम का दोहराव)'),
        ('card_chitra', '#eefaf0', '#1f7a3a', 'हिमालय · सिंधु', 'प्रकृति के सजीव कल्पना-चित्र'),
    ]
    for cname, bg, col, head, sub in card_specs:
        cb = f'<rect x="6" y="6" width="288" height="148" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        if cname == 'card_laya':
            cb += '<path d="M35 88 Q90 60 150 88 T265 88" stroke="#38bdf8" stroke-width="5" fill="none" stroke-linecap="round"/>'
            cb += '<path d="M35 104 Q90 76 150 104 T265 104" stroke="#1558b0" stroke-width="3" fill="none" stroke-linecap="round"/>'
        elif cname == 'card_tuk':
            cb += '<rect x="30" y="68" width="102" height="34" rx="17" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
            cb += '<rect x="168" y="68" width="102" height="34" rx="17" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
            cb += '<path d="M132 85 H168" stroke="#6b3fa0" stroke-width="3" stroke-dasharray="4 3"/>'
            cb += '<text x="81" y="90" font-size="13" font-weight="700" fill="#6b3fa0" text-anchor="middle">तुक 1</text>'
            cb += '<text x="219" y="90" font-size="13" font-weight="700" fill="#6b3fa0" text-anchor="middle">तुक 2</text>'
        elif cname == 'card_dohrav':
            cb += '<path d="M95 88 c-14 -16 -36 -8 -36 10 c0 18 36 32 36 32 c0 0 36 -14 36 -32 c0 -18 -22 -26 -36 -10Z" fill="#ef4444" opacity="0.85"/>'
            cb += '<path d="M150 96 q30 -24 60 0" stroke="#b4232c" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            cb += '<polygon points="210,96 200,88 202,102" fill="#b4232c"/>'
            cb += '<path d="M210 112 q-30 24 -60 0" stroke="#b4232c" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            cb += '<polygon points="150,112 160,120 158,106" fill="#b4232c"/>'
        else:
            cb += '<polygon points="48,125 96,65 144,125" fill="#64748b"/><polygon points="82,83 96,65 110,83" fill="#ffffff"/>'
            cb += '<path d="M160 118 q35 -12 70 0 q20 6 35 0" stroke="#0284c7" stroke-width="6" fill="none" stroke-linecap="round"/>'
        cb += f'<rect x="22" y="18" width="256" height="34" rx="17" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        cb += f'<text x="150" y="40" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{head}</text>'
        cb += f'<text x="150" y="142" font-size="12" font-weight="700" fill="#1e293b" text-anchor="middle">{sub}</text>'
        save(cname, 300, 160, cb, '')

    # 4. Vande Mataram & Pushp ki Abhilasha comparison diagram
    defs4 = lgrad('mal_ch1_vm_bg', '#fffbeb', '#fef3c7')
    b4 = '<rect x="8" y="8" width="644" height="194" rx="16" fill="url(#mal_ch1_vm_bg)" stroke="#b85c00" stroke-width="2.2"/>'
    b4 += '<rect x="24" y="26" width="292" height="158" rx="14" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2.2"/>'
    b4 += '<text x="170" y="54" font-size="16" font-weight="700" fill="#1f7a3a" text-anchor="middle">वंदे मातरम् (बंकिम चन्द्र)</text>'
    b4 += '<text x="170" y="84" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">सुजलाम् = जल से भरपूर</text>'
    b4 += '<text x="170" y="108" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">सुफलाम् = फलों से समृद्ध</text>'
    b4 += '<text x="170" y="132" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">शस्यश्यामलाम् = हरी-भरी फसलों से युक्त</text>'
    b4 += '<text x="170" y="156" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">सुखदाम् = सुख देने वाली</text>'
    b4 += '<rect x="344" y="26" width="292" height="158" rx="14" fill="#fff1f1" stroke="#b4232c" stroke-width="2.2"/>'
    b4 += '<text x="490" y="54" font-size="16" font-weight="700" fill="#b4232c" text-anchor="middle">पुष्प की अभिलाषा (चतुर्वेदी)</text>'
    # Flower & path inside right box
    for a in range(0, 360, 60):
        b4 += f'<ellipse cx="490" cy="86" rx="8" ry="15" fill="#fb7185" stroke="#be123c" transform="rotate({a} 490 100)"/>'
    b4 += '<circle cx="490" cy="100" r="9" fill="#facc15"/>'
    b4 += '<text x="490" y="144" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">वीरों के बलिदान पथ पर बिखरना</text>'
    b4 += '<text x="490" y="166" font-size="12" font-weight="500" fill="#475569" text-anchor="middle">निजी सुख व यश से बढ़कर देशसेवा</text>'
    save('vandemataram_pushp', 660, 210, b4, defs4)


def build_icons() -> None:
    # Nature icons
    save('himalaya', 120, 120,
         shadow() + '<polygon points="14,98 48,34 82,98" fill="url(#mal_ch1_h1)" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="44,98 76,26 108,98" fill="url(#mal_ch1_h2)" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="62,52 76,26 90,52 82,48 76,55 70,48" fill="#ffffff"/>'
         '<polygon points="36,56 48,34 60,56 54,52 48,58 42,52" fill="#ffffff"/>',
         lgrad('mal_ch1_h1', '#94a3b8', '#475569') + lgrad('mal_ch1_h2', '#64748b', '#334155'))

    save('triveni', 120, 120,
         shadow() + '<rect x="14" y="16" width="92" height="84" rx="16" fill="#ecfdf5" stroke="#16a34a" stroke-width="2.5"/>'
         '<path d="M28 24 Q48 56 60 66" stroke="#38bdf8" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<path d="M60 22 V66" stroke="#0284c7" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<path d="M92 24 Q72 56 60 66" stroke="#0ea5e9" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<path d="M60 66 V94" stroke="#0369a1" stroke-width="11" fill="none" stroke-linecap="round"/>')

    save('waterfall', 120, 120,
         shadow() + '<path d="M18 96 L38 24 H64 L48 96Z" fill="#78716c" stroke="#44403c" stroke-width="2.5"/>'
         '<path d="M46 28 Q74 32 76 92" stroke="#38bdf8" stroke-width="16" fill="none" stroke-linecap="round"/>'
         '<path d="M48 34 Q70 38 72 90" stroke="#e0f2fe" stroke-width="5" fill="none" stroke-dasharray="8 6" stroke-linecap="round"/>'
         '<ellipse cx="72" cy="96" rx="28" ry="8" fill="#0284c7"/>')

    save('koel', 120, 120,
         shadow() + '<path d="M18 84 Q56 68 102 74" stroke="#78350f" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="56" cy="54" rx="22" ry="14" transform="rotate(-18 56 54)" fill="url(#mal_ch1_ko)" stroke="#0f172a" stroke-width="2.5"/>'
         '<circle cx="76" cy="40" r="11" fill="#1e293b"/><circle cx="80" cy="38" r="2.5" fill="#ef4444"/>'
         '<polygon points="87,38 99,42 87,45" fill="#f59f00"/>'
         '<path d="M36 62 L18 76 L26 82 L44 66Z" fill="#0f172a"/>',
         lgrad('mal_ch1_ko', '#334155', '#0f172a'))

    save('breeze', 120, 120,
         shadow() + '<path d="M16 42 Q46 28 74 42 T102 36" stroke="#0284c7" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M22 64 Q56 50 86 64 T106 58" stroke="#38bdf8" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M16 84 Q44 74 72 84" stroke="#22c55e" stroke-width="4" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="88" cy="82" rx="10" ry="5" transform="rotate(-25 88 82)" fill="#4ade80" stroke="#15803d" stroke-width="2"/>')

    # Cultural icons
    save('ram_bow', 120, 120,
         shadow() + '<path d="M40 18 Q88 60 40 102" stroke="#b45309" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<line x1="40" y1="18" x2="40" y2="102" stroke="#475569" stroke-width="2"/>'
         '<line x1="22" y1="60" x2="98" y2="60" stroke="#dc2626" stroke-width="3.5"/>'
         '<polygon points="104,60 92,53 92,67" fill="#dc2626"/>')

    save('bansuri_icon', 120, 120,
         shadow() + '<rect x="14" y="54" width="92" height="14" rx="7" transform="rotate(-20 60 60)" fill="url(#mal_ch1_ban)" stroke="#78350f" stroke-width="2.5"/>'
         + ''.join(f'<circle cx="{42+i*12}" cy="{64-i*4.4}" r="2.5" fill="#451a03"/>' for i in range(5))
         + '<path d="M72 28 Q84 18 96 30" stroke="#38bdf8" stroke-width="3" fill="none" stroke-linecap="round"/>',
         lgrad('mal_ch1_ban', '#fde047', '#ca8a04'))

    save('gita_book', 120, 120,
         shadow() + '<rect x="24" y="24" width="72" height="76" rx="10" fill="url(#mal_ch1_gt)" stroke="#9a3412" stroke-width="2.5"/>'
         '<rect x="34" y="34" width="52" height="56" rx="6" fill="#fffbeb"/>'
         '<text x="60" y="68" font-size="18" font-weight="700" fill="#b45309" text-anchor="middle">गीता</text>',
         lgrad('mal_ch1_gt', '#fb923c', '#ea580c'))

    save('buddha_lotus', 120, 120,
         shadow() + '<ellipse cx="60" cy="86" rx="34" ry="12" fill="#f472b6" stroke="#be185d" stroke-width="2"/>'
         '<path d="M36 82 Q44 50 60 44 Q76 50 84 82Z" fill="#fbcfe8" stroke="#be185d" stroke-width="2"/>'
         '<circle cx="60" cy="40" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2"/>'
         '<circle cx="60" cy="40" r="8" fill="#f59e0b"/>')

    # 8 Wind Instruments (वंशी-से)
    save('algoja', 120, 120,
         shadow() + '<rect x="24" y="22" width="14" height="76" rx="5" transform="rotate(-15 31 60)" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="74" y="22" width="14" height="76" rx="5" transform="rotate(15 81 60)" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         + ''.join(f'<circle cx="{28+i*2.5}" cy="{44+i*10}" r="2.2" fill="#451a03"/>' for i in range(4))
         + ''.join(f'<circle cx="{84-i*2.5}" cy="{44+i*10}" r="2.2" fill="#451a03"/>' for i in range(4)))

    save('been', 120, 120,
         shadow() + '<ellipse cx="60" cy="48" rx="22" ry="18" fill="url(#mal_ch1_bn)" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="54" y="16" width="12" height="16" rx="4" fill="#92400e"/>'
         '<rect x="46" y="64" width="10" height="36" rx="3" fill="#ca8a04" stroke="#78350f" stroke-width="2"/>'
         '<rect x="64" y="64" width="10" height="36" rx="3" fill="#ca8a04" stroke="#78350f" stroke-width="2"/>',
         rgrad('mal_ch1_bn', '#fbbf24', '#b45309'))

    save('bansuri', 120, 120,
         shadow() + '<rect x="12" y="54" width="96" height="12" rx="6" transform="rotate(-24 60 60)" fill="#eab308" stroke="#854d0e" stroke-width="2.5"/>'
         + ''.join(f'<circle cx="{38+i*11}" cy="{67-i*4.8}" r="2.4" fill="#422006"/>' for i in range(5))
         + '<path d="M22 72 l4 8 M96 38 l4 8" stroke="#dc2626" stroke-width="3"/>')

    save('singi', 120, 120,
         shadow() + '<path d="M24 84 Q42 30 96 32 Q72 52 52 88Z" fill="url(#mal_ch1_sg)" stroke="#3f3f46" stroke-width="2.5"/>'
         '<circle cx="94" cy="34" r="6" fill="#d97706" stroke="#78350f" stroke-width="2"/>',
         lgrad('mal_ch1_sg', '#52525b', '#18181b'))

    save('shehnai', 120, 120,
         shadow() + '<polygon points="24,84 82,36 90,44 32,92" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
         '<polygon points="80,34 102,22 106,54 88,46" fill="#facc15" stroke="#a16207" stroke-width="2.5"/>'
         '<circle cx="24" cy="90" r="5" fill="#e5e7eb" stroke="#475569" stroke-width="1.5"/>')

    save('nadaswaram', 120, 120,
         shadow() + '<polygon points="22,86 78,34 86,42 30,94" fill="#9a3412" stroke="#431407" stroke-width="2"/>'
         '<polygon points="76,32 104,18 106,56 84,44" fill="#eab308" stroke="#854d0e" stroke-width="2.5"/>'
         '<path d="M36 86 q10 14 20 8" stroke="#ef4444" stroke-width="3" fill="none"/>')

    save('bhankora', 120, 120,
         shadow() + '<polygon points="56,18 64,18 76,94 44,94" fill="url(#mal_ch1_bk)" stroke="#92400e" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="94" rx="18" ry="6" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>',
         lgrad('mal_ch1_bk', '#fde047', '#d97706'))

    save('shankh', 120, 120,
         shadow() + '<path d="M22 64 Q36 32 76 34 Q102 42 98 66 Q92 92 52 88 Q26 84 22 64Z" fill="url(#mal_ch1_sh)" stroke="#94a3b8" stroke-width="2.5"/>'
         '<path d="M46 42 Q64 56 48 82 M66 38 Q80 56 68 84" stroke="#cbd5e1" stroke-width="2.5" fill="none"/>',
         rgrad('mal_ch1_sh', '#ffffff', '#e2e8f0'))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
