#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 4 (Kya Batati Hain Kitaben aur Kabren)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('itihas_ch4_hero_bg', '#fff7ed', '#f3e8ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#itihas_ch4_hero_bg)"/>'
    b += '<rect x="120" y="34" width="480" height="40" rx="20" fill="#ffffff" stroke="#b45309" stroke-width="2.2"/>'
    b += '<text x="360" y="59" font-size="13.5" font-weight="700" fill="#b45309" text-anchor="middle">चार वेद: ऋग्वेद · सामवेद · यजुर्वेद · अथर्ववेद (वेदव्यास)</text>'
    b += '<rect x="65" y="102" width="280" height="92" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2.2"/>'
    b += '<text x="205" y="138" font-size="14" font-weight="700" fill="#b45309" text-anchor="middle">ऋग्वेद (3500 साल पहले)</text>'
    b += '<text x="205" y="168" font-size="11.5" fill="#1e293b" text-anchor="middle">10 मण्डल · 1028 सूक्त · 10,600 मंत्र</text>'
    b += '<rect x="375" y="102" width="280" height="92" rx="12" fill="#f3e8ff" stroke="#7c3aed" stroke-width="2.2"/>'
    b += '<text x="515" y="138" font-size="14" font-weight="700" fill="#6d28d9" text-anchor="middle">महापाषाण व इनामगाँव (3000-2700 साल)</text>'
    b += '<text x="515" y="168" font-size="11.5" fill="#1e293b" text-anchor="middle">शिलाखण्ड कब्रें · लोहे के औजार · घोड़ नदी</text>'
    save('hero', 720, 230, b, defs)

    save('veda_scroll', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="28" width="68" height="68" rx="8" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<line x1="40" y1="48" x2="80" y2="48" stroke="#92400e" stroke-width="3"/><line x1="40" y1="64" x2="80" y2="64" stroke="#92400e" stroke-width="3"/>', '')
    save('megalith_stones', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="32" fill="none" stroke="#64748b" stroke-width="6" stroke-dasharray="10 6"/>'
         '<circle cx="60" cy="58" r="14" fill="#94a3b8"/>', '')


if __name__ == '__main__':
    build()
