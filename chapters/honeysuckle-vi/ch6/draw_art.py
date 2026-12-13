#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Honeysuckle Ch 6 (Who I Am)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 13) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # hero: Six Unique Children Collage Banner
    defs = lg('hs_ch6_hero_bg', '#fff7ed', '#e0f2fe', 1, 1) + lg('hs_ch6_hero_tree', '#2f9e44', '#1b4332')
    b = '<rect width="720" height="230" fill="url(#hs_ch6_hero_bg)"/>'
    b += '<circle cx="88" cy="128" r="56" fill="#d3f9d8" stroke="#2f9e44" stroke-width="2.5"/>'
    b += '<rect x="81" y="135" width="14" height="50" fill="#8d5524"/>'
    b += '<circle cx="88" cy="112" r="34" fill="url(#hs_ch6_hero_tree)"/>'
    b += '<circle cx="630" cy="118" r="54" fill="#fff3bf" stroke="#f08c00" stroke-width="2.5"/>'
    b += '<polygon points="592,155 630,90 668,155" fill="#e67700" stroke="#a61e1e" stroke-width="2"/>'
    # Center globe & 6 badges
    b += '<circle cx="360" cy="112" r="64" fill="#e7f5ff" stroke="#1c7ed6" stroke-width="3"/>'
    b += '<path d="M312 104 q24 -22 48 6 t44 -10" fill="none" stroke="#37b24d" stroke-width="10" stroke-linecap="round"/>'
    b += '<path d="M322 135 q35 15 72 -8" fill="none" stroke="#37b24d" stroke-width="9" stroke-linecap="round"/>'
    labels = [
        (190, 48, 'Radha · Tree Climber', '#2b8a3e'),
        (360, 32, 'Nasir · Seed Saver', '#d97706'),
        (530, 48, 'Rohit · World Traveller', '#1c7ed6'),
        (190, 188, 'Serbjit · Honest Heart', '#c92a2a'),
        (360, 200, 'Dolma · Future PM', '#7048e8'),
        (530, 188, 'Peter · Family Joy', '#e8590c'),
    ]
    for lx, ly, t, col in labels:
        b += pill(lx, ly, t, 174, col, col, 12)
    save('hero', 720, 230, b, defs)

    # Diagram: Six Unique Strengths Grid
    b2 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    cards = [
        (118, 68, 'Radha', 'Climbs mango tree', '#16a34a', '#f0fdf4'),
        (340, 68, 'Nasir', 'Learns to save cotton seeds', '#ca8a04', '#fefce8'),
        (562, 68, 'Rohit', 'Dreams of NZ, China &amp; Egypt', '#2563eb', '#eff6ff'),
        (118, 168, 'Serbjit', 'Controls anger over distrust', '#dc2626', '#fef2f2'),
        (340, 168, 'Dolma', 'Wants to become Prime Minister', '#7c3aed', '#faf5ff'),
        (562, 168, 'Peter', 'Loves second Sunday outings', '#ea580c', '#fff7ed'),
    ]
    for cx, cy, ttl, sub, col, bg in cards:
        b2 += f'<rect x="{cx - 98}" y="{cy - 36}" width="196" height="72" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        b2 += f'<text x="{cx}" y="{cy - 6}" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{ttl}</text>'
        b2 += f'<text x="{cx}" y="{cy + 18}" font-size="12" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('six_qualities', 680, 240, b2, '')

    # Custom 120x120 icons
    # mango_tree
    save('mango_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="44" rx="4" fill="#8d5524" stroke="#5c3310" stroke-width="2"/>'
         '<circle cx="60" cy="46" r="32" fill="url(#hs_ch6_ic_tr)" stroke="#2b8a3e" stroke-width="2.5"/>'
         '<ellipse cx="46" cy="44" rx="6" ry="9" fill="#a9e34b"/><ellipse cx="74" cy="52" rx="6" ry="9" fill="#fcc419"/>',
         lg('hs_ch6_ic_tr', '#69db7c', '#2b8a3e'))
    # cotton_seed
    save('cotton_seed', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 102 V68" stroke="#2b8a3e" stroke-width="5" stroke-linecap="round"/>'
         '<circle cx="44" cy="52" r="18" fill="#ffffff" stroke="#ced4da" stroke-width="2"/>'
         '<circle cx="76" cy="52" r="18" fill="#ffffff" stroke="#ced4da" stroke-width="2"/>'
         '<circle cx="60" cy="36" r="20" fill="#ffffff" stroke="#ced4da" stroke-width="2"/>'
         '<path d="M38 66 L60 80 L82 66" fill="none" stroke="#8d5524" stroke-width="4" stroke-linecap="round"/>', '')
    # globe_travel
    save('globe_travel', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="38" fill="url(#hs_ch6_ic_gl)" stroke="#1864ab" stroke-width="2.5"/>'
         '<path d="M36 50 q18 -14 34 6 t22 -4" fill="none" stroke="#40c057" stroke-width="9" stroke-linecap="round"/>'
         '<path d="M40 72 q20 10 38 -8" fill="none" stroke="#40c057" stroke-width="8" stroke-linecap="round"/>',
         lg('hs_ch6_ic_gl', '#a5d8ff', '#228be6'))
    # anger_calm
    save('anger_calm', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="34" fill="#ffe3e3" stroke="#e03131" stroke-width="3"/>'
         '<path d="M44 46 l10 6 M76 46 l-10 6" stroke="#c92a2a" stroke-width="3.5" stroke-linecap="round"/>'
         '<path d="M44 74 q16 -8 32 0" fill="none" stroke="#c92a2a" stroke-width="3" stroke-linecap="round"/>', '')
    # leadership
    save('leadership', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="60,20 70,42 94,45 76,62 80,86 60,74 40,86 44,62 26,45 50,42" fill="#ffd43b" stroke="#d97706" stroke-width="2.5"/>', '')
    # cinema_icecream
    save('cinema_icecream', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="44,60 76,60 60,104" fill="#f3d9a4" stroke="#b07d38" stroke-width="2.5"/>'
         '<circle cx="52" cy="48" r="14" fill="#ff8787" stroke="#c92a2a" stroke-width="2"/>'
         '<circle cx="68" cy="48" r="14" fill="#fff9db" stroke="#f08c00" stroke-width="2"/>'
         '<circle cx="60" cy="34" r="14" fill="#74c0fc" stroke="#1864ab" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
