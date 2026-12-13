#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 1 (A Bottle of Dew)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch1_bg', '#ecfdf5', '#fef9c3', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch1_bg)"/>'
    b += '<rect x="0" y="172" width="720" height="58" fill="#4ade80"/>'
    # Banana leaves &amp; dew bottle
    for bx in (170, 260, 460, 550):
        b += f'<rect x="{bx-6}" y="114" width="12" height="60" fill="#15803d"/>'
        b += f'<ellipse cx="{bx-26}" cy="112" rx="34" ry="12" fill="#22c55e" transform="rotate(-18 {bx-26} 112)"/>'
        b += f'<ellipse cx="{bx+26}" cy="112" rx="34" ry="12" fill="#16a34a" transform="rotate(18 {bx+26} 112)"/>'
    b += '<rect x="342" y="96" width="36" height="66" rx="10" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/>'
    b += '<rect x="350" y="82" width="20" height="14" rx="3" fill="#b45309"/>'
    for bx, t, col in [(155, '5 Litres of Morning Dew', '#0284c7'), (360, 'Rama Natha &amp; Madhumati', '#15803d'), (565, 'True Magic = Hard Work', '#d97706')]:
        b += f'<rect x="{bx-94}" y="18" width="188" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2"/>'
    b2 += '<text x="169" y="48" font-size="13.5" font-weight="700" fill="#9a3412" text-anchor="middle">Shortcut Myth (Magic Potion)</text>'
    b2 += '<text x="169" y="86" font-size="11.5" fill="#1e293b" text-anchor="middle">• Idle search for magic turns copper to gold</text>'
    b2 += '<text x="169" y="116" font-size="11.5" fill="#1e293b" text-anchor="middle">• 6 years spent tending fields &amp; collecting dew</text>'
    b2 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="491" y="48" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">Real Wealth (Plantation &amp; Sweat)</text>'
    b2 += '<text x="491" y="86" font-size="11.5" fill="#1e293b" text-anchor="middle">• Huge banana crop sold by Madhumati</text>'
    b2 += '<text x="491" y="116" font-size="11.5" fill="#1e293b" text-anchor="middle">• Gold coins earned through honest labour</text>'
    save('dew_hardwork', 660, 186, b2, '')

    save('dew_bottle', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<rect x="40" y="38" width="40" height="58" rx="10" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/>'
         '<rect x="48" y="24" width="24" height="14" rx="3" fill="#92400e"/>', '')
    save('banana_leaf', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M24 84 Q34 30 92 26 Q86 78 32 88 Z" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>', '')
    save('coin_pot', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="48" cy="68" r="18" fill="#fbbf24" stroke="#b45309" stroke-width="2.5"/>'
         '<circle cx="72" cy="54" r="18" fill="#fde047" stroke="#b45309" stroke-width="2.5"/>', '')
    save('sage_wisdom', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#fed7aa"/><path d="M36 98 l6 -44 h36 l6 44Z" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
