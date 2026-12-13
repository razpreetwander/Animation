#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Honeysuckle Ch 10 (The Banyan Tree)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#15803d', size: int = 12) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # hero: Grand Banyan Tree, Boy's Library Platform & Mongoose vs Cobra
    defs = lg('hs_ch10_hero_sky', '#ebfbee', '#e6fcf5') + lg('hs_ch10_hero_leaf', '#51cf66', '#2b8a3e')
    b = '<rect width="720" height="230" fill="url(#hs_ch10_hero_sky)"/>'
    b += '<rect x="0" y="182" width="720" height="48" fill="#69db7c"/>'
    # Trunk & aerial roots
    b += '<rect x="195" y="88" width="44" height="98" fill="#7c4a1d"/>'
    b += '<path d="M126 88 v98 M158 92 v94 M276 92 v94 M312 88 v98" stroke="#8d5524" stroke-width="6" stroke-linecap="round"/>'
    b += '<ellipse cx="218" cy="70" rx="148" ry="52" fill="url(#hs_ch10_hero_leaf)" stroke="#1b4332" stroke-width="2.5"/>'
    # Boy's tree platform
    b += '<rect x="176" y="102" width="84" height="10" rx="4" fill="#d9a066" stroke="#5c3310" stroke-width="2"/>'
    # Cactus + duel arena on right
    b += '<ellipse cx="525" cy="190" rx="125" ry="18" fill="#ffe8cc" stroke="#d97706" stroke-width="2"/>'
    b += '<path d="M562 178 c-8 -28 18 -38 26 -16 c6 14 -14 18 -6 0" fill="none" stroke="#343a40" stroke-width="7" stroke-linecap="round"/>'
    b += '<ellipse cx="478" cy="176" rx="22" ry="10" fill="#b45309"/>'
    b += pill(218, 30, 'Boy\'s Banyan Library', 166, '#1b4332', '#2b8a3e', 12)
    b += pill(525, 44, 'Mongoose vs 6-ft Cobra', 184, '#c92a2a', '#c92a2a', 12)
    b += pill(525, 118, 'Myna &amp; Crow Watch', 156, '#1d4ed8', '#1d4ed8', 12)
    save('hero', 720, 230, b, defs)

    # Duel Story Arc Figure
    b2 = '<rect x="8" y="8" width="664" height="190" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    cols = [
        (118, 'I–III. Banyan World', 'Squirrel friend &amp; tree library', '#15803d', '#dcfce7'),
        (340, 'IV–VI. The Duel', 'Quick mongoose dodges strikes', '#d97706', '#fef3c7'),
        (562, 'VII. Cobra Defeated', 'Snout grip ends the battle', '#b91c1c', '#fee2e2'),
    ]
    for i, (cx, hd, sub, col, bg) in enumerate(cols):
        b2 += f'<rect x="{cx - 94}" y="42" width="188" height="122" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        b2 += f'<text x="{cx}" y="76" font-size="15.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="12.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx + 96}" y1="103" x2="{cx + 124}" y2="103" stroke="#64748b" stroke-width="3"/>'
    save('banyan_duel', 680, 206, b2, '')

    save('squirrel', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M36 92 c-18 -20 -14 -56 14 -54 c-6 18 2 34 10 44z" fill="#c98a4b" stroke="#7c4a1d" stroke-width="2"/>'
         '<ellipse cx="68" cy="76" rx="18" ry="22" fill="#d9a066" stroke="#7c4a1d" stroke-width="2"/>'
         '<circle cx="74" cy="48" r="12" fill="#d9a066" stroke="#7c4a1d" stroke-width="2"/>', '')
    save('banyan_library', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="34" width="64" height="50" rx="5" fill="#4dabf7" stroke="#1864ab" stroke-width="2.5"/>'
         '<line x1="60" y1="34" x2="60" y2="84" stroke="#ffffff" stroke-width="3"/>', '')
    save('cobra', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M36 96 q24 6 48 -4 c-16 -6 -10 -34 -18 -54 c-12 0 -18 14 -6 30" fill="none" stroke="#343a40" stroke-width="9" stroke-linecap="round"/>'
         '<ellipse cx="62" cy="40" rx="16" ry="14" fill="#495057" stroke="#1e293b" stroke-width="2"/>', '')
    save('myna_bird', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="68" rx="24" ry="18" fill="#8d5524" stroke="#495057" stroke-width="2"/>'
         '<circle cx="78" cy="50" r="12" fill="#343a40"/><polygon points="88,48 104,52 88,56" fill="#fcc419"/>', '')


if __name__ == '__main__':
    build()
