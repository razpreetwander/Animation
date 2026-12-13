#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 15 (Madhavasya Priyam Angam)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch15_bg', '#fff7ed', '#f5f3ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch15_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#5b21b6" text-anchor="middle">माधवस्य प्रियम् अङ्गम्: शरीराङ्ग · तृतीया विभक्तिः (केन / काभ्याम् / कैः)</text>'
    cards = [
        (36, 'शरीर के प्रमुख अङ्ग', 'नेत्रम् · कर्णः · नासिका\nहस्तः · मुखम् · पादः', '#ea580c', '#ffedd5'),
        (256, 'तृतीया विभक्ति (साधन)', 'नेत्राभ्यां पश्यामि\nकर्णाभ्यां शृणोमि · हस्तेन लिखामि', '#2563eb', '#dbeafe'),
        (476, 'माधव की मुख्य शिक्षा', 'हर अङ्ग अपने कार्य में अमूल्य है\nमधुराष्टकम् व स्वस्थ शरीर', '#15803d', '#dcfce7'),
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
    organs = [
        (95, 'नेत्राभ्याम्', 'पश्यामि (देखता हूँ)', '#2563eb'),
        (250, 'कर्णाभ्याम्', 'शृणोमि (सुनता हूँ)', '#7c3aed'),
        (405, 'नासिकया', 'जिघ्रामि (सूँघता हूँ)', '#ea580c'),
        (560, 'पादाभ्याम्', 'चलामि (चलता हूँ)', '#15803d'),
    ]
    for cx, org, act, col in organs:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="72" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{org}</text>'
        b2 += f'<text x="{cx}" y="116" font-size="10.8" fill="#1e293b" text-anchor="middle">{act}</text>'
    save('organs_tritiya', 660, 186, b2, '')

    save('eye_icon', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M18 58 Q60 28 102 58 Q60 88 18 58 Z" fill="#ffffff" stroke="#2563eb" stroke-width="3"/>'
         '<circle cx="60" cy="58" r="14" fill="#1d4ed8"/><circle cx="60" cy="58" r="6" fill="#0f172a"/>', '')
    save('ear_icon', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M44 40 c18 -14 38 4 30 28 c-6 18 -20 12 -20 26 c0 8 -14 4 -14 -8" fill="#fed7aa" stroke="#9a3412" stroke-width="3.5" stroke-linecap="round"/>', '')
    save('hand_icon', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="42" y="54" width="36" height="36" rx="10" fill="#fed7aa" stroke="#b45309" stroke-width="2.5"/>'
         '<line x1="46" y1="54" x2="46" y2="30" stroke="#fed7aa" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="56" y1="54" x2="56" y2="24" stroke="#fed7aa" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="66" y1="54" x2="66" y2="28" stroke="#fed7aa" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="76" y1="54" x2="76" y2="36" stroke="#fed7aa" stroke-width="7" stroke-linecap="round"/>', '')
    save('foot_icon', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M42 26 V70 L28 84 H86 C92 84 94 74 84 68 L62 60 V26 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
