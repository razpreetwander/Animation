#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 1 (Vayam Varnamalam Pathamah)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch1_bg', '#fff7ed', '#eef2ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch1_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">संस्कृत वर्णमाला: स्वर (13) · व्यञ्जन (33) · अयोगवाह (अं, अः)</text>'
    cards = [
        (36, 'स्वर (अच्)', 'समानाक्षर (अ-ऋ, लृ)\nसन्ध्यक्षर (ए, ऐ, ओ, औ)', '#ea580c', '#ffedd5'),
        (256, 'व्यञ्जन (हल्)', 'स्पर्श (क-म: 25) · अन्तःस्थ (4)\nऊष्म (श, ष, स, ह: 4)', '#4f46e5', '#e0e7ff'),
        (476, 'उच्चारण स्थान', 'कण्ठ · तालु · मूर्धा\nदन्त · ओष्ठ · नासिका', '#15803d', '#dcfce7'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="196" rx="12" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    b2 += '<text x="330" y="28" font-size="13.5" font-weight="700" fill="#92400e" text-anchor="middle">पाँच प्रमुख उच्चारण-स्थान</text>'
    places = [
        (80, 'कण्ठ', 'अ, आ, क-वर्ग, ह', '#dc2626'),
        (205, 'तालु', 'इ, ई, च-वर्ग, य, श', '#2563eb'),
        (330, 'मूर्धा', 'ऋ, ट-वर्ग, र, ष', '#d97706'),
        (455, 'दन्त', 'लृ, त-वर्ग, ल, स', '#15803d'),
        (580, 'ओष्ठ', 'उ, ऊ, प-वर्ग', '#7c3aed'),
    ]
    for cx, p, ex, col in places:
        b2 += f'<rect x="{cx-56}" y="48" width="112" height="124" rx="10" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        b2 += f'<text x="{cx}" y="80" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{p}</text>'
        b2 += f'<text x="{cx}" y="118" font-size="10.2" fill="#1e293b" text-anchor="middle">{ex}</text>'
    save('varnamala_places', 660, 196, b2, '')

    save('swara_lamp', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="34" font-weight="700" fill="#b45309" text-anchor="middle">अ</text>', '')
    save('vyanjana_block', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="34" font-weight="700" fill="#3730a3" text-anchor="middle">क्</text>', '')
    save('matra_scroll', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="30" font-weight="700" fill="#166534" text-anchor="middle">का</text>', '')
    save('voice_wave', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="42" cy="58" r="14" fill="#ec4899" stroke="#831843" stroke-width="2"/>'
         '<path d="M64 44 a18 18 0 0 1 0 28 M76 34 a30 30 0 0 1 0 48" fill="none" stroke="#be185d" stroke-width="4" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
