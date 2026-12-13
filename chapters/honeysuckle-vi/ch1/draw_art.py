#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for Honeysuckle VI Ch 1 (Who Did Patrick's Homework)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'hs_ch1_'


def esc(text: str) -> str:
    return escape(text, {'"': '&quot;', "'": '&apos;'})


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    assert gid.startswith(PREFIX), f'ID must start with {PREFIX}: {gid}'
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    assert gid.startswith(PREFIX), f'ID must start with {PREFIX}: {gid}'
    return (
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".78">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 36) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def star_poly(cx: float, cy: float, r_out: float, r_in: float, fill: str, stroke: str = 'none') -> str:
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = r_out if i % 2 == 0 else r_in
        pts.append(f'{cx + math.cos(ang)*r:.1f},{cy + math.sin(ang)*r:.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'


def build_hero() -> None:
    defs = (
        lgrad('hs_ch1_hero_bg', '#dbeafe', '#ede9fe')
        + lgrad('hs_ch1_desk', '#d9a066', '#9c6644')
        + lgrad('hs_ch1_book', '#ffffff', '#e2e8f0')
        + rgrad('hs_ch1_bball', '#fb923c', '#c2410c')
        + lgrad('hs_ch1_elf_coat', '#16a34a', '#14532d')
    )
    b = '<rect width="720" height="230" fill="url(#hs_ch1_hero_bg)"/>'
    # Window & warm study lamp glow
    b += '<rect x="28" y="42" width="110" height="92" rx="8" fill="#fef9c3" stroke="#94a3b8" stroke-width="3"/>'
    b += '<line x1="83" y1="42" x2="83" y2="134" stroke="#94a3b8" stroke-width="2.5"/>'
    b += '<line x1="28" y1="88" x2="138" y2="88" stroke="#94a3b8" stroke-width="2.5"/>'
    # Wooden study desk
    b += '<rect x="0" y="168" width="720" height="62" fill="url(#hs_ch1_desk)"/>'
    b += '<line x1="0" y1="168" x2="720" y2="168" stroke="#78350f" stroke-width="3"/>'

    # Left: Sports & Nintendo controller
    b += '<circle cx="88" cy="150" r="24" fill="url(#hs_ch1_bball)" stroke="#7c2d12" stroke-width="2"/>'
    b += '<path d="M66 150 h44 M88 126 v48 M72 133 q16 17 0 34 M104 133 q-16 17 0 34" stroke="#7c2d12" stroke-width="1.6" fill="none"/>'
    # Hockey stick + puck
    b += '<path d="M134 106 L152 174 Q156 184 174 180" stroke="#78350f" stroke-width="6" fill="none" stroke-linecap="round"/>'
    b += '<ellipse cx="182" cy="184" rx="10" ry="4" fill="#1e293b"/>'
    # Game pad
    b += '<rect x="148" y="138" width="54" height="28" rx="12" fill="#334155" stroke="#0f172a" stroke-width="2"/>'
    b += '<path d="M162 146 v12 M156 152 h12" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round"/>'
    b += '<circle cx="186" cy="148" r="3" fill="#ef4444"/><circle cx="192" cy="155" r="3" fill="#22c55e"/>'

    # Center: Stack of books + Open Homework Book + Tiny Elf with tall witch-like hat
    b += '<rect x="242" y="148" width="106" height="20" rx="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b += '<rect x="248" y="128" width="96" height="20" rx="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b += '<text x="296" y="142" font-size="10" font-weight="700" fill="#fff" text-anchor="middle">DICTIONARY</text>'
    # Open notebook
    b += '<path d="M352 174 Q404 162 456 174 L466 144 Q408 134 362 144Z" fill="url(#hs_ch1_book)" stroke="#475569" stroke-width="2"/>'
    b += '<line x1="409" y1="140" x2="409" y2="169" stroke="#94a3b8" stroke-width="2"/>'
    b += '<line x1="366" y1="152" x2="400" y2="150" stroke="#64748b" stroke-width="1.5"/>'
    b += '<line x1="364" y1="160" x2="398" y2="158" stroke="#64748b" stroke-width="1.5"/>'
    b += '<line x1="418" y1="150" x2="452" y2="152" stroke="#64748b" stroke-width="1.5"/>'
    b += '<line x1="418" y1="158" x2="450" y2="160" stroke="#64748b" stroke-width="1.5"/>'

    # Tiny Elf standing on desk beside books
    b += '<ellipse cx="488" cy="176" rx="18" ry="4" fill="#00000022"/>'
    b += '<path d="M476 144 h24 l4 30 h-32 Z" fill="url(#hs_ch1_elf_coat)" stroke="#052e16" stroke-width="2"/>'
    b += '<circle cx="488" cy="128" r="14" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b += '<circle cx="483" cy="127" r="2" fill="#1e293b"/><circle cx="493" cy="127" r="2" fill="#1e293b"/>'
    b += '<path d="M483 134 q5 4 10 0" stroke="#9a3412" stroke-width="1.6" fill="none"/>'
    # Tall witch-like pointed hat
    b += '<ellipse cx="488" cy="116" rx="22" ry="5" fill="#6b21a8" stroke="#3b0764" stroke-width="2"/>'
    b += '<path d="M474 115 L488 70 L502 115 Z" fill="#7e22ce" stroke="#3b0764" stroke-width="2"/>'
    b += '<rect x="477" y="109" width="22" height="5" fill="#facc15"/>'
    # Giant pencil in elf hand
    b += '<line x1="464" y1="158" x2="508" y2="128" stroke="#f59e0b" stroke-width="5" stroke-linecap="round"/>'
    b += '<polygon points="464,158 456,164 468,162" fill="#1e293b"/>'

    # Right: Cat peeking + A+ Report Card
    b += '<circle cx="578" cy="164" r="22" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b += '<polygon points="562,148 566,130 576,144" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b += '<polygon points="594,148 590,130 580,144" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b += '<circle cx="571" cy="160" r="2.5" fill="#1e293b"/><circle cx="585" cy="160" r="2.5" fill="#1e293b"/>'
    b += '<path d="M575 168 q3 3 6 0" stroke="#7c2d12" stroke-width="1.6" fill="none"/>'
    # A+ Card
    b += '<rect x="618" y="88" width="76" height="84" rx="10" fill="#ffffff" stroke="#16a34a" stroke-width="3"/>'
    b += '<text x="656" y="128" font-size="26" font-weight="700" fill="#16a34a" text-anchor="middle">A+</text>'
    b += '<text x="656" y="154" font-size="11" font-weight="700" fill="#475569" text-anchor="middle">GRADES</text>'
    b += star_poly(686, 86, 12, 5, '#facc15', '#ca8a04')

    # Top badges
    badges = [
        (106, 26, 'Games & Chores', 152, '#1558b0', '#eef5ff'),
        (274, 26, 'Tiny Elf Wish', 142, '#6b3fa0', '#f6f0ff'),
        (444, 26, 'Books & Math', 142, '#b85c00', '#fff6e8'),
        (614, 26, 'Self-Help', 124, '#1f7a3a', '#eefaf0'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += pill(bx, by, lbl, bw, st, st, bg, 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. cat_and_elf.svg
    defs1 = lgrad('hs_ch1_ce_bg', '#faf5ff', '#f3e8ff') + lgrad('hs_ch1_ce_hat', '#9333ea', '#581c87')
    b1 = '<rect x="6" y="6" width="648" height="208" rx="14" fill="url(#hs_ch1_ce_bg)" stroke="#d8b4fe" stroke-width="2"/>'
    b1 += '<line x1="330" y1="22" x2="330" y2="198" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/>'
    # Left panel: Cat + Tiny Man
    b1 += '<ellipse cx="122" cy="176" rx="54" ry="8" fill="#00000014"/>'
    b1 += '<ellipse cx="105" cy="144" rx="34" ry="26" fill="#fb923c" stroke="#9a3412" stroke-width="2.5"/>'
    b1 += '<circle cx="136" cy="126" r="22" fill="#fb923c" stroke="#9a3412" stroke-width="2.5"/>'
    b1 += '<polygon points="122,110 126,90 136,105" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<polygon points="150,110 148,90 138,105" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<circle cx="130" cy="122" r="2.8" fill="#1e293b"/><circle cx="144" cy="122" r="2.8" fill="#1e293b"/>'
    b1 += '<path d="M72 146 Q46 122 58 102" stroke="#ea580c" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # Tiny man on right of left panel
    b1 += '<rect x="196" y="138" width="22" height="32" rx="5" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    b1 += '<circle cx="207" cy="124" r="12" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<ellipse cx="207" cy="113" rx="20" ry="4.5" fill="#581c87"/>'
    b1 += '<path d="M195 112 L207 72 L219 112 Z" fill="url(#hs_ch1_ce_hat)" stroke="#3b0764" stroke-width="2"/>'
    b1 += pill(165, 34, 'Cat Mistook Elf for a Doll', 228, '#6b3fa0', '#6b3fa0', '#ffffff', 13)
    b1 += leader(214, 92, 232, 64, '#6b3fa0')
    b1 += pill(234, 62, 'Tall Witch-like Hat', 152, '#6b3fa0', '#9333ea', '#ffffff', 12)

    # Right panel: Wish Offer
    b1 += star_poly(430, 118, 34, 15, '#fde047', '#ca8a04')
    b1 += '<text x="430" y="123" font-size="13" font-weight="700" fill="#854d0e" text-anchor="middle">WISH</text>'
    b1 += leader(462, 112, 548, 86, '#1558b0')
    b1 += pill(548, 86, 'Grant One Wish', 160, '#1558b0', '#1558b0', '#ffffff', 13)
    b1 += leader(458, 134, 548, 154, '#1f7a3a')
    b1 += pill(548, 154, 'Do All Homework', 170, '#1f7a3a', '#1f7a3a', '#ffffff', 13)
    b1 += pill(495, 34, 'Patrick Rescued the Little Man', 246, '#1558b0', '#1558b0', '#ffffff', 13)
    save('cat_and_elf', 660, 220, b1, defs1)

    # 2. secret_helper.svg
    defs2 = lgrad('hs_ch1_sh_bg', '#f0fdf4', '#dcfce7')
    b2 = '<rect x="6" y="6" width="668" height="198" rx="14" fill="url(#hs_ch1_sh_bg)" stroke="#86efac" stroke-width="2"/>'
    steps = [
        (106, 'Elf Needed Help', 'Dictionary, Math, History', '#b85c00', '#fff6e8'),
        (340, 'Patrick Worked Hard', 'Spellings, Sums & Library', '#1558b0', '#eef5ff'),
        (574, 'Outcome', 'A+ Grades & Responsibility', '#1f7a3a', '#ffffff'),
    ]
    for sx, t1, t2, col, bg in steps:
        b2 += f'<rect x="{sx-90}" y="48" width="180" height="106" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{sx}" y="90" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{esc(t1)}</text>'
        b2 += f'<text x="{sx}" y="120" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">{esc(t2)}</text>'
    for ax in (202, 436):
        b2 += f'<path d="M{ax} 101 H{ax+40}" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
        b2 += f'<polygon points="{ax+44},101 {ax+34},94 {ax+34},108" fill="#15803d"/>'
    b2 += pill(340, 182, 'Patrick Actually Did All the Homework Himself', 360, '#1f7a3a', '#16a34a', '#ffffff', 13)
    save('secret_helper', 680, 210, b2, defs2)

    # 3. Card 1: last_day_grades.svg (320x190)
    defs3 = lgrad('hs_ch1_lg_bg', '#dcfce7', '#bbf7d0')
    b3 = '<rect width="320" height="190" rx="12" fill="url(#hs_ch1_lg_bg)"/>'
    b3 += '<rect x="108" y="34" width="104" height="114" rx="10" fill="#ffffff" stroke="#15803d" stroke-width="3"/>'
    b3 += '<text x="160" y="84" font-size="34" font-weight="700" fill="#15803d" text-anchor="middle">A+</text>'
    b3 += '<line x1="124" y1="106" x2="196" y2="106" stroke="#86efac" stroke-width="4" stroke-linecap="round"/>'
    b3 += '<line x1="124" y1="120" x2="184" y2="120" stroke="#86efac" stroke-width="4" stroke-linecap="round"/>'
    b3 += star_poly(70, 74, 16, 7, '#facc15', '#ca8a04')
    b3 += star_poly(250, 74, 16, 7, '#facc15', '#ca8a04')
    b3 += pill(160, 166, 'Excellent Grades on Last Day', 236, '#1f7a3a', '#15803d', '#ffffff', 12)
    save('last_day_grades', 320, 190, b3, defs3)

    # 4. Card 2: real_doer.svg (320x190)
    defs4 = lgrad('hs_ch1_rd_bg', '#fef9c3', '#fde68a')
    b4 = '<rect width="320" height="190" rx="12" fill="url(#hs_ch1_rd_bg)"/>'
    # Lightbulb + open book
    b4 += '<circle cx="160" cy="68" r="28" fill="#fef08a" stroke="#ca8a04" stroke-width="3"/>'
    b4 += '<path d="M148 92 h24 v14 h-24 Z" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
    b4 += '<path d="M152 68 q8 -14 16 0" stroke="#b45309" stroke-width="3" fill="none"/>'
    for ang in range(-150, -20, 30):
        r1, r2 = 34, 44
        rad = math.radians(ang)
        b4 += f'<line x1="{160+math.cos(rad)*r1:.1f}" y1="{68+math.sin(rad)*r1:.1f}" x2="{160+math.cos(rad)*r2:.1f}" y2="{68+math.sin(rad)*r2:.1f}" stroke="#d97706" stroke-width="3" stroke-linecap="round"/>'
    b4 += pill(160, 146, 'Patrick Did the Work All Along', 240, '#b85c00', '#b45309', '#ffffff', 12)
    save('real_doer', 320, 190, b4, defs4)


def build_icons() -> None:
    # 1. hockey
    save('hockey', 120, 120,
         shadow() + '<path d="M36 22 L64 88 Q68 98 88 94" stroke="#92400e" stroke-width="9" fill="none" stroke-linecap="round"/>'
         '<path d="M64 88 Q68 98 88 94" stroke="#dc2626" stroke-width="9" fill="none" stroke-linecap="round"/>'
         '<ellipse cx="88" cy="100" rx="12" ry="5" fill="#1e293b"/>')

    # 2. basketball
    save('basketball', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="38" fill="url(#hs_ch1_ic_bb)" stroke="#7c2d12" stroke-width="3"/>'
         '<path d="M22 60 H98 M60 22 V98 M34 34 Q60 60 34 86 M86 34 Q60 60 86 86" stroke="#7c2d12" stroke-width="2.4" fill="none"/>',
         rgrad('hs_ch1_ic_bb', '#fb923c', '#c2410c'))

    # 3. nintendo
    save('nintendo', 120, 120,
         shadow() + '<rect x="18" y="38" width="84" height="44" rx="18" fill="url(#hs_ch1_ic_nt)" stroke="#1e293b" stroke-width="3"/>'
         '<path d="M38 50 v20 M28 60 h20" stroke="#e2e8f0" stroke-width="5" stroke-linecap="round"/>'
         '<circle cx="76" cy="54" r="5" fill="#ef4444"/><circle cx="86" cy="66" r="5" fill="#22c55e"/>',
         lgrad('hs_ch1_ic_nt', '#475569', '#1e293b'))

    # 4. homework
    save('homework', 120, 120,
         shadow() + '<rect x="26" y="22" width="58" height="76" rx="6" fill="#ffffff" stroke="#1558b0" stroke-width="3"/>'
         '<line x1="38" y1="42" x2="72" y2="42" stroke="#93c5fd" stroke-width="4" stroke-linecap="round"/>'
         '<line x1="38" y1="56" x2="72" y2="56" stroke="#93c5fd" stroke-width="4" stroke-linecap="round"/>'
         '<line x1="38" y1="70" x2="62" y2="70" stroke="#93c5fd" stroke-width="4" stroke-linecap="round"/>'
         '<path d="M74 88 L96 44 L104 48 L82 92 L72 96 Z" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>')

    # 5. dictionary
    save('dictionary', 120, 120,
         shadow() + '<rect x="26" y="20" width="68" height="82" rx="8" fill="url(#hs_ch1_ic_dc)" stroke="#1e3a8a" stroke-width="3"/>'
         '<rect x="34" y="20" width="8" height="82" fill="#1e40af"/>'
         '<rect x="46" y="38" width="38" height="24" rx="4" fill="#fef08a"/>'
         '<text x="65" y="55" font-size="14" font-weight="700" fill="#1e3a8a" text-anchor="middle">A-Z</text>',
         lgrad('hs_ch1_ic_dc', '#3b82f6', '#1d4ed8'))

    # 6. math
    save('math', 120, 120,
         shadow() + '<rect x="22" y="24" width="76" height="72" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="3"/>'
         '<text x="44" y="54" font-size="22" font-weight="700" fill="#ea580c" text-anchor="middle">+</text>'
         '<text x="76" y="54" font-size="22" font-weight="700" fill="#dc2626" text-anchor="middle">-</text>'
         '<text x="44" y="84" font-size="22" font-weight="700" fill="#1558b0" text-anchor="middle">x</text>'
         '<text x="76" y="84" font-size="22" font-weight="700" fill="#16a34a" text-anchor="middle">=</text>')

    # 7. history
    save('history', 120, 120,
         shadow() + '<rect x="28" y="26" width="64" height="68" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>'
         '<ellipse cx="60" cy="26" rx="34" ry="8" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="94" rx="34" ry="8" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>'
         '<line x1="42" y1="48" x2="78" y2="48" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="42" y1="62" x2="78" y2="62" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="42" y1="76" x2="66" y2="76" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>')

    # 8. library
    save('library', 120, 120,
         shadow() + '<rect x="20" y="86" width="80" height="10" rx="3" fill="#78350f"/>'
         '<rect x="28" y="34" width="16" height="52" rx="3" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
         '<rect x="46" y="26" width="16" height="60" rx="3" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
         '<rect x="64" y="40" width="16" height="46" rx="3" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'
         '<rect x="82" y="30" width="14" height="56" rx="3" fill="#a855f7" stroke="#581c87" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
