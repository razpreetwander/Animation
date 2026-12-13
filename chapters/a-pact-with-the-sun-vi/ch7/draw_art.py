#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 7: A Pact with the Sun."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch7_'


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


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fef3c7', '#bae6fd', 1, 0)
        + lgrad('hero_beam', '#fde047', '#f59e0b', 1, 1)
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    # Radiant Sun + diagonal golden rays parting clouds
    b += '<circle cx="110" cy="68" r="34" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>'
    for k in range(10):
        a = k * math.pi / 5
        b += f'<line x1="{110+math.cos(a)*40:.0f}" y1="{68+math.sin(a)*40:.0f}" x2="{110+math.cos(a)*54:.0f}" y2="{68+math.sin(a)*54:.0f}" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
    # Parting grey clouds
    b += '<path d="M170 62 Q192 38 224 48 Q250 34 276 54 Q292 60 278 74 H176Z" fill="#94a3b8" stroke="#475569" stroke-width="1.8"/>'
    # Golden sunbeams reaching courtyard
    b += f'<polygon points="135,88 380,210 530,210 155,66" fill="url(#{PREFIX}hero_beam)" opacity="0.38"/>'
    # Courtyard floor + open-window sunny room
    b += '<rect x="0" y="176" width="720" height="54" fill="#fde68a"/>'
    b += '<rect x="336" y="88" width="224" height="106" rx="6" fill="#fffbeb" stroke="#92400e" stroke-width="2.5"/>'
    b += '<rect x="360" y="106" width="54" height="44" rx="4" fill="#bae6fd" stroke="#78350f" stroke-width="2"/>'
    b += '<rect x="482" y="106" width="54" height="44" rx="4" fill="#bae6fd" stroke="#78350f" stroke-width="2"/>'
    # Saeeda & glowing smiling mother in courtyard
    b += '<circle cx="426" cy="134" r="12" fill="#fed7aa"/><path d="M412 198 l6 -50 h16 l6 50Z" fill="#22c55e" stroke="#14532d" stroke-width="1.8"/>'
    b += '<circle cx="468" cy="144" r="10" fill="#fed7aa"/><path d="M456 198 l5 -42 h14 l5 42Z" fill="#ec4899" stroke="#831843" stroke-width="1.8"/>'
    # Green potted plant
    b += '<rect x="588" y="168" width="24" height="24" rx="3" fill="#b45309"/><circle cx="600" cy="154" r="18" fill="#16a34a"/>'
    # Pills
    b += pill(210, 28, 'Sunbeams Scatter Clouds', 186, '#b85c00', '#b85c00', '#fff6e8', 13)
    b += pill(430, 28, "Saeeda's Pact with Sun", 184, '#1558b0', '#1558b0', '#eef5ff', 13)
    b += pill(615, 28, 'Fresh Air & Glow', 148, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Dark stuffy room (card 280x150)
    d1 = lgrad('dsr_bg', '#334155', '#1e293b')
    b1 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}dsr_bg)"/>'
    # Closed shuttered window
    b1 += '<rect x="194" y="42" width="52" height="44" fill="#475569" stroke="#0f172a" stroke-width="2"/>'
    b1 += '<line x1="220" y1="42" x2="220" y2="86" stroke="#0f172a" stroke-width="2"/>'
    # Mother sick in bed
    b1 += '<rect x="44" y="92" width="128" height="36" rx="8" fill="#94a3b8"/>'
    b1 += '<circle cx="68" cy="86" r="12" fill="#fed7aa"/>'
    b1 += '<rect x="82" y="84" width="84" height="26" rx="6" fill="#dc2626"/>'
    b1 += pill(140, 22, 'Closed Room: No Sun or Air', 216, '#b4232c', '#b4232c', '#fff1f1', 11.5)
    save('dark_stuffy_room', 280, 150, b1, d1)

    # 2. Specialist advice (card 280x150)
    d2 = lgrad('sa_bg', '#fff1f1', '#fef3c7')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}sa_bg)"/>'
    # Specialist doctor in white coat
    b2 += '<circle cx="88" cy="64" r="13" fill="#fed7aa"/><path d="M70 128 l6 -48 h24 l6 48Z" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    # Bright open window + 8-9 AM sun
    b2 += '<rect x="164" y="54" width="76" height="58" rx="4" fill="#bae6fd" stroke="#78350f" stroke-width="2.5"/>'
    b2 += '<circle cx="202" cy="76" r="14" fill="#fde047" stroke="#f59e0b" stroke-width="1.5"/>'
    b2 += '<text x="202" y="134" font-size="11" font-weight="700" fill="#b85c00" text-anchor="middle">8 to 9 AM Sun</text>'
    b2 += pill(140, 22, 'Specialist: Fresh Air &amp; Sun', 210, '#1558b0', '#1558b0', '#ffffff', 11.5)
    save('specialist_advice', 280, 150, b2, d2)

    # 3. Saeeda pact (figure 640x205)
    d3 = lgrad('sp_bg', '#fff6e8', '#fef3c7')
    b3 = f'<rect x="6" y="6" width="628" height="193" rx="14" fill="url(#{PREFIX}sp_bg)" stroke="#b85c00" stroke-width="2"/>'
    # Evening sun peeking out
    b3 += '<circle cx="116" cy="68" r="28" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>'
    b3 += '<path d="M134 76 Q156 56 184 68 Q206 60 218 80 H134Z" fill="#94a3b8"/>'
    # Little Saeeda looking up in courtyard
    b3 += '<rect x="20" y="156" width="290" height="36" rx="6" fill="#fde68a"/>'
    b3 += '<circle cx="206" cy="112" r="12" fill="#fed7aa"/><path d="M192 164 l6 -40 h16 l6 40Z" fill="#ec4899" stroke="#831843" stroke-width="1.8"/>'
    b3 += '<line x1="196" y1="132" x2="164" y2="108" stroke="#fed7aa" stroke-width="5" stroke-linecap="round"/>'
    b3 += leader(136, 76, 470, 56, '#b85c00')
    b3 += pill(488, 56, 'Saeeda Asks Sun for Help', 206, '#b85c00', '#b85c00', '#ffffff', 12)
    b3 += leader(218, 112, 470, 110, '#1558b0')
    b3 += pill(488, 110, '"Come Tomorrow with Warmth!"', 226, '#1558b0', '#1558b0', '#eef5ff', 11.5)
    b3 += pill(488, 162, 'Sun Agrees: A Pact is Made', 214, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    save('saeeda_pact', 640, 205, b3, d3)

    # 4. Rays pierce clouds (figure 640x215)
    d4 = lgrad('rpc_bg', '#eefaf0', '#dcfce7')
    b4 = f'<rect x="6" y="6" width="628" height="203" rx="14" fill="url(#{PREFIX}rpc_bg)" stroke="#1f7a3a" stroke-width="2"/>'
    # Sun + rays breaking through dark clouds
    b4 += '<circle cx="96" cy="64" r="30" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>'
    b4 += '<path d="M140 74 Q164 46 196 58 Q226 42 252 64 Q276 66 266 88 H144Z" fill="#64748b" stroke="#334155" stroke-width="2"/>'
    b4 += '<polygon points="116,84 276,184 328,184 134,68" fill="#fde047" opacity="0.65"/>'
    # Glowing healthy mother + Saeeda in courtyard
    b4 += '<rect x="18" y="166" width="330" height="32" rx="6" fill="#fde68a"/>'
    b4 += '<circle cx="268" cy="118" r="12" fill="#fed7aa"/><path d="M254 172 l6 -42 h16 l6 42Z" fill="#16a34a"/>'
    b4 += '<circle cx="312" cy="128" r="10" fill="#fed7aa"/><path d="M300 172 l5 -34 h14 l5 34Z" fill="#ec4899"/>'
    b4 += leader(210, 74, 480, 56, '#1f7a3a')
    b4 += pill(496, 56, '"I Promised Saeeda!"', 180, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    b4 += leader(235, 134, 480, 110, '#b85c00')
    b4 += pill(496, 110, 'Warmth Scatters the Clouds', 216, '#b85c00', '#b85c00', '#fff6e8', 12)
    b4 += pill(496, 164, 'Mother Heals &amp; Face Glows', 212, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    save('rays_pierce_clouds', 640, 215, b4, d4)


def build_icons() -> None:
    # 1. sick_mother
    save('sick_mother', 120, 120,
         shadow() + '<rect x="20" y="64" width="80" height="30" rx="6" fill="#94a3b8"/>'
         '<circle cx="38" cy="58" r="11" fill="#fed7aa"/>'
         '<rect x="50" y="58" width="46" height="22" rx="5" fill="#dc2626"/>')
    # 2. specialist
    save('specialist', 120, 120,
         shadow() + '<circle cx="60" cy="40" r="14" fill="#fed7aa" stroke="#1558b0" stroke-width="2"/>'
         '<path d="M36 98 l6 -44 h36 l6 44Z" fill="#ffffff" stroke="#1558b0" stroke-width="2.5"/>'
         '<path d="M48 56 q12 18 24 0" stroke="#dc2626" stroke-width="3" fill="none"/>')
    # 3. jewellery
    save('jewellery', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="24" fill="none" stroke="#eab308" stroke-width="5"/>'
         '<polygon points="60,22 72,34 60,46 48,34" fill="#ec4899" stroke="#831843" stroke-width="2"/>')
    # 4. sunny_room
    save('sunny_room', 120, 120,
         shadow() + '<rect x="24" y="28" width="72" height="64" rx="6" fill="#bae6fd" stroke="#78350f" stroke-width="3"/>'
         '<circle cx="60" cy="54" r="16" fill="#fde047" stroke="#f59e0b" stroke-width="2"/>'
         '<line x1="60" y1="28" x2="60" y2="92" stroke="#78350f" stroke-width="2.5"/>'
         '<line x1="24" y1="60" x2="96" y2="60" stroke="#78350f" stroke-width="2.5"/>')
    # 5. clouds
    save('clouds', 120, 120,
         shadow() + '<path d="M24 68 Q34 38 60 46 Q84 30 96 54 Q106 66 94 78 H32 Q18 78 24 68Z" fill="#94a3b8" stroke="#475569" stroke-width="2.5"/>')
    # 6. sun_rays
    save('sun_rays', 120, 120,
         shadow() + '<circle cx="60" cy="56" r="22" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>'
         + ''.join(
             f'<line x1="{60+math.cos(k*math.pi/4)*28:.1f}" y1="{56+math.sin(k*math.pi/4)*28:.1f}" '
             f'x2="{60+math.cos(k*math.pi/4)*38:.1f}" y2="{56+math.sin(k*math.pi/4)*38:.1f}" '
             f'stroke="#f59e0b" stroke-width="3.5" stroke-linecap="round"/>'
             for k in range(8)
         ))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
