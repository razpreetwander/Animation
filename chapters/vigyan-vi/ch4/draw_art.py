#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 4 (वस्तुओं के समूह बनाना)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".8">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 110, rx: float = 36) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('ch4_hero_bg', '#e7f5ff', '#d0ebff')
        + lgrad('ch4_hero_desk', '#e6b875', '#a86f34')
        + lgrad('ch4_hero_wat', '#74c0fc', '#1971c2')
        + lgrad('ch4_hero_gold', '#ffe066', '#d97706')
        + lgrad('ch4_hero_wood', '#c98a4b', '#7c4d21')
    )
    b = '<rect width="720" height="230" fill="url(#ch4_hero_bg)"/>'
    b += '<rect x="0" y="168" width="720" height="62" fill="url(#ch4_hero_desk)" stroke="#7c4d21" stroke-width="2.5"/>'

    # Left group: Solid wooden block + Shiny brass key + Glass beaker
    b += '<rect x="34" y="128" width="52" height="44" rx="4" fill="url(#ch4_hero_wood)" stroke="#5c3310" stroke-width="2.5"/>'
    b += '<path d="M40 142 H80 M40 156 H80" stroke="#7c4d21" stroke-width="1.5"/>'
    # Metal gold key
    b += '<circle cx="118" cy="144" r="14" fill="url(#ch4_hero_gold)" stroke="#92400e" stroke-width="2.5"/>'
    b += '<circle cx="118" cy="144" r="5" fill="#e7f5ff"/>'
    b += '<path d="M132 144 h36 v10 h-8 v-5 h-8 v5 h-8 v-10Z" fill="url(#ch4_hero_gold)" stroke="#92400e" stroke-width="2"/>'
    # Sparkle
    b += '<path d="M114 114 l3 -8 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3Z" fill="#ffd43b"/>'

    # Center: Transparency light ray test
    b += '<rect x="218" y="114" width="38" height="26" rx="5" fill="#343a40"/>'
    b += '<polygon points="256,118 286,106 286,148 256,136" fill="#ffe066" opacity=".65"/>'
    b += '<rect x="292" y="90" width="12" height="82" rx="3" fill="#a5d8ff" opacity=".75" stroke="#1864ab" stroke-width="2"/>'
    b += '<line x1="306" y1="120" x2="365" y2="120" stroke="#fcc419" stroke-width="3.5" stroke-dasharray="6 4"/>'
    b += '<line x1="306" y1="134" x2="365" y2="134" stroke="#fcc419" stroke-width="3.5" stroke-dasharray="6 4"/>'
    b += '<polygon points="384,110 389,122 402,122 392,130 395,142 384,134 373,142 376,130 366,122 379,122" fill="#f59f00"/>'

    # Right: Archimedes Water Tank with Floating Boat & Sunk Iron Ball
    b += '<rect x="448" y="86" width="236" height="92" rx="10" fill="#ffffff" stroke="#1864ab" stroke-width="3"/>'
    b += '<path d="M452 118 Q490 112 528 118 T606 118 T680 118 V174 H452 Z" fill="url(#ch4_hero_wat)" opacity=".85"/>'
    # Boat floating
    b += '<polygon points="558,118 648,118 634,136 572,136" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
    b += '<polygon points="602,116 602,84 636,110" fill="#fff9db" stroke="#d97706" stroke-width="2"/>'
    # Iron ball sunk at bottom
    b += '<circle cx="502" cy="158" r="14" fill="#495057" stroke="#212529" stroke-width="2.5"/>'
    b += '<circle cx="497" cy="153" r="4" fill="#adb5bd"/>'

    # Top badges
    badges = [
        (115, 34, 'ठोस · द्रव · गैस', '#b85c00', '#fff6e8'),
        (292, 34, 'धातु व कठोरता', '#b4232c', '#fff1f1'),
        (465, 34, 'पारदर्शी · अपारदर्शी', '#6b3fa0', '#f6f0ff'),
        (630, 34, 'तैरना व डूबना', '#1558b0', '#eef5ff'),
    ]
    for bx, by, lbl, st, bg in badges:
        b += pill(bx, by, lbl, len(lbl) * 8.6 + 24, st, st, bg, 13)

    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Three States of Matter (ठोस, द्रव, गैस)
    defs1 = lgrad('ch4_st_wat', '#74c0fc', '#1971c2') + lgrad('ch4_st_wood', '#e9c46a', '#b07d38')
    b1 = '<rect x="6" y="6" width="648" height="188" rx="14" fill="#fff9f0" stroke="#ffd8a8" stroke-width="2"/>'

    # Panel 1: Solid
    b1 += '<rect x="18" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b1 += pill(117, 36, 'ठोस (Solid)', 128, '#b4232c', '#b4232c', '#fff1f1', 13)
    b1 += '<rect x="38" y="62" width="52" height="52" rx="6" fill="url(#ch4_st_wood)" stroke="#7c4d21" stroke-width="2.5"/>'
    for r in range(3):
        for c in range(3):
            b1 += f'<circle cx="{126+c*20}" cy="{70+r*20}" r="8.5" fill="#e03131" stroke="#7f1d1d" stroke-width="1.5"/>'
    b1 += pill(117, 160, 'निश्चित आकार व आयतन', 174, '#1d2330', '#b4232c', '#fff1f1', 11.5)

    # Panel 2: Liquid
    b1 += '<rect x="231" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b1 += pill(330, 36, 'द्रव (Liquid)', 128, '#1558b0', '#1558b0', '#eef5ff', 13)
    b1 += '<path d="M250 60 H304 L298 118 H256 Z" fill="#e7f5ff" stroke="#1864ab" stroke-width="2"/>'
    b1 += '<path d="M253 84 Q277 78 301 84 L297 116 H257 Z" fill="url(#ch4_st_wat)"/>'
    for px, py in ((334, 72), (358, 76), (384, 70), (344, 96), (370, 98), (394, 92), (336, 114), (364, 116), (390, 114)):
        b1 += f'<circle cx="{px}" cy="{py}" r="8" fill="#228be6" stroke="#1864ab" stroke-width="1.5"/>'
    b1 += pill(330, 160, 'अनिश्चित आकार, निश्चित आयतन', 184, '#1d2330', '#1558b0', '#eef5ff', 11)

    # Panel 3: Gas
    b1 += '<rect x="444" y="18" width="198" height="164" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2"/>'
    b1 += pill(543, 36, 'गैस (Gas)', 128, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b1 += '<ellipse cx="484" cy="84" rx="22" ry="26" fill="#e5dbff" stroke="#6b3fa0" stroke-width="2.5"/>'
    b1 += '<line x1="484" y1="110" x2="484" y2="128" stroke="#6b3fa0" stroke-width="2"/>'
    for px, py in ((532, 66), (598, 70), (558, 94), (608, 112), (534, 118)):
        b1 += f'<circle cx="{px}" cy="{py}" r="7.5" fill="#9c36b5" stroke="#5f3dc4" stroke-width="1.5"/>'
        b1 += f'<path d="M{px+9} {py-5} l8 -5" stroke="#6b3fa0" stroke-width="1.8" stroke-linecap="round"/>'
    b1 += pill(543, 160, 'अनिश्चित आकार व आयतन', 180, '#1d2330', '#6b3fa0', '#f6f0ff', 11.5)
    save('states_of_matter', 660, 200, b1, defs1)

    # 2. Hardness vs Softness & Metal Lustre
    defs2 = lgrad('ch4_hl_gold', '#ffe066', '#e67700') + lgrad('ch4_hl_cop', '#ff922b', '#c2410c')
    b2 = '<rect x="6" y="6" width="648" height="183" rx="14" fill="#fff6e8" stroke="#ffd8a8" stroke-width="2"/>'
    # Left: Soft vs Hard
    b2 += '<rect x="18" y="18" width="300" height="159" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    b2 += '<path d="M48 92 Q100 108 152 92 L152 128 H48 Z" fill="#ffe066" stroke="#b45309" stroke-width="2.5"/>'
    b2 += '<path d="M100 58 V94 m-7 -8 l7 8 l7 -8" stroke="#1558b0" stroke-width="3" fill="none"/>'
    b2 += pill(100, 152, 'कोमल (दब जाता है)', 140, '#1558b0', '#1558b0', '#eef5ff', 11.5)
    b2 += '<rect x="184" y="76" width="112" height="46" rx="8" fill="#64748b" stroke="#1e293b" stroke-width="2.5"/>'
    b2 += '<path d="M240 52 V72 m-7 -6 l7 6 l7 -6" stroke="#b4232c" stroke-width="3" fill="none"/>'
    b2 += '<text x="240" y="105" font-size="14" font-weight="700" fill="#fff" text-anchor="middle">लोहा</text>'
    b2 += pill(240, 152, 'कठोर (कठिन)', 124, '#b4232c', '#b4232c', '#fff1f1', 11.5)

    # Right: Lustre in metals
    b2 += '<rect x="334" y="18" width="308" height="159" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2"/>'
    b2 += '<polygon points="366,118 446,118 462,88 382,88" fill="url(#ch4_hl_gold)" stroke="#92400e" stroke-width="2.5"/>'
    b2 += '<rect x="488" y="74" width="126" height="42" rx="10" fill="url(#ch4_hl_cop)" stroke="#7c2d12" stroke-width="2.5"/>'
    for sx, sy in ((395, 68), (465, 62), (566, 58)):
        b2 += f'<path d="M{sx} {sy-10} l2 8 l8 2 l-8 2 l-2 8 l-2 -8 l-8 -2 l8 -2Z" fill="#f59f00"/>'
    b2 += pill(488, 152, 'धातुओं में द्युति (चमक)', 200, '#b85c00', '#b85c00', '#fff6e8', 12.5)
    save('hardness_lustre', 660, 195, b2, defs2)

    # 3. Solubility Test (विलेय बनाम अविलेय)
    defs3 = lgrad('ch4_sol_wat', '#a5d8ff', '#339af0') + lgrad('ch4_sol_mud', '#d0ebff', '#8d6e36')
    b3 = '<rect x="6" y="6" width="648" height="183" rx="14" fill="#eefaf0" stroke="#8ce99a" stroke-width="2"/>'
    # Left: Soluble (Salt in Water)
    b3 += '<rect x="18" y="18" width="300" height="159" rx="12" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b3 += '<path d="M88 54 H176 L168 134 H96 Z" fill="#e7f5ff" stroke="#1864ab" stroke-width="2.5"/>'
    b3 += '<path d="M92 78 H172 L166 132 H98 Z" fill="url(#ch4_sol_wat)"/>'
    b3 += '<path d="M134 32 l48 -14" stroke="#64748b" stroke-width="5" stroke-linecap="round"/>'
    b3 += '<ellipse cx="132" cy="34" rx="14" ry="6" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
    for cx, cy in ((128, 52), (135, 62), (124, 92), (140, 108), (118, 118)):
        b3 += f'<circle cx="{cx}" cy="{cy}" r="2.2" fill="#ffffff"/>'
    b3 += pill(236, 86, 'नमक घुल गया', 112, '#1f7a3a', '#1f7a3a', '#eefaf0', 12)
    b3 += pill(168, 155, 'विलेय (पानी + नमक)', 180, '#1f7a3a', '#1f7a3a', '#ffffff', 12.5)

    # Right: Insoluble (Dust in Water)
    b3 += '<rect x="334" y="18" width="308" height="159" rx="12" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b3 += '<path d="M398 54 H486 L478 134 H406 Z" fill="#e7f5ff" stroke="#1864ab" stroke-width="2.5"/>'
    b3 += '<path d="M402 78 H482 L476 132 H408 Z" fill="url(#ch4_sol_mud)"/>'
    b3 += '<path d="M408 118 H476 L475 132 H409 Z" fill="#7c4d21"/>'
    b3 += '<path d="M444 32 l48 -14" stroke="#64748b" stroke-width="5" stroke-linecap="round"/>'
    b3 += '<ellipse cx="442" cy="34" rx="14" ry="6" fill="#a8713f" stroke="#64748b" stroke-width="2"/>'
    for cx, cy in ((438, 52), (446, 62), (434, 92), (452, 104)):
        b3 += f'<circle cx="{cx}" cy="{cy}" r="2.8" fill="#5c3a1e"/>'
    b3 += pill(556, 86, 'धूल नीचे बैठी', 116, '#b4232c', '#b4232c', '#fff1f1', 12)
    b3 += pill(488, 155, 'अविलेय (पानी + धूल)', 180, '#b4232c', '#b4232c', '#ffffff', 12.5)
    save('solubility_test', 660, 195, b3, defs3)

    # 4. Transparency Comparison (पारदर्शी, पारभासी, अपारदर्शी)
    b4 = '<rect x="6" y="6" width="668" height="188" rx="14" fill="#f6f0ff" stroke="#d0bfff" stroke-width="2"/>'
    panels = [
        (18, '#1558b0', '#eef5ff', 'पारदर्शी', 'काँच · जल · वायु', '#a5d8ff', '0.55', 'full'),
        (238, '#b85c00', '#fff6e8', 'पारभासी', 'बटर पेपर · मोटी काँच', '#ffe066', '0.78', 'partial'),
        (458, '#b4232c', '#fff1f1', 'अपारदर्शी', 'पेपर · धातु · लकड़ी', '#8d5524', '1.0', 'none'),
    ]
    for px, col, bg, title, sub, slab_c, op, mode in panels:
        b4 += f'<rect x="{px}" y="18" width="204" height="164" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        b4 += pill(px + 102, 36, title, 128, col, col, bg, 13)
        # Torch on left
        b4 += f'<rect x="{px+18}" y="82" width="24" height="16" rx="4" fill="#343a40"/>'
        b4 += f'<polygon points="{px+42},85 {px+52},80 {px+52},100 {px+42},95" fill="#ffd43b"/>'
        # Incoming rays
        for ry in (84, 90, 96):
            b4 += f'<line x1="{px+52}" y1="{ry}" x2="{px+92}" y2="{ry}" stroke="#f59f00" stroke-width="2.5"/>'
        # Material slab
        b4 += f'<rect x="{px+94}" y="58" width="18" height="66" rx="3" fill="{slab_c}" opacity="{op}" stroke="{col}" stroke-width="2"/>'
        # Outgoing rays & star
        if mode == 'full':
            for ry in (84, 90, 96):
                b4 += f'<line x1="{px+114}" y1="{ry}" x2="{px+156}" y2="{ry}" stroke="#f59f00" stroke-width="2.5"/>'
            b4 += f'<circle cx="{px+172}" cy="90" r="14" fill="#ffd43b" stroke="#b85c00" stroke-width="2"/>'
        elif mode == 'partial':
            b4 += f'<line x1="{px+114}" y1="90" x2="{px+156}" y2="90" stroke="#f59f00" stroke-width="2" stroke-dasharray="4 4"/>'
            b4 += f'<circle cx="{px+172}" cy="90" r="14" fill="#ffe8cc" opacity=".55" stroke="#d97706" stroke-width="1.5" stroke-dasharray="3 2"/>'
        else:
            b4 += f'<path d="M{px+92} 84 l-14 -12 M{px+92} 96 l-14 12" stroke="#e03131" stroke-width="2" stroke-linecap="round"/>'
            b4 += f'<circle cx="{px+172}" cy="90" r="14" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>'
            b4 += f'<line x1="{px+162}" y1="80" x2="{px+182}" y2="100" stroke="#dc2626" stroke-width="2.5"/>'
        b4 += f'<text x="{px+102}" y="158" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">{sub}</text>'
    save('transparency_compare', 680, 200, b4, '')

    # 5. Archimedes Principle + Ship vs Iron Ball
    defs5 = lgrad('ch4_arch_wat', '#74c0fc', '#1971c2') + lgrad('ch4_arch_ship', '#ef4444', '#991b1b')
    b5 = '<rect x="6" y="6" width="668" height="203" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    # Left panel: Eureka overflow can
    b5 += '<rect x="18" y="18" width="308" height="179" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    # Spring balance
    b5 += '<rect x="108" y="28" width="22" height="36" rx="4" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>'
    b5 += '<line x1="119" y1="64" x2="119" y2="102" stroke="#334155" stroke-width="2.5"/>'
    # Overflow beaker
    b5 += '<path d="M68 82 V160 H170 V106 L192 114 V104 L170 96 V82" fill="none" stroke="#1864ab" stroke-width="3"/>'
    b5 += '<rect x="70" y="102" width="98" height="56" fill="url(#ch4_arch_wat)" opacity=".75"/>'
    # Submerged block
    b5 += '<rect x="98" y="102" width="42" height="38" rx="4" fill="#64748b" stroke="#1e293b" stroke-width="2"/>'
    # Upward force arrow
    b5 += '<path d="M119 152 V142" stroke="#ffffff" stroke-width="3"/>'
    # Spilled water + Catch cup
    b5 += '<path d="M192 110 Q218 114 222 142" stroke="#339af0" stroke-width="4" fill="none" stroke-dasharray="5 3"/>'
    b5 += '<path d="M202 134 H246 L242 162 H206 Z" fill="#e7f5ff" stroke="#1864ab" stroke-width="2"/>'
    b5 += '<rect x="206" y="144" width="36" height="16" fill="url(#ch4_arch_wat)"/>'
    b5 += pill(172, 180, 'भार में आभासी कमी = हटाए गए द्रव का भार', 278, '#1558b0', '#1558b0', '#eef5ff', 11)

    # Right panel: Iron ball sinks vs Ship floats
    b5 += '<rect x="342" y="18" width="320" height="179" rx="12" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b5 += '<rect x="358" y="82" width="288" height="82" rx="8" fill="url(#ch4_arch_wat)" opacity=".82" stroke="#1864ab" stroke-width="2"/>'
    # Sunk iron ball
    b5 += '<circle cx="412" cy="144" r="14" fill="#374151" stroke="#111827" stroke-width="2.5"/>'
    b5 += pill(412, 62, 'लोहे की गेंद डूबी', 120, '#b4232c', '#b4232c', '#fff1f1', 11)
    # Floating ship
    b5 += '<polygon points="498,92 628,92 610,118 516,118" fill="url(#ch4_arch_ship)" stroke="#7f1d1d" stroke-width="2.5"/>'
    b5 += '<rect x="536" y="68" width="54" height="24" rx="4" fill="#ffffff" stroke="#475569" stroke-width="2"/>'
    b5 += '<rect x="556" y="52" width="14" height="16" fill="#475569"/>'
    b5 += pill(566, 180, 'जहाज द्वारा हटाया जल = जहाज का भार', 260, '#1f7a3a', '#1f7a3a', '#eefaf0', 11)
    save('archimedes_principle', 680, 215, b5, defs5)


def build_icons() -> None:
    # 1. glass_cup (काँच)
    save('glass_cup', 120, 120,
         shadow() + '<path d="M34 24 H86 L78 102 Q60 108 42 102 Z" fill="url(#ch4_ic_gl)" stroke="#1864ab" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="24" rx="26" ry="6" fill="#e7f5ff" stroke="#1864ab" stroke-width="2"/>'
         '<line x1="44" y1="36" x2="49" y2="92" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>',
         lgrad('ch4_ic_gl', '#e7f5ff', '#a5d8ff', 1, 0))

    # 2. metal_key (धातुएँ)
    save('metal_key', 120, 120,
         shadow() + '<circle cx="38" cy="58" r="20" fill="url(#ch4_ic_key)" stroke="#92400e" stroke-width="2.5"/>'
         '<circle cx="38" cy="58" r="7" fill="#ffffff"/>'
         '<path d="M58 53 H102 V65 H94 V76 H84 V65 H76 V74 H66 V65 H58 Z" fill="url(#ch4_ic_key)" stroke="#92400e" stroke-width="2.2"/>',
         lgrad('ch4_ic_key', '#ffe066', '#d97706'))

    # 3. plastic_bottle (प्लास्टिक)
    save('plastic_bottle', 120, 120,
         shadow() + '<rect x="49" y="14" width="22" height="14" rx="3" fill="#e03131" stroke="#7f1d1d" stroke-width="2"/>'
         '<path d="M46 28 H74 L84 48 V100 Q84 106 76 106 H44 Q36 106 36 100 V48 Z" fill="url(#ch4_ic_pl)" stroke="#1864ab" stroke-width="2.5"/>'
         '<rect x="38" y="60" width="44" height="24" fill="#fff3bf" stroke="#f59f00" stroke-width="1.5"/>',
         lgrad('ch4_ic_pl', '#d0ebff', '#74c0fc'))

    # 4. paper_sheet (कागज / पेपर)
    save('paper_sheet', 120, 120,
         shadow() + '<polygon points="28,22 76,22 92,38 92,102 28,102" fill="url(#ch4_ic_pap)" stroke="#475569" stroke-width="2.5"/>'
         '<polygon points="76,22 76,38 92,38" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
         '<line x1="40" y1="54" x2="80" y2="54" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="40" y1="68" x2="80" y2="68" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="40" y1="82" x2="68" y2="82" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>',
         lgrad('ch4_ic_pap', '#ffffff', '#f1f5f9'))

    # 5. soil_clod (मृदा)
    save('soil_clod', 120, 120,
         shadow() + '<path d="M18 92 Q28 48 60 44 Q92 48 102 92 Z" fill="url(#ch4_ic_soil)" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="46" cy="74" r="4" fill="#451a03"/><circle cx="72" cy="70" r="5" fill="#451a03"/><circle cx="60" cy="84" r="3.5" fill="#451a03"/>',
         lgrad('ch4_ic_soil', '#b07d38', '#6f4522'))

    # 6. wood_log (लकड़ी)
    save('wood_log', 120, 120,
         shadow() + '<path d="M22 48 H84 Q98 64 84 82 H22 Q10 64 22 48 Z" fill="url(#ch4_ic_wd)" stroke="#5c3310" stroke-width="2.5"/>'
         '<ellipse cx="84" cy="65" rx="11" ry="17" fill="#fde68a" stroke="#5c3310" stroke-width="2.2"/>'
         '<ellipse cx="84" cy="65" rx="5" ry="9" fill="none" stroke="#b45309" stroke-width="1.6"/>',
         lgrad('ch4_ic_wd', '#c98a4b', '#7c4d21'))

    # 7. iron_bar (लोहा)
    save('iron_bar', 120, 120,
         shadow() + '<polygon points="18,78 40,46 102,46 80,78" fill="url(#ch4_ic_fe)" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="18,78 80,78 80,94 18,94" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="80,78 102,46 102,62 80,94" fill="#334155" stroke="#1e293b" stroke-width="2.5"/>',
         lgrad('ch4_ic_fe', '#cbd5e1', '#64748b'))

    # 8. ice_cube (बर्फ का टुकड़ा)
    save('ice_cube', 120, 120,
         shadow() + '<polygon points="28,44 60,26 92,44 60,62" fill="#e7f5ff" stroke="#339af0" stroke-width="2.2"/>'
         '<polygon points="28,44 60,62 60,96 28,78" fill="#a5d8ff" stroke="#339af0" stroke-width="2.2"/>'
         '<polygon points="92,44 60,62 60,96 92,78" fill="#74c0fc" stroke="#1864ab" stroke-width="2.2"/>')

    # 9. alcohol_flask (अल्कोहल)
    save('alcohol_flask', 120, 120,
         shadow() + '<rect x="50" y="18" width="20" height="24" fill="#e7f5ff" stroke="#1864ab" stroke-width="2.2"/>'
         '<path d="M50 42 L26 92 Q24 102 36 102 H84 Q96 102 94 92 L70 42 Z" fill="#f8fafc" stroke="#1864ab" stroke-width="2.5"/>'
         '<path d="M38 72 H82 L90 92 Q92 99 82 99 H38 Q28 99 30 92 Z" fill="url(#ch4_ic_alc)"/>',
         lgrad('ch4_ic_alc', '#f3d9fa', '#ae3ec9'))

    # 10. wind_air (हवा / वायु)
    save('wind_air', 120, 120,
         shadow() + '<path d="M18 46 H74 A12 12 0 1 0 64 30" stroke="#339af0" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M16 64 H92 A12 12 0 1 1 82 80" stroke="#74c0fc" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M28 84 H66 A10 10 0 1 1 56 98" stroke="#1864ab" stroke-width="5" fill="none" stroke-linecap="round"/>')

    # 11. oxygen_tank (ऑक्सीजन)
    save('oxygen_tank', 120, 120,
         shadow() + '<rect x="52" y="16" width="16" height="12" rx="3" fill="#495057"/>'
         '<path d="M40 42 Q40 28 60 28 Q80 28 80 42 V98 Q80 104 72 104 H48 Q40 104 40 98 Z" fill="url(#ch4_ic_o2)" stroke="#1864ab" stroke-width="2.5"/>'
         '<rect x="44" y="54" width="32" height="24" rx="5" fill="#ffffff"/>'
         '<text x="60" y="71" font-size="14" font-weight="700" fill="#1864ab" text-anchor="middle">O2</text>',
         lgrad('ch4_ic_o2', '#74c0fc', '#1971c2'))

    # 12. co2_cloud (कार्बन डाइऑक्साइड)
    save('co2_cloud', 120, 120,
         shadow() + '<path d="M26 78 A18 18 0 0 1 42 48 A22 22 0 0 1 84 48 A16 16 0 0 1 94 78 Z" fill="url(#ch4_ic_co2)" stroke="#475569" stroke-width="2.5"/>'
         '<text x="60" y="70" font-size="14" font-weight="700" fill="#1e293b" text-anchor="middle">CO2</text>',
         lgrad('ch4_ic_co2', '#f1f5f9', '#cbd5e1'))

    # 13. copper_wire (ताँबा)
    save('copper_wire', 120, 120,
         shadow() + '<ellipse cx="60" cy="60" rx="34" ry="26" fill="none" stroke="url(#ch4_ic_cu)" stroke-width="10"/>'
         '<ellipse cx="60" cy="60" rx="26" ry="18" fill="none" stroke="#9a3412" stroke-width="3"/>'
         '<path d="M84 74 L104 94" stroke="#ea580c" stroke-width="6" stroke-linecap="round"/>',
         lgrad('ch4_ic_cu', '#fdba74', '#c2410c'))

    # 14. aluminium_foil (एलुमिनियम)
    save('aluminium_foil', 120, 120,
         shadow() + '<rect x="26" y="42" width="68" height="36" rx="14" fill="url(#ch4_ic_al)" stroke="#64748b" stroke-width="2.5"/>'
         '<ellipse cx="86" cy="60" rx="10" ry="18" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
         '<ellipse cx="86" cy="60" rx="4" ry="8" fill="#64748b"/>',
         lgrad('ch4_ic_al', '#f8fafc', '#94a3b8'))

    # 15. gold_bar (सोना)
    save('gold_bar', 120, 120,
         shadow() + '<polygon points="24,84 42,46 96,46 78,84" fill="url(#ch4_ic_au)" stroke="#92400e" stroke-width="2.5"/>'
         '<polygon points="24,84 78,84 78,96 24,96" fill="#eab308" stroke="#92400e" stroke-width="2.5"/>'
         '<path d="M86 30 l2 6 l6 2 l-6 2 l-2 6 l-2 -6 l-6 -2 l6 -2Z" fill="#ffd43b"/>',
         lgrad('ch4_ic_au', '#fef08a', '#d97706'))

    # 16. butter_paper (बटर पेपर)
    save('butter_paper', 120, 120,
         shadow() + '<polygon points="24,30 82,24 94,92 36,98" fill="url(#ch4_ic_bp)" stroke="#d97706" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="62" rx="18" ry="14" fill="#ffd43b" opacity=".65"/>',
         lgrad('ch4_ic_bp', '#fffbeb', '#fde68a'))

    # 17. thick_glass (मोटी काँच)
    save('thick_glass', 120, 120,
         shadow() + '<polygon points="26,34 80,26 94,40 40,48" fill="#d0ebff" stroke="#1864ab" stroke-width="2"/>'
         '<polygon points="26,34 40,48 40,94 26,80" fill="#74c0fc" stroke="#1864ab" stroke-width="2"/>'
         '<polygon points="40,48 94,40 94,86 40,94" fill="#a5d8ff" opacity=".8" stroke="#1864ab" stroke-width="2.2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
