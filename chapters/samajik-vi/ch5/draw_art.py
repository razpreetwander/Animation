#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 5 (Panchayati Raj)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('samajik_ch5_hero_bg', '#fffbeb', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch5_hero_bg)"/>'
    tiers = [
        (360, 42, 260, '3. जिला पंचायत (जिला स्तर)', '#7c3aed', '#f3e8ff'),
        (360, 102, 340, '2. पंचायत समिति (जनपद / ब्लॉक स्तर)', '#d97706', '#fef3c7'),
        (360, 162, 430, '1. ग्राम पंचायत + ग्राम सभा (गाँव · 5 वर्ष · सचिव)', '#15803d', '#dcfce7'),
    ]
    for cx, y, w, txt, col, bg in tiers:
        b += f'<rect x="{cx - w/2:.0f}" y="{y}" width="{w}" height="44" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b += f'<text x="{cx}" y="{y + 27}" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    items = [
        (170, 95, 'ग्राम सभा (18+ मतदाता)', 'ग्राम पंचायत इसके प्रति जवाबदेह', '#15803d', '#dcfce7'),
        (510, 95, 'आमदनी के स्रोत', 'घर/बाजार कर + सरकारी योजना + दान', '#b45309', '#fef3c7'),
    ]
    for cx, cy, hd, sub, col, bg in items:
        b2 += f'<rect x="{cx - 148}" y="{cy - 52}" width="296" height="104" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="{cy - 12}" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="{cy + 20}" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('panchayat_structure', 680, 190, b2, '')

    save('village_sabha', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="40" cy="50" r="12" fill="#f97316"/><circle cx="60" cy="46" r="13" fill="#16a34a"/><circle cx="80" cy="50" r="12" fill="#2563eb"/>'
         '<rect x="26" y="66" width="68" height="32" rx="8" fill="#86efac" stroke="#15803d" stroke-width="2"/>', '')
    save('secretary_book', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="30" y="26" width="60" height="72" rx="6" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<line x1="42" y1="48" x2="78" y2="48" stroke="#b45309" stroke-width="3"/><line x1="42" y1="64" x2="78" y2="64" stroke="#b45309" stroke-width="3"/>', '')


if __name__ == '__main__':
    build()
