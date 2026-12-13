#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 4: Tansen."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch4_'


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


def draw_diya(cx: float, cy: float, scale: float = 1.0) -> str:
    return (
        f'<g transform="translate({cx},{cy}) scale({scale})">'
        '<path d="M-16 6 Q0 20 16 6 L12 0 H-12Z" fill="#b45309" stroke="#78350f" stroke-width="1.5"/>'
        '<path d="M0 -2 Q-7 -12 0 -22 Q7 -12 0 -2Z" fill="#f97316"/>'
        '<path d="M0 -4 Q-3.5 -10 0 -16 Q3.5 -10 0 -4Z" fill="#fde047"/>'
        '</g>'
    )


def draw_note(cx: float, cy: float, col: str = '#7c3aed') -> str:
    return (
        f'<g transform="translate({cx},{cy})">'
        f'<circle cx="0" cy="8" r="4.5" fill="{col}"/>'
        f'<line x1="4" y1="8" x2="4" y2="-10" stroke="{col}" stroke-width="2.5"/>'
        f'<path d="M4 -10 q8 3 8 9" stroke="{col}" stroke-width="2.5" fill="none"/>'
        '</g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fff1f2', '#dbeafe', 1, 0)
        + lgrad('hero_arch', '#fde68a', '#f59e0b')
        + lgrad('hero_tanp', '#b45309', '#78350f')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    # Mughal court arches background
    b += '<rect x="0" y="168" width="720" height="62" fill="#92400e"/>'
    for ax in (90, 270, 450, 630):
        b += f'<path d="M{ax-68} 170 V92 Q{ax} 52 {ax+68} 92 V170Z" fill="none" stroke="url(#{PREFIX}hero_arch)" stroke-width="5" opacity="0.55"/>'
    # Left side: Fire lamps (Raga Deepak)
    b += draw_diya(92, 162, 1.35)
    b += draw_diya(152, 174, 1.1)
    # Center: Tansen playing Tanpura
    b += '<circle cx="348" cy="96" r="14" fill="#fed7aa"/><path d="M324 176 l10 -64 h28 l10 64Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b += '<path d="M332 88 Q348 70 364 88Z" fill="#fde047" stroke="#b45309" stroke-width="1.8"/>'
    # Tanpura across Tansen
    b += f'<ellipse cx="322" cy="146" rx="18" ry="14" fill="url(#{PREFIX}hero_tanp)" stroke="#451a03" stroke-width="2"/>'
    b += '<line x1="334" y1="138" x2="392" y2="96" stroke="#78350f" stroke-width="6" stroke-linecap="round"/>'
    # Musical notes floating
    b += draw_note(288, 88, '#b4232c')
    b += draw_note(406, 84, '#1558b0')
    b += draw_note(438, 108, '#6b3fa0')
    # Right side: Rain cloud + raindrops (Raga Megh)
    b += '<path d="M510 86 Q532 58 564 68 Q592 52 622 70 Q648 72 642 94 H510Z" fill="#64748b" stroke="#334155" stroke-width="2"/>'
    for rx, ry in ((535, 112), (562, 126), (590, 110), (618, 124), (550, 148), (602, 146)):
        b += f'<path d="M{rx} {ry} q-5 9 0 15 q5 -6 0 -15Z" fill="#3b82f6"/>'
    # Pills
    b += pill(125, 30, 'Raga Deepak (Fire)', 160, '#b4232c', '#b4232c', '#fff1f1', 13)
    b += pill(355, 30, 'Tansen: Master Musician', 194, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b += pill(585, 30, 'Raga Megh (Rain)', 156, '#1558b0', '#1558b0', '#eef5ff', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Behat forest (card 280x150)
    d1 = lgrad('bf_bg', '#dcfce7', '#bbf7d0')
    b1 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}bf_bg)"/>'
    b1 += '<rect y="114" width="280" height="36" fill="#4ade80"/>'
    b1 += '<rect x="44" y="66" width="12" height="54" fill="#78350f"/><circle cx="50" cy="56" r="24" fill="#16a34a"/>'
    b1 += '<circle cx="136" cy="76" r="11" fill="#fed7aa"/><path d="M124 120 l4 -32 h16 l4 32Z" fill="#2563eb"/>'
    b1 += '<path d="M188 74 q10 -10 20 0" stroke="#1e293b" stroke-width="2" fill="none"/>'
    b1 += draw_note(172, 62, '#1f7a3a') + draw_note(214, 72, '#1558b0')
    b1 += pill(140, 22, 'Mimicking Forest Sounds', 192, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    save('behat_forest', 280, 150, b1, d1)

    # 2. Tiger prank (card 280x150)
    d2 = lgrad('tp_bg', '#fef3c7', '#fde68a')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}tp_bg)"/>'
    b2 += '<rect x="36" y="48" width="16" height="86" fill="#78350f"/><circle cx="44" cy="46" r="24" fill="#15803d"/>'
    # Young Tansen peeking behind tree roaring
    b2 += '<circle cx="68" cy="96" r="10" fill="#fed7aa"/><text x="108" y="88" font-size="13" font-weight="700" fill="#b4232c" text-anchor="middle">ROAR!</text>'
    # Swami Haridas calm & impressed
    b2 += '<circle cx="204" cy="76" r="12" fill="#fed7aa"/><path d="M188 134 l6 -44 h20 l6 44Z" fill="#f97316"/>'
    b2 += pill(140, 22, 'Swami Haridas Discovers Talent', 238, '#b85c00', '#b85c00', '#ffffff', 11)
    save('tiger_prank', 280, 150, b2, d2)

    # 3. Akbar court (figure 640x200)
    d3 = lgrad('ac_bg', '#fff6e8', '#ffedd5')
    b3 = f'<rect x="6" y="6" width="628" height="188" rx="14" fill="url(#{PREFIX}ac_bg)" stroke="#b85c00" stroke-width="2"/>'
    # Throne + Emperor Akbar
    b3 += '<rect x="44" y="84" width="68" height="90" rx="8" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b3 += '<circle cx="78" cy="76" r="13" fill="#fed7aa"/><path d="M60 156 l6 -64 h24 l6 64Z" fill="#7c3aed"/>'
    b3 += '<path d="M64 68 Q78 52 92 68Z" fill="#facc15" stroke="#92400e" stroke-width="1.5"/>'
    # Tansen playing
    b3 += '<circle cx="210" cy="92" r="12" fill="#fed7aa"/><path d="M194 174 l6 -68 h20 l6 68Z" fill="#dc2626"/>'
    b3 += draw_note(234, 72, '#6b3fa0')
    # Jealous Shaukat Mian plotting on right
    b3 += '<circle cx="332" cy="96" r="12" fill="#fed7aa"/><path d="M316 174 l6 -64 h20 l6 64Z" fill="#334155"/>'
    b3 += leader(78, 60, 490, 56, '#6b3fa0')
    b3 += pill(500, 56, 'Akbar Admires Tansen', 186, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    b3 += leader(344, 96, 490, 114, '#b4232c')
    b3 += pill(500, 114, 'Shaukat Mian Plots Danger', 206, '#b4232c', '#b4232c', '#fff1f1', 12)
    b3 += pill(500, 162, 'Orders Raga Deepak', 178, '#b85c00', '#b85c00', '#ffffff', 12)
    save('akbar_court', 640, 200, b3, d3)

    # 4. Raga Deepak vs Raga Megh duet (figure 640x220)
    d4 = lgrad('rd_l', '#fff1f1', '#ffe4e6') + lgrad('rd_r', '#eef5ff', '#dbeafe')
    b4 = '<rect x="6" y="6" width="628" height="208" rx="14" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    # Left fiery side
    b4 += f'<rect x="18" y="18" width="292" height="184" rx="10" fill="url(#{PREFIX}rd_l)" stroke="#b4232c" stroke-width="2"/>'
    b4 += draw_diya(74, 162, 1.3) + draw_diya(250, 162, 1.3)
    b4 += '<circle cx="162" cy="98" r="14" fill="#fed7aa"/><path d="M142 182 l8 -68 h24 l8 68Z" fill="#dc2626"/>'
    b4 += pill(164, 42, 'Tansen Sings Raga Deepak', 216, '#b4232c', '#b4232c', '#ffffff', 12)
    b4 += pill(164, 186, 'Lamps Light Up + Intense Heat', 236, '#b85c00', '#b85c00', '#fff6e8', 11)
    # Right cooling rain side
    b4 += f'<rect x="330" y="18" width="292" height="184" rx="10" fill="url(#{PREFIX}rd_r)" stroke="#1558b0" stroke-width="2"/>'
    b4 += '<path d="M412 80 Q432 58 462 66 Q492 52 518 68 Q540 70 534 88 H412Z" fill="#64748b"/>'
    for rx, ry in ((435, 102), (468, 112), (498, 100), (522, 114)):
        b4 += f'<path d="M{rx} {ry} q-4 7 0 12 q4 -5 0 -12Z" fill="#2563eb"/>'
    # Saraswati & Rupvati
    b4 += '<circle cx="446" cy="136" r="10" fill="#fed7aa"/><path d="M434 182 l5 -36 h14 l5 36Z" fill="#2563eb"/>'
    b4 += '<circle cx="504" cy="136" r="10" fill="#fed7aa"/><path d="M492 182 l5 -36 h14 l5 36Z" fill="#16a34a"/>'
    b4 += pill(476, 42, 'Saraswati & Rupvati: Raga Megh', 246, '#1558b0', '#1558b0', '#ffffff', 11.5)
    b4 += pill(476, 186, 'Rain Pours & Saves Tansen!', 220, '#1f7a3a', '#1f7a3a', '#ebfbee', 11.5)
    save('raga_duet', 640, 220, b4, d4)


def build_icons() -> None:
    # 1. tansen_tanpura
    save('tansen_tanpura', 120, 120,
         shadow() + '<ellipse cx="48" cy="76" rx="22" ry="18" fill="#b45309" stroke="#451a03" stroke-width="2.5"/>'
         '<line x1="60" y1="64" x2="96" y2="24" stroke="#78350f" stroke-width="7" stroke-linecap="round"/>'
         '<line x1="46" y1="74" x2="94" y2="26" stroke="#fde68a" stroke-width="1.5"/>')
    # 2. swami_haridas
    save('swami_haridas', 120, 120,
         shadow() + '<circle cx="60" cy="40" r="14" fill="#fed7aa" stroke="#78350f" stroke-width="2"/>'
         '<path d="M36 98 l8 -44 h32 l8 44Z" fill="#f97316" stroke="#9a3412" stroke-width="2"/>'
         '<path d="M50 48 q10 12 20 0" fill="#ffffff"/>')
    # 3. tiger_roar
    save('tiger_roar', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="32" fill="#f97316" stroke="#7c2d12" stroke-width="2.5"/>'
         '<circle cx="42" cy="36" r="8" fill="#f97316" stroke="#7c2d12" stroke-width="2"/>'
         '<circle cx="78" cy="36" r="8" fill="#f97316" stroke="#7c2d12" stroke-width="2"/>'
         '<path d="M38 50 h12 M70 50 h12 M54 34 v10 M66 34 v10" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="48" cy="56" r="3" fill="#1e293b"/><circle cx="72" cy="56" r="3" fill="#1e293b"/>'
         '<ellipse cx="60" cy="72" rx="10" ry="7" fill="#fff7ed"/>')
    # 4. emperor_akbar
    save('emperor_akbar', 120, 120,
         shadow() + '<circle cx="60" cy="44" r="14" fill="#fed7aa" stroke="#4c1d95" stroke-width="2"/>'
         '<path d="M40 36 Q60 16 80 36Z" fill="#facc15" stroke="#a16207" stroke-width="2"/>'
         '<circle cx="60" cy="24" r="4" fill="#dc2626"/>'
         '<path d="M34 98 l8 -40 h36 l8 40Z" fill="#7c3aed" stroke="#4c1d95" stroke-width="2"/>')
    # 5. diya_lamp
    save('diya_lamp', 120, 120,
         shadow() + '<path d="M26 72 Q60 100 94 72 L86 60 H34Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M60 58 Q42 38 60 18 Q78 38 60 58Z" fill="#f97316"/>'
         '<path d="M60 54 Q50 40 60 28 Q70 40 60 54Z" fill="#fde047"/>')
    # 6. rain_cloud
    save('rain_cloud', 120, 120,
         shadow() + '<path d="M26 60 Q36 34 58 42 Q76 28 94 46 Q104 54 94 66 H30Z" fill="#64748b" stroke="#334155" stroke-width="2"/>'
         '<path d="M42 76 q-4 9 0 15 q4 -6 0 -15Z M60 80 q-4 9 0 15 q4 -6 0 -15Z M78 76 q-4 9 0 15 q4 -6 0 -15Z" fill="#3b82f6"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
