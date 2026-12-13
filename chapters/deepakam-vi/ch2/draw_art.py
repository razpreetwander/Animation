#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 2 (Samyukta-Vyanjanani)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch2_bg', '#f5f3ff', '#fef3c7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch2_bg)"/>'
    b += '<rect x="135" y="16" width="450" height="32" rx="16" fill="#ffffff" stroke="#6d28d9" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#6d28d9" text-anchor="middle">संयुक्त-व्यञ्जनानि: अक्षरों का मेल · वर्ण-वियोग व वर्ण-संयोग</text>'
    cards = [
        (36, 'चार प्रसिद्ध संयुक्ताक्षर', 'क्+ष्+अ = क्ष · त्+र्+अ = त्र\nज्+ञ्+अ = ज्ञ · श्+र्+अ = श्र', '#6d28d9', '#f3e8ff'),
        (256, 'वर्ण-वियोग (खोलना)', 'शब्द को मूल व्यञ्जन व स्वर\nध्वनियों में अलग करना', '#ea580c', '#ffedd5'),
        (476, 'वर्ण-संयोग (जोड़ना)', 'व्यञ्जन + स्वर मिलाकर\nपूर्ण शुद्ध शब्द बनाना', '#15803d', '#dcfce7'),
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
    combos = [
        (95, 'क्ष', 'क् + ष् + अ', '#6d28d9'),
        (250, 'त्र', 'त् + र् + अ', '#2563eb'),
        (405, 'ज्ञ', 'ज् + ञ् + अ', '#ea580c'),
        (560, 'श्र', 'श् + र् + अ', '#15803d'),
    ]
    for cx, sym, eq, col in combos:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="84" font-size="34" font-weight="700" fill="{col}" text-anchor="middle">{sym}</text>'
        b2 += f'<text x="{cx}" y="128" font-size="12" font-weight="600" fill="#1e293b" text-anchor="middle">{eq}</text>'
    save('conjunct_blocks', 660, 186, b2, '')

    save('ksha_tile', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#f3e8ff" stroke="#6d28d9" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="34" font-weight="700" fill="#5b21b6" text-anchor="middle">क्ष</text>', '')
    save('tra_tile', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="34" font-weight="700" fill="#1e40af" text-anchor="middle">त्र</text>', '')
    save('jnya_tile', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#ffedd5" stroke="#ea580c" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="34" font-weight="700" fill="#9a3412" text-anchor="middle">ज्ञ</text>', '')
    save('viyoga_link', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="42" cy="58" r="18" fill="#4ade80" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="78" cy="58" r="18" fill="#60a5fa" stroke="#1d4ed8" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
