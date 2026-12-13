#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 5: The Monkey and the Crocodile."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch5_'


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


def draw_monkey(cx: float, cy: float, scale: float = 1.0) -> str:
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        '<path d="M-12 10 Q-28 2 -26 -14" stroke="#78350f" stroke-width="4" fill="none" stroke-linecap="round"/>'
        '<ellipse cx="0" cy="8" rx="13" ry="15" fill="#92400e" stroke="#451a03" stroke-width="1.8"/>'
        '<ellipse cx="0" cy="8" rx="7" ry="9" fill="#fde68a"/>'
        '<circle cx="-11" cy="-12" r="5" fill="#92400e" stroke="#451a03" stroke-width="1.5"/>'
        '<circle cx="11" cy="-12" r="5" fill="#92400e" stroke="#451a03" stroke-width="1.5"/>'
        '<circle cx="0" cy="-10" r="11" fill="#92400e" stroke="#451a03" stroke-width="1.8"/>'
        '<ellipse cx="0" cy="-8" rx="8" ry="6.5" fill="#fed7aa"/>'
        '<circle cx="-3.5" cy="-11" r="1.8" fill="#111827"/><circle cx="3.5" cy="-11" r="1.8" fill="#111827"/>'
        '<path d="M-3 -5 q3 3 6 0" stroke="#78350f" stroke-width="1.5" fill="none"/>'
        '</g>'
    )


def draw_croc(cx: float, cy: float, scale: float = 1.0, flip: bool = False, sad: bool = False) -> str:
    sx = -scale if flip else scale
    tear = '<path d="M22 -5 q-3 6 0 10 q3 -4 0 -10Z" fill="#60a5fa"/>' if sad else ''
    return (
        f'<g transform="translate({cx},{cy}) scale({sx},{scale})">'
        '<path d="M-24 2 L-48 -4 L-40 4 L-50 10 L-22 10Z" fill="#15803d" stroke="#14532d" stroke-width="1.6"/>'
        '<ellipse cx="0" cy="4" rx="26" ry="12" fill="#16a34a" stroke="#14532d" stroke-width="1.8"/>'
        '<path d="M22 0 h26 q6 0 6 6 q0 6 -8 6 h-26Z" fill="#22c55e" stroke="#14532d" stroke-width="1.8"/>'
        '<path d="M26 10 l3 -3 l3 3 l3 -3 l3 3 l3 -3" stroke="#ffffff" stroke-width="1.5" fill="none"/>'
        '<circle cx="23" cy="-5" r="4" fill="#ffffff" stroke="#14532d" stroke-width="1.4"/>'
        '<circle cx="24" cy="-5" r="2" fill="#111827"/>'
        + tear +
        '<path d="M-10 14 v7 M12 14 v7" stroke="#14532d" stroke-width="3.2" stroke-linecap="round"/>'
        '</g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#dcfce7', '#fef9c3', 1, 0)
        + lgrad('hero_river', '#60a5fa', '#1d4ed8')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    b += '<circle cx="620" cy="48" r="24" fill="#fde047" stroke="#f59e0b" stroke-width="2"/>'
    # River across bottom-right
    b += f'<path d="M210 156 Q440 132 720 152 V230 H180Z" fill="url(#{PREFIX}hero_river)"/>'
    b += '<path d="M260 182 q36 -8 72 0 M450 198 q44 -8 88 0 M590 178 q30 -6 60 0" stroke="#bfdbfe" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    # Left green river bank & lush fruit tree
    b += '<path d="M0 148 Q160 134 250 230 H0Z" fill="#4ade80" stroke="#15803d" stroke-width="2"/>'
    b += '<path d="M108 210 V92" stroke="#78350f" stroke-width="16" stroke-linecap="round"/>'
    b += '<circle cx="114" cy="76" r="56" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
    for fx, fy in ((82, 62), (144, 68), (104, 46), (132, 92)):
        b += f'<circle cx="{fx}" cy="{fy}" r="7.5" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.5"/>'
    # Monkey in tree + Crocodile swimming with monkey silhouette/scene
    b += draw_monkey(114, 98, 1.05)
    b += draw_croc(445, 178, 1.35, flip=False)
    b += draw_monkey(440, 148, 0.85)
    # Pills
    b += pill(145, 30, 'Fruit Tree Friendship', 168, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    b += pill(375, 30, 'Wicked Heart Plot', 156, '#b4232c', '#b4232c', '#fff1f1', 13)
    b += pill(595, 30, 'Quick Wit Saves Life', 168, '#1558b0', '#1558b0', '#eef5ff', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. River tree (card 280x150)
    d1 = lgrad('rt_bg', '#dcfce7', '#bbf7d0')
    b1 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}rt_bg)"/>'
    b1 += '<path d="M150 112 Q215 104 280 114 V150 H130Z" fill="#3b82f6"/>'
    b1 += '<path d="M0 110 Q100 102 175 150 H0Z" fill="#4ade80"/>'
    b1 += '<rect x="64" y="54" width="14" height="66" fill="#78350f"/><circle cx="72" cy="48" r="32" fill="#16a34a"/>'
    for fx, fy in ((54, 40), (88, 44), (70, 28)):
        b1 += f'<circle cx="{fx}" cy="{fy}" r="5.5" fill="#ef4444"/>'
    b1 += draw_monkey(92, 72, 0.85)
    b1 += pill(140, 22, 'Lonely Monkey in Fruit Tree', 216, '#1f7a3a', '#1f7a3a', '#ffffff', 11.5)
    save('river_tree', 280, 150, b1, d1)

    # 2. Fruit friendship (card 280x150)
    d2 = lgrad('ff_bg', '#eff6ff', '#dbeafe')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}ff_bg)"/>'
    b2 += '<rect y="112" width="280" height="38" fill="#3b82f6"/>'
    b2 += '<path d="M0 108 Q60 104 106 150 H0Z" fill="#4ade80"/>'
    b2 += draw_monkey(68, 86, 0.9)
    b2 += '<circle cx="118" cy="94" r="6" fill="#ef4444"/><circle cx="134" cy="100" r="6" fill="#f59e0b"/>'
    b2 += draw_croc(196, 118, 1.05, flip=True)
    b2 += pill(140, 22, 'Sharing Sweet Fruits Daily', 200, '#1558b0', '#1558b0', '#ffffff', 11.5)
    save('fruit_friendship', 280, 150, b2, d2)

    # 3. Wicked plot (figure 640x200)
    d3 = lgrad('wp_bg', '#fff1f1', '#ffe4e6')
    b3 = f'<rect x="6" y="6" width="628" height="188" rx="14" fill="url(#{PREFIX}wp_bg)" stroke="#b4232c" stroke-width="2"/>'
    b3 += '<rect x="18" y="128" width="604" height="58" rx="8" fill="#bae6fd"/>'
    b3 += draw_croc(142, 134, 1.3, flip=False)
    b3 += draw_croc(296, 134, 1.25, flip=True)
    # Thought bubble with heart
    b3 += '<ellipse cx="290" cy="64" rx="44" ry="26" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b3 += '<path d="M290 76 c-14 -10 -16 -24 -6 -24 c4 0 6 4 6 4 c0 0 2 -4 6 -4 c10 0 8 14 -6 24Z" fill="#dc2626"/>'
    b3 += leader(334, 64, 480, 54, '#b4232c')
    b3 += pill(496, 54, 'Wife Wants Monkey Heart', 206, '#b4232c', '#b4232c', '#ffffff', 12)
    b3 += leader(152, 116, 480, 108, '#b85c00')
    b3 += pill(496, 108, 'Crocodile Reluctant at First', 214, '#b85c00', '#b85c00', '#fff6e8', 12)
    b3 += pill(496, 160, 'Wife Stays Persistent', 180, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    save('wicked_plot', 640, 200, b3, d3)

    # 4. Mid river betrayal (figure 640x200)
    d4 = lgrad('mb_bg', '#fff6e8', '#ffedd5')
    b4 = f'<rect x="6" y="6" width="628" height="188" rx="14" fill="url(#{PREFIX}mb_bg)" stroke="#b85c00" stroke-width="2"/>'
    b4 += '<rect x="18" y="124" width="604" height="62" rx="8" fill="#3b82f6"/>'
    b4 += draw_croc(210, 134, 1.5, flip=False)
    b4 += draw_monkey(205, 102, 0.95)
    b4 += leader(248, 128, 480, 60, '#b85c00')
    b4 += pill(495, 60, 'Swam to Middle of River', 206, '#b85c00', '#b85c00', '#ffffff', 12)
    b4 += leader(205, 86, 480, 114, '#b4232c')
    b4 += pill(495, 114, 'Revealed Wife Evil Plan', 200, '#b4232c', '#b4232c', '#fff1f1', 12)
    b4 += pill(495, 164, 'Monkey Kept Calm & Thought Fast', 236, '#1f7a3a', '#1f7a3a', '#ebfbee', 11.5)
    save('mid_river_betrayal', 640, 200, b4, d4)

    # 5. Clever escape (figure 640x210)
    d5 = lgrad('ce_bg', '#eef5ff', '#dbeafe')
    b5 = f'<rect x="6" y="6" width="628" height="198" rx="14" fill="url(#{PREFIX}ce_bg)" stroke="#1558b0" stroke-width="2"/>'
    b5 += '<rect x="18" y="138" width="604" height="58" rx="8" fill="#3b82f6"/>'
    b5 += '<path d="M18 130 Q120 120 190 196 H18Z" fill="#4ade80"/>'
    b5 += '<rect x="86" y="64" width="16" height="84" fill="#78350f"/><circle cx="94" cy="54" r="38" fill="#16a34a"/>'
    b5 += draw_monkey(94, 68, 1.0)
    b5 += draw_croc(286, 152, 1.35, flip=True, sad=True)
    b5 += leader(110, 68, 480, 56, '#1f7a3a')
    b5 += pill(495, 56, '"Left Heart on the Tree!"', 200, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    b5 += pill(495, 108, 'Monkey Leapt Back Safely', 204, '#1558b0', '#1558b0', '#ffffff', 12)
    b5 += leader(258, 144, 480, 162, '#b4232c')
    b5 += pill(495, 162, 'Crocodile Shed Real Tears', 206, '#b4232c', '#b4232c', '#fff1f1', 12)
    save('clever_escape', 640, 210, b5, d5)


def build_icons() -> None:
    # 1. fruit_tree
    save('fruit_tree', 120, 120,
         shadow() + '<rect x="52" y="62" width="16" height="42" rx="4" fill="#78350f"/>'
         '<circle cx="60" cy="46" r="32" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
         '<circle cx="46" cy="40" r="6" fill="#ef4444"/><circle cx="72" cy="38" r="6" fill="#ef4444"/><circle cx="60" cy="56" r="6" fill="#f59e0b"/>')
    # 2. monkey
    save('monkey', 120, 120,
         shadow() + draw_monkey(60, 64, 1.65))
    # 3. crocodile
    save('crocodile', 120, 120,
         shadow() + draw_croc(64, 68, 1.05, flip=False))
    # 4. croc_wife
    save('croc_wife', 120, 120,
         shadow() + '<path d="M60 88 c-26 -18 -30 -44 -12 -44 c8 0 12 8 12 8 c0 0 4 -8 12 -8 c18 0 14 26 -12 44Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>')
    # 5. river_water
    save('river_water', 120, 120,
         shadow() + '<rect x="18" y="34" width="84" height="58" rx="12" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2.5"/>'
         '<path d="M28 54 q16 -8 32 0 t32 0 M28 72 q16 -8 32 0 t32 0" stroke="#dbeafe" stroke-width="4" fill="none" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
