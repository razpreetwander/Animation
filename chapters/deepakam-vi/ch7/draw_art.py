#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG scenes, grammar charts, and icons for Deepakam VI Ch 7."""
from pathlib import Path
import math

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


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('deep_ch7_hero_sky', '#fff7ed', '#fed7aa')
        + lgrad('deep_ch7_hero_mtn', '#94a3b8', '#475569')
        + lgrad('deep_ch7_hero_plain', '#4ade80', '#15803d')
        + lgrad('deep_ch7_hero_shield', '#fde047', '#ea580c')
    )
    b = '<rect width="720" height="230" fill="url(#deep_ch7_hero_sky)"/>'
    # Radiant morning sun behind Himalayas
    b += '<circle cx="360" cy="126" r="64" fill="#fef08a" opacity="0.65"/>'
    b += '<circle cx="360" cy="126" r="44" fill="#fb923c" opacity="0.85"/>'
    # Mountain peaks
    b += '<polygon points="0,175 110,92 215,175" fill="url(#deep_ch7_hero_mtn)"/>'
    b += '<polygon points="85,112 110,92 135,112 120,118 110,108 98,118" fill="#ffffff"/>'
    b += '<polygon points="150,175 280,78 410,175" fill="#64748b"/>'
    b += '<polygon points="248,102 280,78 312,102 295,109 280,98 264,109" fill="#ffffff"/>'
    b += '<polygon points="340,175 470,84 600,175" fill="url(#deep_ch7_hero_mtn)"/>'
    b += '<polygon points="440,106 470,84 500,106 485,112 470,102 455,112" fill="#ffffff"/>'
    b += '<polygon points="520,175 635,100 720,175" fill="#475569"/>'
    # Green plains
    b += '<path d="M0 162 Q180 142 360 162 T720 156 V230 H0Z" fill="url(#deep_ch7_hero_plain)"/>'
    # Tricolor fluttering banner on left
    b += '<rect x="112" y="68" width="6" height="122" rx="3" fill="#78350f"/>'
    b += '<circle cx="115" cy="66" r="5" fill="#eab308"/>'
    b += '<path d="M118 72 Q155 62 192 72 V86 Q155 76 118 86 Z" fill="#f97316"/>'
    b += '<path d="M118 86 Q155 76 192 86 V100 Q155 90 118 100 Z" fill="#ffffff"/>'
    b += '<path d="M118 100 Q155 90 192 100 V114 Q155 104 118 114 Z" fill="#16a34a"/>'
    b += '<circle cx="155" cy="88" r="5" fill="none" stroke="#1d4ed8" stroke-width="1.8"/>'
    # Golden shield / emblem center
    b += '<path d="M322 118 h76 v36 c0 24 -38 42 -38 42 c0 0 -38 -18 -38 -42 z" fill="url(#deep_ch7_hero_shield)" stroke="#7c2d12" stroke-width="3"/>'
    b += '<text x="360" y="148" font-size="14" font-weight="700" fill="#7c2d12" text-anchor="middle">शौर्यम्</text>'
    b += '<text x="360" y="168" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">धैर्यम्</text>'
    # Silhouettes of united students holding hands on right
    for i, sx in enumerate((535, 575, 615)):
        col = ('#1d4ed8', '#b4232c', '#15803d')[i]
        b += f'<circle cx="{sx}" cy="144" r="9" fill="#fed7aa" stroke="#7c2d12" stroke-width="1.8"/>'
        b += f'<path d="M{sx-10} 184 l4 -28 h12 l4 28 z" fill="{col}"/>'
        b += f'<line x1="{sx-14}" y1="164" x2="{sx+14}" y2="164" stroke="#7c2d12" stroke-width="2.5" stroke-linecap="round"/>'
    # Floating top pills
    b += pill(210, 32, 'शूराः वयं धीराः वयम्', 184, '#b4232c', '#b4232c', '#fff1f2', 13)
    b += pill(415, 32, 'साहस · नीति · जनसेवा', 176, '#1558b0', '#1558b0', '#eef5ff', 13)
    b += pill(606, 32, 'देशभक्तिगीतम्', 136, '#14532d', '#1f7a3a', '#eefaf0', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Five Stanzas Flow (पाँच पदों का क्रमबद्ध भावार्थ)
    defs1 = lgrad('deep_ch7_stanza_bg', '#fff7ed', '#ffedd5')
    b1 = '<rect x="6" y="6" width="668" height="228" rx="16" fill="url(#deep_ch7_stanza_bg)" stroke="#ea580c" stroke-width="2.5"/>'
    b1 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#9a3412" text-anchor="middle">गीत के पाँच पदों की क्रमबद्ध यात्रा</text>'
    steps = [
        (76, 152, '#b4232c', '#fff1f2', 'पद १', 'साहस, गुण', 'और शक्ति'),
        (208, 134, '#b85c00', '#fff6e8', 'पद २', 'दृढ़ संकल्प', 'से जनसेवा'),
        (340, 116, '#6b3fa0', '#f6f0ff', 'पद ३', 'लोभ-छल से', 'मुक्त मन'),
        (472, 98, '#1558b0', '#eef5ff', 'पद ४', 'निर्भय होकर', 'नीति-विजय'),
        (604, 80, '#1f7a3a', '#eefaf0', 'पद ५', 'मंगलमय विजय', 'की प्रार्थना'),
    ]
    for i, (cx, top_y, col, bg, p, l1, l2) in enumerate(steps):
        h = 216 - top_y
        b1 += f'<rect x="{cx-56}" y="{top_y}" width="112" height="{h}" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b1 += f'<rect x="{cx-32}" y="{top_y-14}" width="64" height="24" rx="12" fill="{col}"/>'
        b1 += f'<text x="{cx}" y="{top_y+3}" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{p}</text>'
        b1 += f'<text x="{cx}" y="{top_y+34}" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{l1}</text>'
        b1 += f'<text x="{cx}" y="{top_y+53}" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">{l2}</text>'
        if i < 4:
            nx, nty = steps[i + 1][0], steps[i + 1][1]
            b1 += f'<line x1="{cx+34}" y1="{top_y-4}" x2="{nx-34}" y2="{nty-4}" stroke="#f97316" stroke-width="2.5" stroke-dasharray="4 3"/>'
    save('five_stanzas_flow', 680, 240, b1, defs1)

    # 2. Pratipadika -> Naamapada Diagram
    defs2 = lgrad('deep_ch7_gram_bg', '#eef5ff', '#dbeafe')
    b2 = '<rect x="6" y="6" width="628" height="218" rx="16" fill="url(#deep_ch7_gram_bg)" stroke="#1558b0" stroke-width="2.5"/>'
    b2 += '<text x="320" y="34" font-size="17" font-weight="700" fill="#1e3a8a" text-anchor="middle">प्रातिपदिक (मूल रूप) से नामपद (प्रथमा विभक्ति)</text>'
    rows = [
        (72, 'राम', 'रामः (एकवचन)', 'पुंलिङ्ग अकारान्त', '#1558b0'),
        (114, 'शूर', 'शूरः · शूरौ · शूराः', 'पुंलिङ्ग वचन-भेद', '#1f7a3a'),
        (156, 'कामना', 'कामना · कामने · कामनाः', 'स्त्रीलिङ्ग आकारान्त', '#b4232c'),
        (198, 'समराङ्गण', 'समराङ्गणम् · समराङ्गणे · समराङ्गणानि', 'नपुंसकलिङ्ग', '#6b3fa0'),
    ]
    for ry, root, forms, tag, col in rows:
        b2 += pill(115, ry, root, 130, col, col, '#ffffff', 13)
        b2 += f'<line x1="184" y1="{ry}" x2="236" y2="{ry}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<polygon points="236,{ry-5} 246,{ry} 236,{ry+5}" fill="{col}"/>'
        b2 += pill(375, ry, forms, 250, '#1e293b', col, '#ffffff', 12)
        b2 += pill(556, ry, tag, 114, '#ffffff', col, col, 10.5)
    save('naamapada_pratipadika', 640, 230, b2, defs2)

    # 3. Three Vachanas Visual Chart
    defs3 = lgrad('deep_ch7_vach_bg', '#f6f0ff', '#ede9fe')
    b3 = '<rect x="6" y="6" width="668" height="208" rx="16" fill="url(#deep_ch7_vach_bg)" stroke="#6b3fa0" stroke-width="2.5"/>'
    b3 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#4c1d95" text-anchor="middle">तीनों वचन और सर्वनाम रूप (एक · दो · अनेक)</text>'
    cols = [
        (118, 'एकवचनम् (१)', 'सः · सा · तत्', 'अहम् · त्वम्', '#1558b0', 1),
        (340, 'द्विवचनम् (२)', 'तौ · ते · ते', 'आवाम् · युवाम्', '#1f7a3a', 2),
        (562, 'बहुवचनम् (३+)', 'ते · ताः · तानि', 'वयम् · यूयम्', '#b85c00', 3),
    ]
    for cx, title, l1, l2, col, cnt in cols:
        b3 += f'<rect x="{cx-98}" y="48" width="196" height="150" rx="14" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b3 += f'<text x="{cx}" y="74" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        # Draw 1, 2, or 3 mini figures
        start_x = cx - (cnt - 1) * 14
        for k in range(cnt):
            px = start_x + k * 28
            b3 += f'<circle cx="{px}" cy="98" r="7" fill="{col}"/>'
            b3 += f'<path d="M{px-7} 122 c0 -9 14 -9 14 0 z" fill="{col}"/>'
        b3 += f'<text x="{cx}" y="152" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">{l1}</text>'
        b3 += f'<text x="{cx}" y="176" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{l2}</text>'
    save('sarvanama_vachana', 680, 220, b3, defs3)


def build_icons() -> None:
    # 1. courage_shield
    save('courage_shield', 120, 120,
         shadow()
         + '<path d="M26 28 h68 v38 c0 24 -34 38 -34 38 c0 0 -34 -14 -34 -38 z" fill="url(#deep_ch7_ic_sh)" stroke="#7f1d1d" stroke-width="3"/>'
         + '<polygon points="60,40 65,53 79,53 68,61 72,74 60,66 48,74 52,61 41,53 55,53" fill="#fef08a"/>',
         lgrad('deep_ch7_ic_sh', '#ef4444', '#b91c1c'))

    # 2. steady_lamp
    save('steady_lamp', 120, 120,
         shadow()
         + '<ellipse cx="60" cy="86" rx="28" ry="10" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         + '<path d="M40 72 h40 l-6 14 h-28 z" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
         + '<path d="M60 28 Q76 48 60 68 Q44 48 60 28 Z" fill="#fb923c" stroke="#ea580c" stroke-width="2"/>'
         + '<path d="M60 40 Q67 52 60 63 Q53 52 60 40 Z" fill="#fef08a"/>')

    # 3. helping_hands
    save('helping_hands', 120, 120,
         shadow()
         + '<circle cx="60" cy="54" r="24" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>'
         + '<path d="M48 48 c0 -8 12 -8 12 0 c0 -8 12 -8 12 0 c0 10 -12 18 -12 18 c0 0 -12 -8 -12 -18 z" fill="#ef4444"/>'
         + '<path d="M24 76 q16 -10 34 8 M96 76 q-16 -10 -34 8" stroke="#9a3412" stroke-width="5" fill="none" stroke-linecap="round"/>')

    # 4. pure_heart
    save('pure_heart', 120, 120,
         shadow()
         + '<path d="M60 88 C32 70 24 46 38 34 C48 26 58 34 60 42 C62 34 72 26 82 34 C96 46 88 70 60 88 Z" fill="url(#deep_ch7_ic_ht)" stroke="#9d174d" stroke-width="3"/>'
         + '<circle cx="48" cy="46" r="5" fill="#ffffff" opacity="0.6"/>',
         lgrad('deep_ch7_ic_ht', '#f472b6', '#be185d'))

    # 5. policy_balance
    save('policy_balance', 120, 120,
         shadow()
         + '<line x1="60" y1="26" x2="60" y2="90" stroke="#1e293b" stroke-width="4" stroke-linecap="round"/>'
         + '<rect x="40" y="88" width="40" height="8" rx="4" fill="#475569"/>'
         + '<line x1="26" y1="40" x2="94" y2="40" stroke="#1d4ed8" stroke-width="3.5" stroke-linecap="round"/>'
         + '<path d="M26 40 l-10 26 h20 z M94 40 l-10 26 h20 z" fill="#fde047" stroke="#ca8a04" stroke-width="2"/>')

    # 6. victory_laurel
    save('victory_laurel', 120, 120,
         shadow()
         + '<path d="M38 78 C24 56 32 32 52 26" fill="none" stroke="#16a34a" stroke-width="5" stroke-linecap="round"/>'
         + '<path d="M82 78 C96 56 88 32 68 26" fill="none" stroke="#16a34a" stroke-width="5" stroke-linecap="round"/>'
         + '<circle cx="60" cy="56" r="18" fill="#fef08a" stroke="#ca8a04" stroke-width="3"/>'
         + '<text x="60" y="62" font-size="16" font-weight="700" fill="#854d0e" text-anchor="middle">जय</text>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
