#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 11 (Yah Janati Sah Panditah)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch11_bg', '#f5f3ff', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch11_bg)"/>'
    b += '<rect x="135" y="16" width="450" height="32" rx="16" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#6d28d9" text-anchor="middle">पञ्च प्रहेलिकाः (पहेलियाँ) · षष्ठी विभक्तिः (कस्य? — का/के/की)</text>'
    cards = [
        (36, 'रोचक प्रहेलिकाएँ', 'कस्तूरी · तक्रम् · नारिकेलम्\nसीमन्तिनी · शीतलवाहिनी गङ्गा', '#7c3aed', '#f3e8ff'),
        (256, 'षष्ठी विभक्ति (सम्बन्ध)', 'रामस्य · रामायणम् · बालिकायाः\nफलस्य · वृक्षयोः · वृक्षाणाम्', '#2563eb', '#dbeafe'),
        (476, 'बुद्धि-चातुर्य ज्ञान', 'प्रश्नोत्तर से सूक्ष्म चिन्तन\nशब्दों का सृजनात्मक प्रयोग', '#15803d', '#dcfce7'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f5f3ff" stroke="#d8b4fe" stroke-width="2"/>'
    riddles = [
        (95, 'कस्तूरी', 'मृग से उत्पन्न · सिंह को मारे', '#7c3aed'),
        (250, 'तक्रम्', 'भोजन के अन्त में छाछ', '#ea580c'),
        (405, 'नारिकेलम्', 'पेड़ के सिरे पर · तीन नेत्र', '#15803d'),
        (560, 'गङ्गा', 'काशी में शीतल बहती नदी', '#0284c7'),
    ]
    for cx, t, sub, col in riddles:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="72" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="116" font-size="10.2" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('riddle_answers', 660, 186, b2, '')

    save('riddle_scroll', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="24" width="64" height="72" rx="8" fill="#f3e8ff" stroke="#7c3aed" stroke-width="2.5"/>'
         '<text x="60" y="68" font-size="32" font-weight="700" fill="#5b21b6" text-anchor="middle">?</text>', '')
    save('coconut_nut', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="28" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="52" cy="48" r="3.5" fill="#1e293b"/><circle cx="68" cy="48" r="3.5" fill="#1e293b"/><circle cx="60" cy="60" r="3.5" fill="#1e293b"/>', '')
    save('ganga_wave', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M20 50 Q40 36 60 50 T100 50 M20 72 Q40 58 60 72 T100 72" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>', '')
    save('shashthi_link', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="34" width="72" height="52" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>'
         '<text x="60" y="66" font-size="18" font-weight="700" fill="#1e40af" text-anchor="middle">-स्य</text>', '')


if __name__ == '__main__':
    build()
