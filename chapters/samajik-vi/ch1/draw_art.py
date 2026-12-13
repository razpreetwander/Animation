#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 1 (Vividhata Ki Samajh)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 175, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    defs = lg('samajik_ch1_hero_bg', '#fff7ed', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch1_hero_bg)"/>'
    cols = ['#f97316', '#16a34a', '#2563eb', '#9333ea', '#e11d48']
    for i, c in enumerate(cols):
        cx = 220 + i * 70
        b += f'<circle cx="{cx}" cy="84" r="16" fill="{c}"/>'
        b += f'<path d="M{cx-20} 152 c0 -24 40 -24 40 0 z" fill="{c}" opacity="0.88"/>'
    b += pill(360, 34, 'अनेकता में एकता (नेहरू जी · भारत की खोज)', 300, '#b45309', '#f97316')
    b += pill(145, 192, 'विविधता: धर्म, भाषा, त्यौहार, खान-पान', 250, '#15803d', '#16a34a', 11)
    b += pill(565, 192, 'गैर बराबरी: संसाधन व जाति असमानता', 255, '#dc2626', '#dc2626', 11)
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="190" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    cards = [
        (170, 103, 'विविधता के कारण', 'यात्रा, व्यापार, इतिहास व भौगोलिक कारक', '#2563eb', '#eff6ff'),
        (510, 103, 'असमानता (गैर बराबरी)', 'गरीबी-अमीरी व जाति व्यवस्था (विविधता नहीं)', '#dc2626', '#fef2f2'),
    ]
    for cx, cy, hd, sub, col, bg in cards:
        b2 += f'<rect x="{cx - 148}" y="{cy - 54}" width="296" height="108" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="{cy - 14}" font-size="15.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="{cy + 20}" font-size="12" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('diversity_vs_inequality', 680, 206, b2, '')

    save('festivals_lamp', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M24 72 Q60 104 96 72 Z" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M60 28 Q74 52 60 66 Q46 52 60 28 Z" fill="#f59e0b"/>', '')
    save('languages_book', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="28" width="72" height="62" rx="8" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<line x1="60" y1="28" x2="60" y2="90" stroke="#ffffff" stroke-width="3"/>', '')
    save('geography_hills', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="18,92 48,38 78,92" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
         '<polygon points="50,92 78,48 104,92" fill="#22c55e" stroke="#14532d" stroke-width="2"/>', '')
    save('unity_hands', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="34" fill="#fef3c7" stroke="#f97316" stroke-width="3"/>'
         '<circle cx="46" cy="54" r="9" fill="#f97316"/><circle cx="74" cy="54" r="9" fill="#16a34a"/>', '')


if __name__ == '__main__':
    build()
