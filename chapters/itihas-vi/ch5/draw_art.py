#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 5 (Rajya, Raja aur Ek Prachin Ganarajya)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = (
        lg('ih_ch5_bg', '#fff7ed', '#fef3c7', 1, 1)
        + lg('ih_ch5_c1', '#ffffff', '#ffedd5', 0, 1)
        + lg('ih_ch5_c2', '#ffffff', '#dcfce7', 0, 1)
        + lg('ih_ch5_c3', '#ffffff', '#ede9fe', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch5_bg)"/>'
    b += '<rect x="118" y="16" width="484" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">3,000 - 2,300 साल पहले: अश्वमेध यज्ञ · वर्ण · महाजनपद · मगध व वज्जि</text>'
    cards = [
        (36, 'अश्वमेध यज्ञ व जनपद', 'यज्ञ का स्वतंत्र घोड़ा\nजन से जनपद के राजा', 'ih_ch5_c1', '#ea580c'),
        (256, 'महाजनपद व कृषि', 'किलेबंदी · 1/6 फसल कर\nलोहे का फाल व धान रोपण', 'ih_ch5_c2', '#15803d'),
        (476, 'मगध व वज्जि संघ', 'बिम्बिसार, अजातशत्रु, पद्मनंद\nवैशाली गण/संघ व सिकन्दर', 'ih_ch5_c3', '#6d28d9'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    # Diagram 1: Ashvamedha & Tax flow
    b2 = '<rect width="660" height="186" rx="12" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    steps = [
        (114, '1. यज्ञ का घोड़ा', 'स्वतंत्र विचरण हेतु छोड़ा गया', '#d97706', '#ffffff'),
        (330, '2. रोकना या मानना', 'रोकने पर युद्ध · अन्यथा अधीनता', '#dc2626', '#fff1f2'),
        (546, '3. महायज्ञ व भेंट', 'पुरोहित संपन्न · राजा आमंत्रित', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(steps):
        b2 += f'<rect x="{cx-92}" y="30" width="184" height="126" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="68" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#b45309" stroke-width="3"/>'
    save('ashvamedha_flow', 660, 186, b2, '')

    # Diagram 2: Magadha vs Vajji
    b3 = '<rect width="660" height="196" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b3 += '<rect x="18" y="20" width="302" height="156" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>'
    b3 += '<text x="169" y="48" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">मगध (शक्तिशाली राजतंत्र)</text>'
    b3 += '<text x="169" y="80" font-size="11.5" fill="#1e293b" text-anchor="middle">• गंगा व सोन नदियाँ + जंगल के हाथी</text>'
    b3 += '<text x="169" y="106" font-size="11.5" fill="#1e293b" text-anchor="middle">• राजा: बिम्बिसार, अजातशत्रु, महापद्मनंद</text>'
    b3 += '<text x="169" y="132" font-size="11.5" fill="#1e293b" text-anchor="middle">• राजधानी: राजगृह → पाटलिपुत्र (पटना)</text>'
    b3 += '<rect x="340" y="20" width="302" height="156" rx="12" fill="#ede9fe" stroke="#6d28d9" stroke-width="2.2"/>'
    b3 += '<text x="491" y="48" font-size="14" font-weight="700" fill="#5b21b6" text-anchor="middle">वज्जि (प्राचीन गण / संघ)</text>'
    b3 += '<text x="491" y="80" font-size="11.5" fill="#1e293b" text-anchor="middle">• राजधानी: वैशाली (मगध के समीप)</text>'
    b3 += '<text x="491" y="106" font-size="11.5" fill="#1e293b" text-anchor="middle">• एक नहीं, कई शासक एक साथ शासन</text>'
    b3 += '<text x="491" y="132" font-size="11.5" fill="#1e293b" text-anchor="middle">• प्रत्येक व्यक्ति राजा कहलाता था</text>'
    save('magadha_vajji', 660, 196, b3, '')

    # Icons
    save('ashva_horse', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M32 82 L44 48 L68 30 L84 36 L78 52 L90 78 L82 96 L72 96 L72 78 L46 78 L42 96 L32 96 Z" fill="#f8fafc" stroke="#b45309" stroke-width="2.5" stroke-linejoin="round"/>'
         '<circle cx="75" cy="39" r="2.5" fill="#1e293b"/><path d="M62 34 L66 24 L74 32" fill="#f59e0b"/>', '')
    save('fort_wall', 120, 120,
         '<ellipse cx="60" cy="108" rx="36" ry="5" fill="#00000018"/>'
         '<path d="M22 96 V44 H36 V56 H52 V44 H68 V56 H84 V44 H98 V96 Z" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="50" y="68" width="20" height="28" rx="10" fill="#451a03"/>', '')
    save('paddy_rice', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M40 96 Q44 50 32 32 M60 96 Q60 44 60 24 M80 96 Q76 50 88 32" fill="none" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
         '<circle cx="32" cy="34" r="5" fill="#eab308"/><circle cx="60" cy="26" r="5" fill="#eab308"/><circle cx="88" cy="34" r="5" fill="#eab308"/>', '')
    save('war_elephant', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="30" y="42" width="52" height="38" rx="16" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<rect x="34" y="74" width="12" height="22" rx="3" fill="#64748b"/><rect x="64" y="74" width="12" height="22" rx="3" fill="#64748b"/>'
         '<path d="M80 54 Q96 58 92 78" fill="none" stroke="#64748b" stroke-width="7" stroke-linecap="round"/>'
         '<circle cx="74" cy="52" r="2.5" fill="#ffffff"/>', '')


if __name__ == '__main__':
    build()
