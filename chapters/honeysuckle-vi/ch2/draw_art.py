#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for Honeysuckle VI Ch 2 (How the Dog Found Himself a New Master?)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'hs_ch2_'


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


def draw_tree(x: float, y: float, h: float = 80, col: str = '#2d6a4f') -> str:
    return (
        f'<rect x="{x-6}" y="{y-h*0.45:.1f}" width="12" height="{h*0.45:.1f}" fill="#78350f"/>'
        f'<circle cx="{x}" cy="{y-h*0.62:.1f}" r="{h*0.32:.1f}" fill="{col}"/>'
        f'<circle cx="{x-14}" cy="{y-h*0.48:.1f}" r="{h*0.24:.1f}" fill="{col}"/>'
        f'<circle cx="{x+14}" cy="{y-h*0.48:.1f}" r="{h*0.24:.1f}" fill="{col}"/>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hs_ch2_hero_sky', '#d8f3dc', '#bae6fd')
        + lgrad('hs_ch2_hero_path', '#fde68a', '#d97706', 1, 0)
        + rgrad('hs_ch2_hero_sun', '#fef08a', '#f59e0b')
    )
    b = '<rect width="720" height="230" fill="url(#hs_ch2_hero_sky)"/>'
    b += '<circle cx="660" cy="48" r="24" fill="url(#hs_ch2_hero_sun)"/>'
    b += '<path d="M0 154 Q180 116 360 146 T720 130 V230 H0Z" fill="#52b788"/>'
    b += '<path d="M0 182 Q210 156 440 180 T720 166 V230 H0Z" fill="#2d6a4f"/>'
    # Winding golden trail
    b += '<path d="M24 212 Q185 168 355 186 T690 170 L708 196 Q510 218 350 206 T40 226 Z" fill="url(#hs_ch2_hero_path)" opacity="0.88"/>'
    # Trees along forest edge
    for tx, ty, th, tc in ((58, 178, 90, '#1b4332'), (138, 166, 80, '#2d6a4f'), (300, 152, 76, '#40916c'), (484, 152, 74, '#2d6a4f')):
        b += draw_tree(tx, ty, th, tc)

    # 1. Dog (left foreground)
    b += '<ellipse cx="105" cy="202" rx="28" ry="6" fill="#00000022"/>'
    b += '<ellipse cx="102" cy="182" rx="22" ry="14" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b += '<circle cx="122" cy="166" r="13" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b += '<ellipse cx="114" cy="162" rx="5" ry="9" fill="#92400e"/>'
    b += '<circle cx="127" cy="164" r="2" fill="#1e293b"/><circle cx="134" cy="168" r="2.5" fill="#1e293b"/>'
    b += '<path d="M80 176 q-12 -14 -4 -22" stroke="#b45309" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
    b += '<line x1="88" y1="192" x2="88" y2="203" stroke="#92400e" stroke-width="4" stroke-linecap="round"/>'
    b += '<line x1="116" y1="192" x2="116" y2="203" stroke="#92400e" stroke-width="4" stroke-linecap="round"/>'

    # 2. Wolf silhouette step 1
    b += '<ellipse cx="222" cy="176" rx="20" ry="12" fill="#64748b" stroke="#334155" stroke-width="2"/>'
    b += '<circle cx="240" cy="162" r="11" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
    b += '<polygon points="233,154 236,142 242,152" fill="#64748b"/><polygon points="242,154 246,142 250,154" fill="#64748b"/>'

    # 3. Bear step 2
    b += '<ellipse cx="348" cy="174" rx="26" ry="18" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
    b += '<circle cx="370" cy="158" r="14" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
    b += '<circle cx="362" cy="146" r="5" fill="#78350f"/><circle cx="378" cy="146" r="5" fill="#78350f"/>'

    # 4. Lion step 3
    b += '<ellipse cx="478" cy="174" rx="26" ry="15" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>'
    b += '<circle cx="500" cy="160" r="18" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
    b += '<circle cx="500" cy="160" r="12" fill="#fbbf24"/>'

    # 5. Human + cozy home on right
    b += '<rect x="614" y="130" width="70" height="58" rx="4" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
    b += '<polygon points="604,132 649,96 694,132" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
    b += '<rect x="640" y="152" width="18" height="36" fill="#92400e"/>'
    # Human figure standing beside cottage
    b += '<circle cx="576" cy="134" r="12" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b += '<rect x="564" y="148" width="24" height="34" rx="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b += '<line x1="570" y1="182" x2="570" y2="202" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'
    b += '<line x1="582" y1="182" x2="582" y2="202" stroke="#1e293b" stroke-width="5" stroke-linecap="round"/>'

    # Top pill progression badges
    badges = [
        (106, 28, '1. Wolf', 102, '#1558b0', '#eef5ff'),
        (254, 28, '2. Bear', 104, '#b85c00', '#fff6e8'),
        (408, 28, '3. Lion', 104, '#b4232c', '#fff1f1'),
        (586, 28, '4. Human (Master)', 166, '#1f7a3a', '#eefaf0'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += pill(bx, by, lbl, bw, st, st, bg, 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. wolf_to_bear.svg
    defs1 = lgrad('hs_ch2_wb_bg', '#fff7ed', '#ffedd5') + lgrad('hs_ch2_wb_bush', '#22c55e', '#15803d')
    b1 = '<rect x="6" y="6" width="648" height="208" rx="14" fill="url(#hs_ch2_wb_bg)" stroke="#fdba74" stroke-width="2"/>'
    # Left: Wolf hiding in bush
    b1 += '<circle cx="110" cy="144" r="32" fill="url(#hs_ch2_wb_bush)" stroke="#14532d" stroke-width="2.5"/>'
    b1 += '<circle cx="146" cy="148" r="28" fill="url(#hs_ch2_wb_bush)" stroke="#14532d" stroke-width="2.5"/>'
    b1 += '<circle cx="82" cy="152" r="24" fill="url(#hs_ch2_wb_bush)" stroke="#14532d" stroke-width="2.5"/>'
    # Wolf eyes & ears peeking
    b1 += '<circle cx="114" cy="138" r="14" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
    b1 += '<polygon points="103,128 106,112 114,125" fill="#64748b"/><polygon points="117,125 124,112 127,128" fill="#64748b"/>'
    b1 += '<circle cx="109" cy="137" r="2.2" fill="#1e293b"/><circle cx="119" cy="137" r="2.2" fill="#1e293b"/>'
    b1 += leader(118, 122, 165, 58, '#15803d')
    b1 += pill(170, 48, 'Wolf Hid in a Bush', 180, '#1f7a3a', '#15803d', '#ffffff', 13)

    # Center Dog watching
    b1 += '<ellipse cx="320" cy="160" rx="26" ry="16" fill="#d97706" stroke="#78350f" stroke-width="2.2"/>'
    b1 += '<circle cx="342" cy="142" r="14" fill="#f59e0b" stroke="#78350f" stroke-width="2.2"/>'
    b1 += '<circle cx="347" cy="140" r="2.2" fill="#1e293b"/>'
    b1 += leader(330, 128, 330, 82, '#b85c00')
    b1 += pill(330, 72, 'Dog Left Wolf for Bear', 196, '#b85c00', '#b85c00', '#ffffff', 13)

    # Right: Large Bear
    b1 += '<ellipse cx="520" cy="144" rx="46" ry="34" fill="#78350f" stroke="#451a03" stroke-width="3"/>'
    b1 += '<circle cx="486" cy="118" r="24" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
    b1 += '<circle cx="472" cy="100" r="8" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
    b1 += '<circle cx="500" cy="100" r="8" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
    b1 += '<circle cx="480" cy="116" r="3" fill="#1e293b"/><circle cx="492" cy="116" r="3" fill="#1e293b"/>'
    b1 += leader(520, 110, 520, 58, '#78350f')
    b1 += pill(520, 48, 'Bear Was Stronger', 176, '#b4232c', '#b4232c', '#ffffff', 13)
    save('wolf_to_bear', 660, 220, b1, defs1)

    # 2. chain_of_masters.svg
    defs2 = lgrad('hs_ch2_cm_bg', '#fef2f2', '#fff1f2')
    b2 = '<rect x="6" y="6" width="668" height="198" rx="14" fill="url(#hs_ch2_cm_bg)" stroke="#fecaca" stroke-width="2"/>'
    nodes = [
        (96, 'Wolf', 'Feared the Bear', '#1558b0', '#eef5ff'),
        (260, 'Bear', 'Feared the Lion', '#b85c00', '#fff6e8'),
        (424, 'Lion', 'Smelled a Human', '#b4232c', '#ffffff'),
        (586, 'Human', 'Strongest Master', '#1f7a3a', '#eefaf0'),
    ]
    for nx, t1, t2, col, bg in nodes:
        b2 += f'<rect x="{nx-68}" y="48" width="136" height="96" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{nx}" y="88" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{esc(t1)}</text>'
        b2 += f'<text x="{nx}" y="116" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">{esc(t2)}</text>'
    for ax in (168, 332, 496):
        b2 += f'<path d="M{ax} 96 H{ax+18}" stroke="#dc2626" stroke-width="3.5" stroke-linecap="round"/>'
        b2 += f'<polygon points="{ax+22},96 {ax+13},90 {ax+13},102" fill="#dc2626"/>'
    b2 += pill(340, 174, 'From Forest Freedom to Faithful Human Companionship', 410, '#b4232c', '#b4232c', '#ffffff', 13)
    save('chain_of_masters', 680, 210, b2, defs2)

    # 3. Card 1: lion_farewell.svg (320x190)
    defs3 = lgrad('hs_ch2_lf_bg', '#fff7ed', '#fed7aa')
    b3 = '<rect width="320" height="190" rx="12" fill="url(#hs_ch2_lf_bg)"/>'
    # Lion backing away left, Dog walking right
    b3 += '<circle cx="88" cy="86" r="28" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
    b3 += '<circle cx="88" cy="86" r="19" fill="#fbbf24"/>'
    b3 += '<circle cx="82" cy="82" r="2.5" fill="#1e293b"/><circle cx="94" cy="82" r="2.5" fill="#1e293b"/>'
    b3 += '<ellipse cx="224" cy="96" rx="22" ry="14" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b3 += '<circle cx="242" cy="82" r="12" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b3 += '<path d="M136 90 H184" stroke="#b85c00" stroke-width="3" stroke-dasharray="5 3"/>'
    b3 += '<polygon points="188,90 178,84 178,96" fill="#b85c00"/>'
    b3 += pill(160, 154, 'Lion Ran Away; Dog Went to Human', 260, '#b85c00', '#b85c00', '#ffffff', 12)
    save('lion_farewell', 320, 190, b3, defs3)

    # 4. Card 2: faithful_friend.svg (320x190)
    defs4 = lgrad('hs_ch2_ff_bg', '#dcfce7', '#bbf7d0')
    b4 = '<rect width="320" height="190" rx="12" fill="url(#hs_ch2_ff_bg)"/>'
    # Human + Dog side by side happily
    b4 += '<circle cx="122" cy="64" r="16" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b4 += '<rect x="106" y="82" width="32" height="42" rx="10" fill="#15803d" stroke="#14532d" stroke-width="2"/>'
    b4 += '<ellipse cx="192" cy="108" rx="22" ry="14" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b4 += '<circle cx="174" cy="92" r="13" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b4 += '<circle cx="170" cy="90" r="2" fill="#1e293b"/>'
    b4 += pill(160, 154, 'Faithful Companion, No Other Master', 264, '#1f7a3a', '#15803d', '#ffffff', 12)
    save('faithful_friend', 320, 190, b4, defs4)


def build_icons() -> None:
    # 1. dog
    save('dog', 120, 120,
         shadow() + '<ellipse cx="58" cy="74" rx="26" ry="18" fill="url(#hs_ch2_ic_dg)" stroke="#78350f" stroke-width="3"/>'
         '<circle cx="78" cy="50" r="18" fill="#f59e0b" stroke="#78350f" stroke-width="3"/>'
         '<ellipse cx="66" cy="48" rx="6" ry="12" fill="#92400e"/>'
         '<circle cx="84" cy="46" r="3" fill="#1e293b"/><circle cx="94" cy="52" r="3.5" fill="#1e293b"/>'
         '<path d="M32 70 q-14 -16 -4 -24" stroke="#b45309" stroke-width="6" fill="none" stroke-linecap="round"/>',
         rgrad('hs_ch2_ic_dg', '#fbbf24', '#d97706'))

    # 2. wolf
    save('wolf', 120, 120,
         shadow() + '<circle cx="60" cy="64" r="30" fill="url(#hs_ch2_ic_wf)" stroke="#334155" stroke-width="3"/>'
         '<polygon points="34,42 42,18 54,38" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<polygon points="86,42 78,18 66,38" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<polygon points="48,74 72,74 60,92" fill="#e2e8f0"/>'
         '<circle cx="48" cy="58" r="3.5" fill="#fbbf24"/><circle cx="72" cy="58" r="3.5" fill="#fbbf24"/>'
         '<circle cx="60" cy="84" r="4" fill="#1e293b"/>',
         rgrad('hs_ch2_ic_wf', '#cbd5e1', '#475569'))

    # 3. bear
    save('bear', 120, 120,
         shadow() + '<circle cx="34" cy="34" r="12" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="86" cy="34" r="12" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="60" cy="62" r="34" fill="url(#hs_ch2_ic_br)" stroke="#451a03" stroke-width="3"/>'
         '<ellipse cx="60" cy="74" rx="15" ry="12" fill="#d9a066"/>'
         '<circle cx="46" cy="54" r="3.5" fill="#1e293b"/><circle cx="74" cy="54" r="3.5" fill="#1e293b"/>'
         '<ellipse cx="60" cy="70" rx="6" ry="4" fill="#1e293b"/>',
         rgrad('hs_ch2_ic_br', '#92400e', '#451a03'))

    # 4. lion
    save('lion', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="38" fill="url(#hs_ch2_ic_ln)" stroke="#78350f" stroke-width="3"/>'
         '<circle cx="60" cy="62" r="24" fill="#fbbf24" stroke="#b45309" stroke-width="2"/>'
         '<circle cx="50" cy="56" r="3" fill="#1e293b"/><circle cx="70" cy="56" r="3" fill="#1e293b"/>'
         '<polygon points="55,66 65,66 60,72" fill="#78350f"/>',
         rgrad('hs_ch2_ic_ln', '#d97706', '#78350f'))

    # 5. human
    save('human', 120, 120,
         shadow() + '<circle cx="60" cy="36" r="18" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         '<path d="M42 32 q18 -18 36 0" fill="#1e293b"/>'
         '<path d="M34 98 C34 66 86 66 86 98 Z" fill="url(#hs_ch2_ic_hm)" stroke="#1e3a8a" stroke-width="2.5"/>',
         lgrad('hs_ch2_ic_hm', '#3b82f6', '#1d4ed8'))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
