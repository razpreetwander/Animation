#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 2 (Vividhata evam Bhedbhav)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 175, fg: str = '#1e293b', stroke: str = '#7c3aed', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    defs = lg('samajik_ch2_hero_bg', '#f3e8ff', '#dbeafe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch2_hero_bg)"/>'
    # Scale showing Equality in Constitution
    b += '<line x1="360" y1="44" x2="360" y2="184" stroke="#334155" stroke-width="6"/>'
    b += '<rect x="310" y="180" width="100" height="12" rx="6" fill="#475569"/>'
    b += '<line x1="250" y1="68" x2="470" y2="68" stroke="#16a34a" stroke-width="5"/>'
    for px in (250, 470):
        b += f'<path d="M{px-30} 118 q30 22 60 0z" fill="#86efac" stroke="#15803d" stroke-width="2"/>'
        b += f'<line x1="{px}" y1="68" x2="{px-26}" y2="118" stroke="#64748b" stroke-width="2"/>'
        b += f'<line x1="{px}" y1="68" x2="{px+26}" y2="118" stroke="#64748b" stroke-width="2"/>'
    b += pill(145, 52, 'पूर्वाग्रह -> रूढ़िबद्ध धारणा', 195, '#dc2626', '#dc2626')
    b += pill(145, 162, 'दोहरा भेदभाव व जाति व्यवस्था', 200, '#7c3aed', '#7c3aed')
    b += pill(575, 52, '1947: संविधान में समानता', 190, '#15803d', '#16a34a')
    b += pill(575, 162, 'दलित वर्ग · समान अधिकार', 185, '#1d4ed8', '#2563eb')
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="184" rx="14" fill="#faf5ff" stroke="#d8b4fe" stroke-width="2"/>'
    steps = [
        (120, '1. पूर्वाग्रह', 'तथ्य जांचे बिना नकारात्मक राय', '#b45309', '#fff7ed'),
        (340, '2. रूढ़िबद्ध धारणा', 'सभी को एक ही छवि/खांचे में जड़ना', '#7c3aed', '#f3e8ff'),
        (560, '3. भेदभाव', 'इसी आधार पर असमान व्यवहार करना', '#dc2626', '#fef2f2'),
    ]
    for i, (cx, hd, sub, col, bg) in enumerate(steps):
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="122" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="76" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx + 98}" y1="98" x2="{cx + 122}" y2="98" stroke="#64748b" stroke-width="3"/>'
    save('prejudice_chain', 680, 200, b2, '')

    save('stereotype_box', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="30" width="68" height="68" rx="8" fill="#f3e8ff" stroke="#7c3aed" stroke-width="3"/>'
         '<circle cx="60" cy="56" r="14" fill="#7c3aed"/>', '')
    save('equality_law', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="24" width="64" height="76" rx="8" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<line x1="40" y1="48" x2="80" y2="48" stroke="#15803d" stroke-width="4"/><line x1="40" y1="64" x2="80" y2="64" stroke="#15803d" stroke-width="4"/>', '')


if __name__ == '__main__':
    build()
