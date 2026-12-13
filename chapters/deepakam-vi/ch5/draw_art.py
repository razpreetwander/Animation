#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 5 (Sankhyaganana Nanu Sarala)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch5_bg', '#fefce8', '#e0f2fe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch5_bg)"/>'
    b += '<rect x="135" y="16" width="450" height="32" rx="16" fill="#ffffff" stroke="#d97706" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">संख्यागणना ननु सरला — १ से ५० तक संस्कृत गिनती व लिङ्ग नियम</text>'
    cards = [
        (36, '१ से ४ में लिङ्ग-भेद', 'एकः / एका / एकम्\nत्रयः / तिस्रः / त्रीणि', '#ea580c', '#ffedd5'),
        (256, '५ से १९ तक समान रूप', 'पञ्च · दश · एकादश\nनवदश / एकोनविंशतिः', '#2563eb', '#dbeafe'),
        (476, '२० से ५० के दसक', 'विंशतिः (२०) · त्रिंशत् (३०)\nचत्वारिंशत् (४०) · पञ्चाशत् (५०)', '#15803d', '#dcfce7'),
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
    steps = [
        (95, '१०', 'दश', '#ea580c'),
        (250, '२०', 'विंशतिः', '#2563eb'),
        (405, '३०', 'त्रिंशत्', '#7c3aed'),
        (560, '५०', 'पञ्चाशत्', '#15803d'),
    ]
    for cx, num, wrd, col in steps:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="80" font-size="30" font-weight="700" fill="{col}" text-anchor="middle">{num}</text>'
        b2 += f'<text x="{cx}" y="124" font-size="14" font-weight="700" fill="#1e293b" text-anchor="middle">{wrd}</text>'
    save('number_milestones', 660, 186, b2, '')

    for fn, txt, col, bg in [('num_one', '१', '#ea580c', '#ffedd5'), ('num_ten', '१०', '#2563eb', '#dbeafe'), ('num_fifty', '५०', '#15803d', '#dcfce7'), ('counting_song', 'गीत', '#7c3aed', '#f3e8ff')]:
        save(fn, 120, 120,
             f'<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
             f'<rect x="24" y="24" width="72" height="72" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
             f'<text x="60" y="68" font-size="28" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>', '')


if __name__ == '__main__':
    build()
