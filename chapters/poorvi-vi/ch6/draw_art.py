#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 6 (The Chair)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch6_bg', '#f5f3ff', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch6_bg)"/>'
    # Invisible dashed chair + three friends catching Mario
    b += '<path d="M320 100 V150 H390 V192 M320 150 V192" fill="none" stroke="#6d28d9" stroke-width="4" stroke-dasharray="7 5"/>'
    b += '<circle cx="230" cy="134" r="14" fill="#22c55e"/><circle cx="360" cy="96" r="14" fill="#3b82f6"/><circle cx="490" cy="134" r="14" fill="#ea580c"/>'
    for bx, t, col in [(155, 'Grandfather\'s Clever Bet', '#b45309'), (360, 'Invisible Magic Chair', '#6d28d9'), (565, 'Guneet, Aslam &amp; Deepa', '#15803d')]:
        b += f'<rect x="{bx-94}" y="18" width="188" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>'
    b2 += '<text x="169" y="48" font-size="13.5" font-weight="700" fill="#991b1b" text-anchor="middle">False Friends (Mock &amp; Leave)</text>'
    b2 += '<text x="169" y="88" font-size="11.5" fill="#1e293b" text-anchor="middle">• Let Mario fall when he tries to sit</text>'
    b2 += '<text x="169" y="118" font-size="11.5" fill="#1e293b" text-anchor="middle">• Only pretend friendship when convenient</text>'
    b2 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="491" y="48" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">True Friends (Form a Chair!)</text>'
    b2 += '<text x="491" y="88" font-size="11.5" fill="#1e293b" text-anchor="middle">• Guneet, Aslam &amp; Deepa hold him up</text>'
    b2 += '<text x="491" y="118" font-size="11.5" fill="#1e293b" text-anchor="middle">• Prove loyalty in front of the whole class</text>'
    save('chair_test', 660, 186, b2, '')

    save('magic_chair', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M38 30 V66 H82 V96 M38 66 V96" fill="none" stroke="#6d28d9" stroke-width="5" stroke-dasharray="6 4"/>', '')
    save('grandpa_gift', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="44" width="64" height="50" rx="6" fill="#f59e0b" stroke="#92400e" stroke-width="2.5"/>'
         '<line x1="60" y1="44" x2="60" y2="94" stroke="#ffffff" stroke-width="5"/>', '')
    save('real_friends', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="36" cy="48" r="10" fill="#16a34a"/><circle cx="60" cy="44" r="10" fill="#2563eb"/><circle cx="84" cy="48" r="10" fill="#ea580c"/>'
         '<rect x="28" y="64" width="64" height="28" rx="8" fill="#dbeafe" stroke="#1e40af" stroke-width="2"/>', '')
    save('false_crowd', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#fee2e2" stroke="#dc2626" stroke-width="2.5"/>'
         '<line x1="42" y1="38" x2="78" y2="74" stroke="#dc2626" stroke-width="5" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
