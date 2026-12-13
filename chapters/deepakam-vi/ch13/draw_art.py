#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 13 (Prithivyam Trini Ratnani)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch13_bg', '#fefce8', '#e0f2fe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch13_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">पृथिव्यां त्रीणि रत्नानि: जलम् · अन्नम् · सुभाषितम् (सुभाषितानि)</text>'
    cards = [
        (36, 'सच्चे तीन रत्न', 'जल, अन्न और सुभाषित\nउदारचरित: वसुधैव कुटुम्बकम्', '#0284c7', '#e0f2fe'),
        (256, 'उद्यम व सम्मान', 'उद्यमेन हि सिध्यन्ति कार्याणि\nवाक्पटुता और वृद्ध-सेवा', '#ea580c', '#ffedd5'),
        (476, 'विद्या व मातृभूमि', 'जननी जन्मभूमिश्च स्वर्गादपि गरीयसी\nपुस्तकस्था विद्या व अभ्यास', '#15803d', '#dcfce7'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    gems = [
        (114, 'जलम् (जल)', 'जीवन का प्रथम आधार', '#0284c7', '#e0f2fe'),
        (330, 'अन्नम् (अन्न)', 'शरीर पोषण व ऊर्जा', '#15803d', '#dcfce7'),
        (546, 'सुभाषितम्', 'सत्संग व मधुर ज्ञान-वचन', '#d97706', '#fef3c7'),
    ]
    for cx, t, sub, col, bg in gems:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="11.2" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('three_jewels', 660, 186, b2, '')

    save('water_gem', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<path d="M60 22 C86 58 88 86 60 94 C32 86 34 58 60 22 Z" fill="#38bdf8" stroke="#0284c7" stroke-width="2.5"/>', '')
    save('grain_bowl', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M24 58 H96 C92 86 76 94 60 94 C44 94 28 86 24 58 Z" fill="#f59e0b" stroke="#92400e" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="54" rx="28" ry="10" fill="#fde047"/>', '')
    save('wisdom_scroll', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="24" width="64" height="72" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<line x1="40" y1="48" x2="80" y2="48" stroke="#92400e" stroke-width="3"/><line x1="40" y1="64" x2="80" y2="64" stroke="#92400e" stroke-width="3"/>', '')
    save('world_family', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="32" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<path d="M40 46 q18 -10 34 8 q-12 20 -30 22 Z" fill="#22c55e"/>', '')


if __name__ == '__main__':
    build()
