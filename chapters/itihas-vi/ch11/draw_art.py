#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 11 (Imartein, Chitra tatha Kitabein)."""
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
        lg('ih_ch11_bg', '#fff7ed', '#ecfeff', 1, 1)
        + lg('ih_ch11_c1', '#ffffff', '#ffedd5', 0, 1)
        + lg('ih_ch11_c2', '#ffffff', '#e0e7ff', 0, 1)
        + lg('ih_ch11_c3', '#ffffff', '#d1fae5', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch11_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">प्राचीन भारत की कला व विज्ञान: लौह स्तंभ · स्तूप व मंदिर · साहित्य · आयुर्वेद</text>'
    cards = [
        (36, 'लौह स्तंभ व स्तूप', 'महरौली (7.2 मी., 3+ टन)\nसाँची स्तूप · गर्भगृह व शिखर', 'ih_ch11_c1', '#ea580c'),
        (256, 'महाकाव्य व पुराण', 'सिलप्पदिकारम (इलांगो)\nव्यास (महाभारत) · वाल्मीकि (रामायण)', 'ih_ch11_c2', '#4f46e5'),
        (476, 'विज्ञान, शून्य व आयुर्वेद', 'आर्यभट्ट (धुरी व ग्रहण) · शून्य\nचरक संहिता व सुश्रुत (शल्य चिकित्सा)', 'ih_ch11_c3', '#059669'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="200" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # Stupa schematic on left
    b2 += '<path d="M88 158 a82 76 0 0 1 164 0Z" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
    b2 += '<rect x="150" y="128" width="40" height="24" rx="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.8"/>'
    b2 += '<rect x="70" y="158" width="200" height="14" rx="4" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b2 += '<text x="170" y="34" font-size="13.5" font-weight="700" fill="#92400e" text-anchor="middle">स्तूप के प्रमुख भाग</text>'
    b2 += '<text x="170" y="144" font-size="10.5" font-weight="700" fill="#ffffff" text-anchor="middle">धातु-मंजूषा</text>'
    b2 += '<text x="170" y="186" font-size="11" fill="#1e293b" text-anchor="middle">प्रदक्षिणा पथ (वृताकार) व वेदिका (रेलिंग)</text>'
    # Temple parts on right
    b2 += '<rect x="350" y="20" width="290" height="160" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>'
    b2 += '<text x="495" y="48" font-size="13.5" font-weight="700" fill="#1e40af" text-anchor="middle">आरंभिक हिन्दू मंदिर के भाग</text>'
    b2 += '<text x="495" y="82" font-size="11.5" fill="#1e293b" text-anchor="middle">1. गर्भगृह: मुख्य देवी/देवता की मूर्ति</text>'
    b2 += '<text x="495" y="110" font-size="11.5" fill="#1e293b" text-anchor="middle">2. शिखर: गर्भगृह के ऊपर ऊँचा निर्माण</text>'
    b2 += '<text x="495" y="138" font-size="11.5" fill="#1e293b" text-anchor="middle">3. मंडप: सभागार (जहाँ लोग इकट्ठा होते)</text>'
    b2 += '<text x="495" y="164" font-size="10.5" fill="#475569" text-anchor="middle">उदाहरण: भीतरगाँव · महाबलीपुरम · ऐहोल</text>'
    save('stupa_temple_parts', 660, 200, b2, '')

    b3 = '<rect width="660" height="186" rx="12" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    cols = [
        (114, 'साहित्य व पुराण', 'इलांगो: सिलप्पदिकारम\nव्यास: महाभारत · वाल्मीकि: रामायण', '#4f46e5', '#eef2ff'),
        (330, 'खगोल, गणित व शून्य', 'आर्यभट्ट: आर्यभट्टीयम\nपृथ्वी धुरी पर घूमे · शून्य चिन्ह', '#0284c7', '#e0f2fe'),
        (546, 'आयुर्वेद चिकित्सा', 'चरक: चरकसंहिता (औषधि)\nसुश्रुत: सुश्रुतसंहिता (शल्य)', '#15803d', '#ffffff'),
    ]
    for cx, t, sub, col, bg in cols:
        b3 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b3 += f'<text x="{cx}" y="60" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b3 += f'<text x="{cx}" y="96" font-size="10.8" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b3 += f'<text x="{cx}" y="122" font-size="10.8" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('science_books', 660, 186, b3, '')

    save('iron_pillar', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<rect x="51" y="22" width="18" height="78" rx="4" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
         '<rect x="44" y="18" width="32" height="10" rx="3" fill="#64748b" stroke="#1e293b" stroke-width="2"/>'
         '<rect x="42" y="96" width="36" height="10" rx="3" fill="#334155"/>', '')
    save('shikhara_temple', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="36,64 60,20 84,64" fill="#ea580c" stroke="#9a3412" stroke-width="2.5"/>'
         '<rect x="30" y="64" width="60" height="36" rx="4" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         '<rect x="50" y="76" width="20" height="24" rx="10" fill="#7c2d12"/>', '')
    save('aryabhata_globe', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<path d="M44 48 q16 -8 28 8 q-12 16 -24 10 Z" fill="#22c55e"/>'
         '<line x1="32" y1="88" x2="88" y2="24" stroke="#b45309" stroke-width="2.5" stroke-dasharray="4 3"/>', '')


if __name__ == '__main__':
    build()
