#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 2: The Friendly Mongoose."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch2_'


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{PREFIX}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def draw_mongoose(cx: float, cy: float, scale: float = 1.0, flip: bool = False, red_paws: bool = False) -> str:
    sx = -scale if flip else scale
    paw_col = '#dc2626' if red_paws else '#92400e'
    muzzle_col = '#dc2626' if red_paws else '#b45309'
    return (
        f'<g transform="translate({cx},{cy}) scale({sx},{scale})">'
        '<path d="M-14 6 Q-36 16 -46 2 Q-30 2 -16 -2Z" fill="#a16207" stroke="#451a03" stroke-width="1.6"/>'
        '<ellipse cx="0" cy="4" rx="20" ry="11" fill="#ca8a04" stroke="#451a03" stroke-width="1.8"/>'
        '<ellipse cx="20" cy="-4" rx="11" ry="8" fill="#ca8a04" stroke="#451a03" stroke-width="1.8"/>'
        '<ellipse cx="14" cy="-12" rx="3.5" ry="5" fill="#a16207" stroke="#451a03" stroke-width="1.4"/>'
        '<ellipse cx="29" cy="-3" rx="4" ry="3" fill="' + muzzle_col + '"/>'
        '<circle cx="23" cy="-6" r="2.2" fill="#ffffff"/><circle cx="23.5" cy="-6" r="1.2" fill="#111827"/>'
        '<path d="M-10 12 v9 h6 M8 12 v9 h6" stroke="' + paw_col + '" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
        '</g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fef3c7', '#bbf7d0', 1, 0)
        + lgrad('hero_wall', '#fef9c3', '#fde68a')
        + lgrad('hero_roof', '#c2410c', '#9a3412')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    b += '<circle cx="84" cy="52" r="25" fill="#fde047" stroke="#f59e0b" stroke-width="2"/>'
    b += '<path d="M0 154 Q200 122 420 156 T720 144 V230 H0Z" fill="#86efac"/>'
    b += '<path d="M0 184 Q240 162 490 186 T720 174 V230 H0Z" fill="#22c55e"/>'
    # Village cottage on left-center
    b += f'<rect x="130" y="106" width="166" height="96" rx="4" fill="url(#{PREFIX}hero_wall)" stroke="#78350f" stroke-width="2.5"/>'
    b += f'<polygon points="112,110 213,56 314,110" fill="url(#{PREFIX}hero_roof)" stroke="#7c2d12" stroke-width="2.5"/>'
    # Doorway + window showing sleeping baby crib
    b += '<rect x="155" y="138" width="38" height="64" rx="4" fill="#78350f"/>'
    b += '<rect x="215" y="128" width="58" height="44" rx="5" fill="#e0f2fe" stroke="#92400e" stroke-width="2.5"/>'
    b += '<rect x="226" y="152" width="36" height="16" rx="4" fill="#d97706"/><circle cx="236" cy="148" r="6" fill="#fed7aa"/>'
    # Faithful mongoose guarding outside door
    b += draw_mongoose(235, 198, 1.0, flip=True, red_paws=False)
    # Coiled black snake defeated in grass on right
    b += '<path d="M405 198 Q425 180 448 196 Q470 210 492 192 Q512 180 526 196" stroke="#1e293b" stroke-width="7" fill="none" stroke-linecap="round"/>'
    b += '<circle cx="528" cy="196" r="5" fill="#1e293b"/>'
    # Wife walking back with grocery basket
    b += '<circle cx="600" cy="130" r="12" fill="#fed7aa"/><path d="M582 204 l8 -60 h20 l8 60Z" fill="#ec4899" stroke="#831843" stroke-width="2"/>'
    b += '<path d="M558 164 h30 a12 10 0 0 1 -30 0Z" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
    # Floating pills
    b += pill(175, 32, 'Faithful Mongoose', 156, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    b += pill(375, 32, 'Saved Baby from Snake', 184, '#1558b0', '#1558b0', '#eef5ff', 13)
    b += pill(580, 32, 'Think Before Acting', 164, '#b4232c', '#b4232c', '#fff1f1', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Village home (card 280x150)
    d1 = lgrad('vh_bg', '#dbeafe', '#eff6ff')
    b1 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}vh_bg)"/>'
    b1 += '<rect y="114" width="280" height="36" fill="#86efac"/>'
    # Farmer + baby + little mongoose
    b1 += '<circle cx="88" cy="64" r="13" fill="#fed7aa"/><rect x="74" y="78" width="28" height="44" rx="6" fill="#2563eb"/>'
    b1 += '<rect x="135" y="90" width="46" height="28" rx="6" fill="#b45309"/><circle cx="158" cy="84" r="9" fill="#fed7aa"/>'
    b1 += draw_mongoose(218, 108, 0.85, flip=True)
    b1 += pill(140, 22, 'Farmer Family & Baby Mongoose', 226, '#1558b0', '#1558b0', '#ffffff', 11.5)
    save('village_home', 280, 150, b1, d1)

    # 2. Market departure (card 280x150)
    d2 = lgrad('md_bg', '#fef3c7', '#fffbeb')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}md_bg)"/>'
    b2 += '<rect y="114" width="280" height="36" fill="#bbf7d0"/>'
    b2 += '<circle cx="90" cy="66" r="12" fill="#fed7aa"/><path d="M74 120 l6 -40 h20 l6 40Z" fill="#db2777"/>'
    b2 += '<path d="M52 88 h26 a10 9 0 0 1 -26 0Z" fill="#b45309"/>'
    b2 += '<circle cx="164" cy="64" r="12" fill="#fed7aa"/><rect x="150" y="78" width="28" height="42" rx="5" fill="#16a34a"/>'
    b2 += draw_mongoose(222, 108, 0.9, flip=True)
    b2 += pill(140, 22, 'Wife Leaves for Market', 188, '#b85c00', '#b85c00', '#ffffff', 12)
    save('market_departure', 280, 150, b2, d2)

    # 3. Doorway misunderstanding (figure 640x210)
    d3 = lgrad('dm_bg', '#fff7ed', '#ffedd5')
    b3 = f'<rect x="6" y="6" width="628" height="198" rx="14" fill="url(#{PREFIX}dm_bg)" stroke="#b85c00" stroke-width="2"/>'
    # Cottage doorway
    b3 += '<rect x="44" y="46" width="128" height="148" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>'
    b3 += '<rect x="76" y="78" width="64" height="116" fill="#78350f"/>'
    # Mongoose waiting outside with red face/paws
    b3 += draw_mongoose(188, 170, 1.25, flip=False, red_paws=True)
    # Shocked wife with basket
    b3 += '<circle cx="310" cy="108" r="14" fill="#fed7aa"/><path d="M290 190 l8 -66 h24 l8 66Z" fill="#ec4899" stroke="#831843" stroke-width="2"/>'
    b3 += '<path d="M254 140 h42 a16 14 0 0 1 -42 0Z" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
    b3 += leader(218, 162, 470, 62, '#b4232c')
    b3 += pill(490, 62, 'Blood on Face & Paws', 186, '#b4232c', '#b4232c', '#fff1f1', 12)
    b3 += leader(275, 146, 470, 114, '#b85c00')
    b3 += pill(490, 114, 'Heavy Grocery Basket', 184, '#b85c00', '#b85c00', '#ffffff', 12)
    b3 += pill(490, 166, 'Jumped to Wrong Conclusion', 216, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    save('doorway_misunderstanding', 640, 210, b3, d3)

    # 4. Truth inside (figure 640x210)
    d4 = lgrad('ti_bg', '#fff1f1', '#ffe4e6')
    b4 = f'<rect x="6" y="6" width="628" height="198" rx="14" fill="url(#{PREFIX}ti_bg)" stroke="#b4232c" stroke-width="2"/>'
    # Sleeping baby in wooden crib
    b4 += '<rect x="70" y="96" width="144" height="72" rx="10" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
    b4 += '<rect x="82" y="106" width="120" height="44" rx="6" fill="#fef9c3"/>'
    b4 += '<circle cx="112" cy="126" r="14" fill="#fed7aa"/><path d="M126 122 h66 a8 8 0 0 1 8 8 v12 h-74Z" fill="#60a5fa"/>'
    b4 += '<text x="160" y="90" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">Zzz...</text>'
    # Dead black snake nearby
    b4 += '<path d="M292 164 Q326 144 358 164 Q390 182 422 160" stroke="#1e293b" stroke-width="9" fill="none" stroke-linecap="round"/>'
    b4 += '<circle cx="424" cy="160" r="6" fill="#1e293b"/>'
    b4 += '<ellipse cx="360" cy="176" rx="46" ry="8" fill="#ef4444" opacity="0.45"/>'
    b4 += leader(142, 114, 495, 58, '#1f7a3a')
    b4 += pill(510, 58, 'Baby Safe & Sleeping', 180, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    b4 += leader(360, 160, 495, 116, '#b4232c')
    b4 += pill(510, 116, 'Dead Black Snake', 166, '#b4232c', '#b4232c', '#ffffff', 12)
    b4 += pill(510, 168, 'Mongoose Saved the Baby', 200, '#1558b0', '#1558b0', '#eef5ff', 12)
    save('truth_inside', 640, 210, b4, d4)

    # 5. Moral: Think before acting (figure 640x175)
    d5 = lgrad('hl_bg', '#f6f0ff', '#ede9fe')
    b5 = f'<rect x="6" y="6" width="628" height="163" rx="14" fill="url(#{PREFIX}hl_bg)" stroke="#6b3fa0" stroke-width="2"/>'
    b5 += pill(320, 32, 'Moral: Never Act in Haste', 240, '#6b3fa0', '#6b3fa0', '#ffffff', 14)
    b5 += '<rect x="34" y="62" width="260" height="86" rx="12" fill="#fff1f1" stroke="#b4232c" stroke-width="2.2"/>'
    b5 += '<text x="164" y="96" font-size="14" font-weight="700" fill="#b4232c" text-anchor="middle">Hasty Reaction</text>'
    b5 += '<text x="164" y="124" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Fear -&gt; Quick Strike -&gt; Regret</text>'
    b5 += '<rect x="346" y="62" width="260" height="86" rx="12" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2.2"/>'
    b5 += '<text x="476" y="96" font-size="14" font-weight="700" fill="#1f7a3a" text-anchor="middle">Wise Response</text>'
    b5 += '<text x="476" y="124" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Check Facts -&gt; Understand Truth</text>'
    save('haste_lesson', 640, 175, b5, d5)


def build_icons() -> None:
    # 1. farmer
    save('farmer', 120, 120,
         shadow() + '<circle cx="60" cy="40" r="14" fill="#fed7aa" stroke="#78350f" stroke-width="2"/>'
         '<path d="M40 36 Q60 18 80 36Z" fill="#facc15" stroke="#a16207" stroke-width="2"/>'
         '<path d="M36 98 l6 -44 h36 l6 44Z" fill="#22c55e" stroke="#14532d" stroke-width="2"/>')
    # 2. wife_basket
    save('wife_basket', 120, 120,
         shadow() + '<circle cx="54" cy="40" r="13" fill="#fed7aa" stroke="#831843" stroke-width="2"/>'
         '<path d="M36 98 l6 -44 h24 l6 44Z" fill="#ec4899" stroke="#831843" stroke-width="2"/>'
         '<path d="M68 68 h32 a14 14 0 0 1 -32 0Z" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<circle cx="78" cy="62" r="5" fill="#22c55e"/><circle cx="88" cy="62" r="5" fill="#ef4444"/>')
    # 3. baby_crib
    save('baby_crib', 120, 120,
         shadow() + '<rect x="22" y="54" width="76" height="40" rx="8" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="30" y="60" width="60" height="24" rx="4" fill="#fef9c3"/>'
         '<circle cx="48" cy="70" r="9" fill="#fed7aa"/><rect x="57" y="66" width="26" height="14" rx="4" fill="#60a5fa"/>')
    # 4. mongoose
    save('mongoose', 120, 120,
         shadow() + draw_mongoose(56, 72, 1.45, flip=False, red_paws=False))
    # 5. black_snake
    save('black_snake', 120, 120,
         shadow() + '<path d="M24 88 Q42 58 64 78 Q86 96 96 58 Q98 42 84 42" stroke="#1e293b" stroke-width="10" fill="none" stroke-linecap="round"/>'
         '<circle cx="82" cy="42" r="7" fill="#0f172a"/><circle cx="80" cy="40" r="1.8" fill="#ef4444"/>'
         '<path d="M74 44 l-8 2 m0 0 l-4 -3 m4 3 l-4 3" stroke="#ef4444" stroke-width="1.6" fill="none"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
