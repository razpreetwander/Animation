#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 8 (Khushhal Gaon aur Samriddh Shahar)."""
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
        lg('ih_ch8_bg', '#fff7ed', '#ecfdf5', 1, 1)
        + lg('ih_ch8_c1', '#ffffff', '#ffedd5', 0, 1)
        + lg('ih_ch8_c2', '#ffffff', '#d1fae5', 0, 1)
        + lg('ih_ch8_c3', '#ffffff', '#e0e7ff', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch8_bg)"/>'
    b += '<rect x="120" y="18" width="480" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="39" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">लगभग 3,000 - 1,900 साल पहले: लोहा, गाँव, आहत सिक्के और नगर</text>'

    cards = [
        (36, 'लोहे के औज़ार व सिंचाई', 'कुल्हाड़ी, हल का फाल\nनहरें, तालाब, जलाशय', 'ih_ch8_c1', '#ea580c'),
        (256, 'गाँव में तीन वर्ग', 'तमिल: वेल्लला, उणवार, कडैसियार\nउत्तर: ग्राम भोजक, गृहपति, कर्मकार', 'ih_ch8_c2', '#059669'),
        (476, 'नगर, शिल्प व पत्तन', 'संगम साहित्य (2300 साल)\nमथुरा, श्रेणी व अरिकामेडु', 'ih_ch8_c3', '#4f46e5'),
    ]
    for x, title, sub, gid, col in cards:
        b += f'<rect x="{x}" y="68" width="208" height="136" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="82" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="101" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{title}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="138" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="164" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    save(
        'iron_plow', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<path d="M26 84 L58 30 L88 30 L82 42 L64 42 L44 82 L88 76 L62 94 Z" fill="#64748b" stroke="#1e293b" stroke-width="2.5" stroke-linejoin="round"/>'
        '<rect x="74" y="22" width="18" height="16" rx="3" fill="#92400e" stroke="#451a03" stroke-width="2"/>', ''
    )
    save(
        'punch_coin', 120, 120,
        '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
        '<rect x="26" y="26" width="68" height="68" rx="8" fill="#cbd5e1" stroke="#334155" stroke-width="3" transform="rotate(-8 60 60)"/>'
        '<circle cx="52" cy="52" r="8" fill="none" stroke="#1e293b" stroke-width="2"/>'
        '<polygon points="72,44 80,60 64,60" fill="#b45309"/>'
        '<path d="M40 76 L80 76" stroke="#475569" stroke-width="2.5"/>', ''
    )
    save(
        'nbpw_pot', 120, 120,
        '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
        '<path d="M36 36 C36 32 84 32 84 36 L76 48 C94 60 92 92 60 96 C28 92 26 60 44 48 Z" fill="#1e293b" stroke="#0f172a" stroke-width="2.5"/>'
        '<ellipse cx="50" cy="64" rx="6" ry="14" fill="#94a3b8" opacity="0.45" transform="rotate(-15 50 64)"/>'
        '<ellipse cx="60" cy="35" rx="24" ry="5" fill="#475569"/>', ''
    )
    save(
        'village_tiers', 320, 140,
        '<rect width="320" height="140" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
        '<rect x="14" y="14" width="140" height="112" rx="10" fill="#ecfdf5" stroke="#059669" stroke-width="2"/>'
        '<text x="84" y="34" font-size="11.5" font-weight="700" fill="#065f46" text-anchor="middle">तमिल क्षेत्र</text>'
        '<text x="84" y="56" font-size="10.5" fill="#1e293b" text-anchor="middle">1. वेल्लला (बड़े भूस्वामी)</text>'
        '<text x="84" y="78" font-size="10.5" fill="#1e293b" text-anchor="middle">2. उणवार (हलवाहे)</text>'
        '<text x="84" y="100" font-size="10.5" fill="#1e293b" text-anchor="middle">3. कडैसियार व आदिमई</text>'
        '<rect x="166" y="14" width="140" height="112" rx="10" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>'
        '<text x="236" y="34" font-size="11.5" font-weight="700" fill="#1e40af" text-anchor="middle">उत्तरी हिस्सा</text>'
        '<text x="236" y="56" font-size="10.5" fill="#1e293b" text-anchor="middle">1. ग्राम भोजक (प्रधान)</text>'
        '<text x="236" y="78" font-size="10.5" fill="#1e293b" text-anchor="middle">2. गृहपति (स्वतंत्र कृषक)</text>'
        '<text x="236" y="100" font-size="10.5" fill="#1e293b" text-anchor="middle">3. दास / कर्मकार</text>', ''
    )


if __name__ == '__main__':
    build()
