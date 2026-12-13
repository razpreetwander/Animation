#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG scenes, spatial Avyaya charts, and icons for Deepakam VI Ch 9."""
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


def mini_cat(cx: float, cy: float, s: float = 1.0, fur: str = '#f97316',
             stroke: str = '#7c2d12', spotted: bool = False) -> str:
    """Draw a cute cat silhouette at (cx, cy) scaled by s."""
    r = 12 * s
    g = f'<g transform="translate({cx},{cy})">'
    # Tail
    g += f'<path d="M{10*s:.1f} {12*s:.1f} Q{24*s:.1f} {4*s:.1f} {20*s:.1f} {-8*s:.1f}" fill="none" stroke="{fur}" stroke-width="{4.5*s:.1f}" stroke-linecap="round"/>'
    # Body
    g += f'<ellipse cx="0" cy="{10*s:.1f}" rx="{14*s:.1f}" ry="{10*s:.1f}" fill="{fur}" stroke="{stroke}" stroke-width="2"/>'
    if spotted:
        g += f'<circle cx="{-5*s:.1f}" cy="{9*s:.1f}" r="{3.5*s:.1f}" fill="#1e293b"/><circle cx="{5*s:.1f}" cy="{11*s:.1f}" r="{3*s:.1f}" fill="#9a3412"/>'
    # Ears
    g += f'<polygon points="{-10*s:.1f},{-6*s:.1f} {-11*s:.1f},{-19*s:.1f} {-2*s:.1f},{-11*s:.1f}" fill="{fur}" stroke="{stroke}" stroke-width="1.8"/>'
    g += f'<polygon points="{10*s:.1f},{-6*s:.1f} {11*s:.1f},{-19*s:.1f} {2*s:.1f},{-11*s:.1f}" fill="{fur}" stroke="{stroke}" stroke-width="1.8"/>'
    # Head
    g += f'<circle cx="0" cy="{-3*s:.1f}" r="{r:.1f}" fill="{fur}" stroke="{stroke}" stroke-width="2"/>'
    # Eyes & nose
    g += f'<circle cx="{-4*s:.1f}" cy="{-5*s:.1f}" r="{1.8*s:.1f}" fill="#0f172a"/>'
    g += f'<circle cx="{4*s:.1f}" cy="{-5*s:.1f}" r="{1.8*s:.1f}" fill="#0f172a"/>'
    g += f'<polygon points="{-2*s:.1f},{-1*s:.1f} {2*s:.1f},{-1*s:.1f} 0,{1.5*s:.1f}" fill="#ec4899"/>'
    g += '</g>'
    return g


def build_hero() -> None:
    defs = (
        lgrad('deep_ch9_hero_sky', '#fef3c7', '#fde68a')
        + lgrad('deep_ch9_hero_terrace', '#fed7aa', '#fdba74')
        + lgrad('deep_ch9_hero_wall', '#fffbeb', '#fef3c7')
    )
    b = '<rect width="720" height="230" fill="url(#deep_ch9_hero_sky)"/>'
    # Rooftop parapet & terrace floor
    b += '<rect x="0" y="138" width="720" height="92" fill="url(#deep_ch9_hero_terrace)"/>'
    b += '<rect x="0" y="118" width="720" height="22" fill="#fed7aa" stroke="#c2410c" stroke-width="2"/>'
    # Home doorway on left with smiling Grandmother (पितामही)
    b += '<rect x="34" y="68" width="94" height="146" rx="6" fill="url(#deep_ch9_hero_wall)" stroke="#9a3412" stroke-width="2.5"/>'
    b += '<rect x="52" y="88" width="58" height="126" rx="4" fill="#78350f"/>'
    b += '<circle cx="81" cy="126" r="14" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
    b += '<circle cx="81" cy="112" r="8" fill="#e2e8f0"/>'
    b += '<path d="M62 214 l5 -72 h28 l5 72 z" fill="#db2777"/>'
    # Radhika kneeling gently offering milk bowl
    b += '<circle cx="205" cy="126" r="14" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
    b += '<path d="M192 118 q13 -12 26 0" fill="#1e293b"/>'
    b += '<path d="M188 188 l8 -48 h20 l8 48 z" fill="#7c3aed"/>'
    b += '<path d="M214 152 l34 18" stroke="#fed7aa" stroke-width="7" stroke-linecap="round"/>'
    # Milk bowl (क्षीरम्)
    b += '<path d="M254 176 h46 a22 14 0 0 1 -46 0 z" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
    b += '<ellipse cx="277" cy="176" rx="23" ry="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
    # Mother Cat (मार्जारी)
    b += mini_cat(350, 168, 1.35, '#fb923c', '#7c2d12')
    # 4 Kittens: तन्वी, मृद्वी, शबलः, भीमः
    b += mini_cat(438, 184, 0.82, '#fde047', '#854d0e')
    b += mini_cat(496, 186, 0.85, '#f8fafc', '#64748b')
    b += mini_cat(556, 184, 0.88, '#fed7aa', '#7c2d12', spotted=True)
    b += mini_cat(626, 180, 1.05, '#94a3b8', '#334155')
    # Floating badges
    b += pill(212, 32, 'अतिथिदेवो भव', 156, '#b4232c', '#b4232c', '#fff1f2', 13)
    b += pill(412, 32, 'मार्जारी व चत्वारः शावकाः', 202, '#b85c00', '#b85c00', '#fff6e8', 13)
    b += pill(606, 32, 'अव्यय-परिचयः', 150, '#1558b0', '#1558b0', '#eef5ff', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Four Kittens & Mother Cat Character Card
    defs1 = lgrad('deep_ch9_cat_bg', '#fff6e8', '#ffedd5')
    b1 = '<rect x="6" y="6" width="668" height="198" rx="16" fill="url(#deep_ch9_cat_bg)" stroke="#b85c00" stroke-width="2.5"/>'
    b1 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#7c2d12" text-anchor="middle">राधिका के पाँच विशिष्ट अतिथि (मार्जारी और चार शावक)</text>'
    cats = [
        (78, 'मार्जारी', 'माता (बिल्ली)', '#fb923c', '#7c2d12', 1.15, False),
        (209, 'तन्वी', 'आकृति से सुन्दर', '#fde047', '#854d0e', 0.88, False),
        (340, 'मृद्वी', 'छूने पर कोमल', '#ffffff', '#64748b', 0.9, False),
        (471, 'शबलः', 'अनेक रंगों वाला', '#fed7aa', '#7c2d12', 0.92, True),
        (602, 'भीमः', 'कुछ मोटा आकार', '#94a3b8', '#334155', 1.08, False),
    ]
    for cx, name, desc, fur, st, sc, sp in cats:
        b1 += f'<rect x="{cx-58}" y="48" width="116" height="142" rx="12" fill="#ffffff" stroke="#fdba74" stroke-width="2"/>'
        b1 += mini_cat(cx, 100, sc, fur, st, sp)
        b1 += f'<text x="{cx}" y="152" font-size="13.5" font-weight="700" fill="#9a3412" text-anchor="middle">{name}</text>'
        b1 += f'<text x="{cx}" y="174" font-size="10.5" font-weight="500" fill="#334155" text-anchor="middle">{desc}</text>'
    save('kittens_family', 680, 210, b1, defs1)

    # 2. Spatial Avyaya Diagram (बिल्ली और स्थान-सूचक अव्यय)
    defs2 = lgrad('deep_ch9_pos_bg', '#eef5ff', '#dbeafe')
    b2 = '<rect x="6" y="6" width="668" height="258" rx="16" fill="url(#deep_ch9_pos_bg)" stroke="#1558b0" stroke-width="2.5"/>'
    b2 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#1e3a8a" text-anchor="middle">चित्रों से स्थान-सूचक अव्यय (स्थिति और दिशा)</text>'
    cells = [
        (90, 108, 'उपरि / अधः', 'ऊपर / नीचे', 'table_top_under'),
        (256, 108, 'अन्तः / बहिः', 'भीतर / बाहर', 'in_out'),
        (422, 108, 'पुरतः / पृष्ठतः', 'आगे / पीछे', 'front_back'),
        (588, 108, 'वामतः / दक्षिणतः', 'बाएँ / दाएँ', 'left_right'),
    ]
    for cx, cy, t1, t2, kind in cells:
        b2 += f'<rect x="{cx-76}" y="48" width="152" height="200" rx="14" fill="#ffffff" stroke="#60a5fa" stroke-width="2"/>'
        b2 += f'<text x="{cx}" y="72" font-size="13" font-weight="700" fill="#1558b0" text-anchor="middle">{t1}</text>'
        b2 += f'<text x="{cx}" y="90" font-size="11" font-weight="500" fill="#475569" text-anchor="middle">{t2}</text>'
        if kind == 'table_top_under':
            # Table + cat on top + cat under
            b2 += f'<rect x="{cx-46}" y="148" width="92" height="10" rx="3" fill="#92400e"/>'
            b2 += f'<line x1="{cx-36}" y1="158" x2="{cx-36}" y2="218" stroke="#78350f" stroke-width="5"/>'
            b2 += f'<line x1="{cx+36}" y1="158" x2="{cx+36}" y2="218" stroke="#78350f" stroke-width="5"/>'
            b2 += mini_cat(cx, 128, 0.72, '#fb923c', '#7c2d12')
            b2 += mini_cat(cx, 198, 0.72, '#94a3b8', '#334155')
            b2 += pill(cx, 232, 'उपरि ↑ · अधः ↓', 124, '#1558b0', '#93c5fd', '#eff6ff', 10.5)
        elif kind == 'in_out':
            # Basket + cat inside + cat outside
            b2 += f'<rect x="{cx-48}" y="150" width="52" height="44" rx="8" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
            b2 += mini_cat(cx - 22, 162, 0.68, '#fb923c', '#7c2d12')
            b2 += mini_cat(cx + 36, 176, 0.68, '#94a3b8', '#334155')
            b2 += pill(cx, 232, 'अन्तः · बहिः', 120, '#1f7a3a', '#86efac', '#f0fdf4', 10.5)
        elif kind == 'front_back':
            # Box + cat behind peeking + cat in front
            b2 += mini_cat(cx + 18, 146, 0.72, '#94a3b8', '#334155')
            b2 += f'<rect x="{cx-32}" y="148" width="64" height="48" rx="6" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
            b2 += mini_cat(cx - 18, 184, 0.72, '#fb923c', '#7c2d12')
            b2 += pill(cx, 232, 'पुरतः · पृष्ठतः', 124, '#6b3fa0', '#c4b5fd', '#faf5ff', 10.5)
        else:
            # Tree center + left cat + right cat
            b2 += f'<rect x="{cx-5}" y="154" width="10" height="46" fill="#78350f"/>'
            b2 += f'<circle cx="{cx}" cy="144" r="22" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
            b2 += mini_cat(cx - 42, 180, 0.68, '#fb923c', '#7c2d12')
            b2 += mini_cat(cx + 42, 180, 0.68, '#fde047', '#854d0e')
            b2 += pill(cx, 232, 'वामतः · दक्षिणतः', 132, '#b4232c', '#fca5a5', '#fff1f2', 10.5)
    save('avyaya_positions', 680, 270, b2, defs2)

    # 3. Avyaya Invariance Chart (अव्यय का रूप कभी नहीं बदलता)
    defs3 = lgrad('deep_ch9_inv_bg', '#f6f0ff', '#ede9fe')
    b3 = '<rect x="6" y="6" width="628" height="208" rx="16" fill="url(#deep_ch9_inv_bg)" stroke="#6b3fa0" stroke-width="2.5"/>'
    b3 += '<text x="320" y="34" font-size="17" font-weight="700" fill="#4c1d95" text-anchor="middle">अव्यय (अत्र) तीनों लिङ्ग, वचन और विभक्ति में स्थिर रहता है</text>'
    # Central fixed hub "अत्र"
    b3 += '<circle cx="118" cy="118" r="46" fill="#6b3fa0" stroke="#4c1d95" stroke-width="3"/>'
    b3 += '<text x="118" y="114" font-size="22" font-weight="700" fill="#ffffff" text-anchor="middle">अत्र</text>'
    b3 += '<text x="118" y="136" font-size="11" font-weight="500" fill="#ede9fe" text-anchor="middle">(अव्यय = स्थिर)</text>'
    cases = [
        (72, 'वचन-भेद:', 'अत्र बालकः अस्ति  |  अत्र बालकाः सन्ति', '#1558b0'),
        (118, 'लिङ्ग-भेद:', 'अत्र गायकः गायति  |  अत्र गायिका गायति', '#1f7a3a'),
        (164, 'विभक्ति-भेद:', 'अत्र सुधाखण्डेन लेखनम्  |  अत्र गृहेषु स्वच्छता', '#b85c00'),
    ]
    for ry, lbl, sent, col in cases:
        b3 += f'<line x1="164" y1="118" x2="215" y2="{ry}" stroke="{col}" stroke-width="2.5" stroke-dasharray="4 3"/>'
        b3 += f'<rect x="215" y="{ry-17}" width="400" height="34" rx="10" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        b3 += f'<text x="230" y="{ry+4}" font-size="11.5" font-weight="700" fill="{col}">{lbl}</text>'
        b3 += f'<text x="315" y="{ry+4}" font-size="11.5" font-weight="500" fill="#1e293b">{sent}</text>'
    save('avyaya_invariance', 640, 220, b3, defs3)


def build_icons() -> None:
    # 1. mother_cat
    save('mother_cat', 120, 120, shadow() + mini_cat(60, 62, 1.9, '#fb923c', '#7c2d12'))

    # 2. milk_bowl
    save('milk_bowl', 120, 120,
         shadow()
         + '<path d="M24 58 H96 A36 30 0 0 1 24 58 Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="3"/>'
         + '<ellipse cx="60" cy="58" rx="36" ry="9" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>')

    # 3. radhika_care
    save('radhika_care', 120, 120,
         shadow()
         + '<circle cx="60" cy="46" r="18" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         + '<path d="M42 42 q18 -18 36 0" fill="#1e293b"/>'
         + '<circle cx="54" cy="46" r="2.2" fill="#0f172a"/><circle cx="66" cy="46" r="2.2" fill="#0f172a"/>'
         + '<path d="M54 54 q6 5 12 0" fill="none" stroke="#9a3412" stroke-width="2" stroke-linecap="round"/>'
         + '<path d="M38 92 q22 -24 44 0 z" fill="#7c3aed" stroke="#4c1d95" stroke-width="2"/>')

    # 4. grandmother
    save('grandmother', 120, 120,
         shadow()
         + '<circle cx="60" cy="48" r="18" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         + '<circle cx="60" cy="26" r="10" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'
         + '<circle cx="53" cy="48" r="4" fill="none" stroke="#334155" stroke-width="1.8"/>'
         + '<circle cx="67" cy="48" r="4" fill="none" stroke="#334155" stroke-width="1.8"/>'
         + '<path d="M36 92 q24 -24 48 0 z" fill="#db2777" stroke="#831843" stroke-width="2"/>')

    # 5. namaste_guest
    save('namaste_guest', 120, 120,
         shadow()
         + '<path d="M60 24 C46 42 42 64 48 90 H60 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         + '<path d="M60 24 C74 42 78 64 72 90 H60 Z" fill="#fdba74" stroke="#9a3412" stroke-width="2.5"/>'
         + '<circle cx="60" cy="22" r="4" fill="#ef4444"/>')

    # 6. book_avyaya
    save('book_avyaya', 120, 120,
         shadow()
         + '<rect x="28" y="28" width="64" height="68" rx="8" fill="#6b3fa0" stroke="#4c1d95" stroke-width="3"/>'
         + '<rect x="38" y="38" width="44" height="22" rx="4" fill="#ffffff"/>'
         + '<text x="60" y="54" font-size="13" font-weight="700" fill="#4c1d95" text-anchor="middle">अव्यय</text>'
         + '<text x="60" y="80" font-size="11" font-weight="700" fill="#ede9fe" text-anchor="middle">अत्र · तत्र</text>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
