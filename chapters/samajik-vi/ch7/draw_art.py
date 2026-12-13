#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 7 (Nagar Prashasan)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('samajik_ch7_hero_bg', '#e0f2fe', '#f3e8ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch7_hero_bg)"/>'
    # City buildings skyline bottom
    for bx, bw, bh, c in ((90,46,96,'#60a5fa'),(146,56,124,'#3b82f6'),(214,48,88,'#818cf8'),(505,48,110,'#6366f1'),(565,54,84,'#38bdf8')):
        b += f'<rect x="{bx}" y="{210-bh}" width="{bw}" height="{bh}" rx="4" fill="{c}" opacity="0.72"/>'
    tiers = [
        (360, 42, '1. नगर निगम (महानगर · 5 लाख+)', '#1d4ed8', '#dbeafe'),
        (360, 102, '2. नगर पालिका (शहर · 20,000+)', '#7c3aed', '#f3e8ff'),
        (360, 162, '3. नगर पंचायत (ग्रामीण -> नगर परिवर्तन)', '#15803d', '#dcfce7'),
    ]
    for cx, y, txt, col, bg in tiers:
        b += f'<rect x="{cx - 175}" y="{y}" width="350" height="44" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b += f'<text x="{cx}" y="{y + 27}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    stats = [
        (118, 'न्यूनतम आयु', 'सदस्य: 21 वर्ष · मेयर: 30 वर्ष', '#1d4ed8', '#dbeafe'),
        (340, 'कार्यकाल व चुनाव', '5 वर्ष · भंग होने पर 6 माह में', '#b45309', '#fef3c7'),
        (562, 'आरक्षण व्यवस्था', 'महिला 33% · SC/ST · OBC', '#15803d', '#dcfce7'),
    ]
    for cx, hd, sub, col, bg in stats:
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="114" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="78" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('urban_rules', 680, 190, b2, '')

    save('city_corp', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="34" width="28" height="68" rx="3" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'
         '<rect x="58" y="22" width="36" height="80" rx="3" fill="#6366f1" stroke="#312e81" stroke-width="2"/>', '')
    save('mayor_chair', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="34" fill="#fef3c7" stroke="#d97706" stroke-width="3"/>'
         '<text x="60" y="64" font-size="22" font-weight="700" fill="#b45309" text-anchor="middle">5 Yr</text>', '')


if __name__ == '__main__':
    build()
