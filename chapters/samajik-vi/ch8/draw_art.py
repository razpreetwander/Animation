#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 8 (Gramin Kshetra Me Aajivika)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 190, fg: str = '#1e293b', stroke: str = '#15803d', size: int = 11) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    defs = lg('samajik_ch8_hero_bg', '#dcfce7', '#fef3c7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch8_hero_bg)"/>'
    # Terraced hills (Nagaland stepped farming) on right
    for i in range(4):
        b += f'<path d="M{400+i*18} {190-i*26} H690 V{216-i*26} H{400+i*18} Z" fill="#{"22c55e" if i%2==0 else "4ade80"}" stroke="#15803d" stroke-width="1.5"/>'
    b += pill(175, 52, '40% ग्रामीण परिवार खेतिहर मजदूर (2/5)', 260, '#dc2626', '#dc2626')
    b += pill(175, 112, '80% छोटे किसान · 20% बड़े किसान', 240, '#b45309', '#d97706')
    b += pill(175, 172, 'मछली, महुआ, तेंदू पत्ते व डेयरी सहकारी', 255, '#1d4ed8', '#2563eb')
    b += pill(550, 44, 'नागालैंड (चिजामी): सीढ़ीनुमा खेती', 225, '#15803d', '#16a34a')
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    cols = [
        (118, 'खेती व मजदूरी', '40% खेतिहर मजदूर · 2/5 परिवार', '#15803d', '#dcfce7'),
        (340, 'अन्य ग्रामीण काम', 'तेंदू पत्ता, शहद, दूध व मछली', '#0284c7', '#e0f2fe'),
        (562, 'चिजामी (नागालैंड)', 'फेक जिला · चखेजंग सीढ़ीनुमा खेती', '#d97706', '#fef3c7'),
    ]
    for cx, hd, sub, col, bg in cols:
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="114" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="76" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="112" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('rural_livelihoods', 680, 190, b2, '')

    save('terrace_farm', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="20" y="76" width="80" height="20" rx="3" fill="#16a34a"/>'
         '<rect x="28" y="54" width="64" height="22" rx="3" fill="#22c55e"/>'
         '<rect x="38" y="34" width="44" height="20" rx="3" fill="#4ade80"/>', '')
    save('fishing_net', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="56" cy="56" rx="28" ry="18" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'
         '<polygon points="82,56 102,42 102,70" fill="#2563eb"/>', '')


if __name__ == '__main__':
    build()
