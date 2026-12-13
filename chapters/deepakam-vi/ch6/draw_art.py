#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG scenes, clocks, diagrams, and icons for Deepakam VI Ch 6."""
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


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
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


def clock_face(cx: float, cy: float, r: float, hour: float, minute: float,
               rim: str = '#1558b0', fill: str = '#ffffff',
               wedge_start: float = None, wedge_end: float = None, wedge_col: str = '#bae6fd') -> str:
    """Draw an analog clock with optional shaded sector. Angles: 12 o'clock = -90 deg."""
    s = f'<circle cx="{cx}" cy="{cy}" r="{r+3}" fill="#00000012"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{rim}" stroke-width="3"/>'
    if wedge_start is not None and wedge_end is not None:
        a1 = math.radians(wedge_start - 90)
        a2 = math.radians(wedge_end - 90)
        x1, y1 = cx + (r - 3) * math.cos(a1), cy + (r - 3) * math.sin(a1)
        x2, y2 = cx + (r - 3) * math.cos(a2), cy + (r - 3) * math.sin(a2)
        large = 1 if (wedge_end - wedge_start) % 360 > 180 else 0
        s += f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r-3},{r-3} 0 {large},1 {x2:.1f},{y2:.1f} Z" fill="{wedge_col}" opacity="0.65"/>'
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        tx1, ty1 = cx + (r - 5) * math.cos(ang), cy + (r - 5) * math.sin(ang)
        tx2, ty2 = cx + (r - 1.5) * math.cos(ang), cy + (r - 1.5) * math.sin(ang)
        w = 2.2 if k % 3 == 0 else 1.2
        s += f'<line x1="{tx1:.1f}" y1="{ty1:.1f}" x2="{tx2:.1f}" y2="{ty2:.1f}" stroke="#475569" stroke-width="{w}"/>'
    h_ang = math.radians(((hour % 12) + minute / 60.0) * 30 - 90)
    m_ang = math.radians(minute * 6 - 90)
    hx, hy = cx + r * 0.52 * math.cos(h_ang), cy + r * 0.52 * math.sin(h_ang)
    mx, my = cx + r * 0.78 * math.cos(m_ang), cy + r * 0.78 * math.sin(m_ang)
    s += f'<line x1="{cx}" y1="{cy}" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#1e293b" stroke-width="3.2" stroke-linecap="round"/>'
    s += f'<line x1="{cx}" y1="{cy}" x2="{mx:.1f}" y2="{my:.1f}" stroke="{rim}" stroke-width="2.2" stroke-linecap="round"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="3.2" fill="#dc2626"/>'
    return s


def build_hero() -> None:
    defs = (
        lgrad('deep_ch6_hero_sky', '#ffedd5', '#fde68a')
        + lgrad('deep_ch6_hero_hill1', '#86efac', '#22c55e')
        + lgrad('deep_ch6_hero_hill2', '#4ade80', '#15803d')
        + rgrad('deep_ch6_hero_sun', '#fef08a', '#f97316')
    )
    b = '<rect width="720" height="230" fill="url(#deep_ch6_hero_sky)"/>'
    # Sunrise & soft rays
    b += '<circle cx="115" cy="96" r="56" fill="#fed7aa" opacity="0.55"/>'
    b += '<circle cx="115" cy="96" r="38" fill="url(#deep_ch6_hero_sun)"/>'
    for k in range(12):
        a = k * math.pi / 6
        b += (
            f'<line x1="{115 + math.cos(a)*44:.1f}" y1="{96 + math.sin(a)*44:.1f}" '
            f'x2="{115 + math.cos(a)*58:.1f}" y2="{96 + math.sin(a)*58:.1f}" '
            'stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
        )
    # Hills & morning path
    b += '<path d="M0 148 Q160 105 340 142 T720 128 V230 H0Z" fill="url(#deep_ch6_hero_hill1)"/>'
    b += '<path d="M0 175 Q240 145 480 176 T720 162 V230 H0Z" fill="url(#deep_ch6_hero_hill2)"/>'
    b += '<path d="M310 230 Q345 190 365 170 Q395 190 435 230Z" fill="#fde68a" opacity="0.85"/>'
    # Home on left hill
    b += '<rect x="195" y="128" width="76" height="52" rx="4" fill="#fff7ed" stroke="#9a3412" stroke-width="2.5"/>'
    b += '<polygon points="186,130 233,96 280,130" fill="#ea580c" stroke="#9a3412" stroke-width="2.5"/>'
    b += '<rect x="223" y="150" width="20" height="30" rx="2" fill="#92400e"/>'
    b += '<rect x="203" y="140" width="14" height="14" rx="2" fill="#bae6fd" stroke="#0369a1" stroke-width="1.5"/>'
    # Central 5:00 Clock
    b += clock_face(360, 118, 46, 5, 0, rim='#b4232c', fill='#fffbeb')
    b += pill(360, 180, 'पञ्चवादनम् (५:००)', 152, '#b4232c', '#b4232c', '#fff1f2', 13)
    # Study desk & books on right + copper water pot
    b += '<rect x="470" y="152" width="120" height="10" rx="4" fill="#92400e"/>'
    b += '<rect x="485" y="128" width="46" height="24" rx="4" fill="#ffffff" stroke="#1558b0" stroke-width="2.5"/>'
    b += '<line x1="508" y1="128" x2="508" y2="152" stroke="#1558b0" stroke-width="2"/>'
    b += '<path d="M555 152 h26 l-4 -24 h-18 z" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b += '<ellipse cx="568" cy="128" rx="9" ry="3.5" fill="#7dd3fc" stroke="#78350f" stroke-width="1.5"/>'
    # School building silhouette far right
    b += '<rect x="612" y="118" width="78" height="58" rx="5" fill="#eff6ff" stroke="#1e40af" stroke-width="2.5"/>'
    b += '<polygon points="606,120 651,92 696,120" fill="#2563eb" stroke="#1e40af" stroke-width="2"/>'
    b += '<rect x="641" y="146" width="20" height="30" fill="#60a5fa" stroke="#1e40af" stroke-width="1.5"/>'
    # Floating top pills
    b += pill(228, 32, 'अहं प्रातः उत्तिष्ठामि', 176, '#14532d', '#1f7a3a', '#eefaf0', 13)
    b += pill(415, 32, 'योगासनम् · स्वाध्यायः', 172, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b += pill(598, 32, 'दिनचर्या व शिष्टाचारः', 174, '#b85c00', '#b85c00', '#fff6e8', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. 9-slot Morning Routine Clocks Grid
    defs1 = lgrad('deep_ch6_daily_bg', '#f0fdf4', '#dcfce7')
    b1 = '<rect x="6" y="6" width="668" height="318" rx="16" fill="url(#deep_ch6_daily_bg)" stroke="#16a34a" stroke-width="2.5"/>'
    b1 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#14532d" text-anchor="middle">प्रातःकालीन दिनचर्या — समयचक्रम्</text>'
    slots = [
        (5, 0, '५:०० · पञ्चवादने', 'उठना व प्रणाम', '#1558b0'),
        (5, 15, '५:१५ · सपाद-पञ्चवादने', 'शौच, दन्तधावन', '#1f7a3a'),
        (5, 30, '५:३० · सार्ध-पञ्चवादने', 'सूर्य-नमस्कार, योग', '#b85c00'),
        (6, 0, '६:०० · षड्वादने', 'स्वाध्यायः', '#6b3fa0'),
        (6, 30, '६:३० · सार्ध-षड्वादने', 'परिसर-स्वच्छता', '#1f7a3a'),
        (6, 45, '६:४५ · पादोन-सप्तवादने', 'स्नानम्', '#1558b0'),
        (7, 0, '७:०० · सप्तवादने', 'प्रार्थना, गीतापाठ', '#b4232c'),
        (7, 30, '७:३० · सार्ध-सप्तवादने', 'प्रातराशः (नाश्ता)', '#b85c00'),
        (8, 0, '८:०० · अष्टवादने', 'विद्यालय गमनम्', '#6b3fa0'),
    ]
    for idx, (hr, mn, lbl, act, col) in enumerate(slots):
        r = idx // 3
        c = idx % 3
        cx = 118 + c * 222
        cy = 86 + r * 92
        b1 += f'<rect x="{cx-98}" y="{cy-38}" width="196" height="82" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        b1 += clock_face(cx - 64, cy + 3, 25, hr, mn, rim=col)
        b1 += f'<text x="{cx+22}" y="{cy-6}" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{lbl}</text>'
        b1 += f'<text x="{cx+22}" y="{cy+16}" font-size="11.5" font-weight="500" fill="#1e293b" text-anchor="middle">{act}</text>'
    save('daily_timeline', 680, 330, b1, defs1)

    # 2. Clock Fractions: वादनम्, सपाद-, सार्ध-, पादोन-
    defs2 = lgrad('deep_ch6_frac_bg', '#eff6ff', '#dbeafe')
    b2 = '<rect x="6" y="6" width="668" height="228" rx="16" fill="url(#deep_ch6_frac_bg)" stroke="#2563eb" stroke-width="2.5"/>'
    b2 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#1e3a8a" text-anchor="middle">संस्कृत घड़ी के चार मुख्य नियम</text>'
    fracs = [
        (92, 6, 0, None, None, '#ffffff', '#1558b0', 'वादनम् (ठीक)', '६:०० = षड्वादनम्'),
        (257, 6, 15, 0, 90, '#93c5fd', '#1f7a3a', 'सपाद- (+१५ मि.)', '६:१५ = सपाद-षड्वादनम्'),
        (422, 6, 30, 0, 180, '#86efac', '#b85c00', 'सार्ध- (+३० मि.)', '६:३० = सार्ध-षड्वादनम्'),
        (587, 6, 45, 270, 360, '#fdba74', '#b4232c', 'पादोन- (-१५ मि.)', '६:४५ = पादोन-सप्तवादनम्'),
    ]
    for cx, hr, mn, ws, we, wc, col, t1, t2 in fracs:
        b2 += f'<rect x="{cx-76}" y="48" width="152" height="170" rx="14" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += clock_face(cx, 108, 44, hr, mn, rim=col, wedge_start=ws, wedge_end=we, wedge_col=wc)
        b2 += f'<text x="{cx}" y="176" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{t1}</text>'
        b2 += f'<text x="{cx}" y="198" font-size="11.5" font-weight="500" fill="#1e293b" text-anchor="middle">{t2}</text>'
    save('clock_fractions', 680, 240, b2, defs2)

    # 3. 12 Hours Wheel (एकवादनम् to द्वादशवादनम्)
    defs3 = lgrad('deep_ch6_wheel_bg', '#faf5ff', '#f3e8ff')
    b3 = '<rect x="6" y="6" width="668" height="278" rx="16" fill="url(#deep_ch6_wheel_bg)" stroke="#7c3aed" stroke-width="2.5"/>'
    b3 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#581c87" text-anchor="middle">१ से १२ तक पूरे घंटों के संस्कृत रूप</text>'
    hours = [
        (1, 'एकवादनम्'), (2, 'द्विवादनम्'), (3, 'त्रिवादनम्'), (4, 'चतुर्वादनम्'),
        (5, 'पञ्चवादनम्'), (6, 'षड्वादनम्'), (7, 'सप्तवादनम्'), (8, 'अष्टवादनम्'),
        (9, 'नववादनम्'), (10, 'दशवादनम्'), (11, 'एकादशवादनम्'), (12, 'द्वादशवादनम्'),
    ]
    deva = ['१', '२', '३', '४', '५', '६', '७', '८', '९', '१०', '११', '१२']
    cx, cy = 340, 158
    b3 += f'<circle cx="{cx}" cy="{cy}" r="66" fill="#ffffff" stroke="#7c3aed" stroke-width="3"/>'
    b3 += f'<text x="{cx}" y="{cy-4}" font-size="14" font-weight="700" fill="#6b3fa0" text-anchor="middle">इदानीं कः</text>'
    b3 += f'<text x="{cx}" y="{cy+16}" font-size="14" font-weight="700" fill="#6b3fa0" text-anchor="middle">समयः?</text>'
    for idx, (num, name) in enumerate(hours):
        ang = math.radians(num * 30 - 90)
        rx = cx + 114 * math.cos(ang)
        ry = cy + 94 * math.sin(ang)
        # Adjust horizontal pills nicely left/right
        px = cx + (178 if math.cos(ang) > 0.25 else (-178 if math.cos(ang) < -0.25 else 0))
        if num in (12, 6):
            px = cx
            py = cy - 98 if num == 12 else cy + 98
        elif num in (1, 11):
            py = cy - 82
            px = cx + (148 if num == 1 else -148)
        elif num in (2, 10):
            py = cy - 42
            px = cx + (212 if num == 2 else -212)
        elif num in (3, 9):
            py = cy
            px = cx + (225 if num == 3 else -225)
        elif num in (4, 8):
            py = cy + 42
            px = cx + (212 if num == 4 else -212)
        else:
            py = cy + 82
            px = cx + (148 if num == 5 else -148)
        ix, iy = cx + 52 * math.cos(ang), cy + 52 * math.sin(ang)
        b3 += f'<text x="{ix:.1f}" y="{iy+4:.1f}" font-size="11" font-weight="700" fill="#4c1d95" text-anchor="middle">{deva[idx]}</text>'
        b3 += f'<line x1="{cx+66*math.cos(ang):.1f}" y1="{cy+66*math.sin(ang):.1f}" x2="{px:.1f}" y2="{py:.1f}" stroke="#c4b5fd" stroke-width="1.6" stroke-dasharray="3 3"/>'
        b3 += pill(px, py, f'{deva[idx]} · {name}', 132, '#4c1d95', '#7c3aed', '#ffffff', 11)
    save('twelve_hours_wheel', 680, 290, b3, defs3)

    # 4. Indian Astronomical Timekeeping (भारतीय समय-यन्त्र)
    defs4 = lgrad('deep_ch6_yantra_bg', '#fff7ed', '#ffedd5')
    b4 = '<rect x="6" y="6" width="628" height="198" rx="16" fill="url(#deep_ch6_yantra_bg)" stroke="#ea580c" stroke-width="2.5"/>'
    b4 += '<text x="320" y="34" font-size="16" font-weight="700" fill="#9a3412" text-anchor="middle">भारतीय ज्ञान-परम्परा में समय के प्राचीन यन्त्र</text>'
    # Card 1: Konark Sun Wheel
    b4 += '<rect x="24" y="48" width="186" height="140" rx="12" fill="#ffffff" stroke="#d97706" stroke-width="2"/>'
    b4 += '<circle cx="117" cy="106" r="38" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
    b4 += '<circle cx="117" cy="106" r="10" fill="#b45309"/>'
    for k in range(8):
        a = k * math.pi / 4
        b4 += f'<line x1="117" y1="106" x2="{117+38*math.cos(a):.1f}" y2="{106+38*math.sin(a):.1f}" stroke="#92400e" stroke-width="2"/>'
    b4 += '<text x="117" y="164" font-size="12" font-weight="700" fill="#9a3412" text-anchor="middle">कोणार्क सूर्यमन्दिर चक्र</text>'
    # Card 2: Jaipur Ghatikayantra
    b4 += '<rect x="227" y="48" width="186" height="140" rx="12" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>'
    b4 += '<path d="M275 94 h90 v38 a45 20 0 0 1 -90 0 z" fill="#bae6fd" stroke="#1d4ed8" stroke-width="2.5"/>'
    b4 += '<ellipse cx="320" cy="94" rx="45" ry="12" fill="#e0f2fe" stroke="#1d4ed8" stroke-width="2"/>'
    b4 += '<path d="M302 104 h36 l-6 18 h-24 z" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
    b4 += '<text x="320" y="164" font-size="12" font-weight="700" fill="#1e40af" text-anchor="middle">जयपुर घटिकायन्त्र</text>'
    # Card 3: Delhi Mishrayantra
    b4 += '<rect x="430" y="48" width="186" height="140" rx="12" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b4 += '<polygon points="465,138 523,72 581,138" fill="#fecdd3" stroke="#9f1239" stroke-width="2.5"/>'
    b4 += '<path d="M475 128 Q523 102 571 128" fill="none" stroke="#be123c" stroke-width="3"/>'
    b4 += '<line x1="523" y1="72" x2="523" y2="138" stroke="#9f1239" stroke-width="2"/>'
    b4 += '<text x="523" y="164" font-size="12" font-weight="700" fill="#9f1239" text-anchor="middle">दिल्ली मिश्रयन्त्र</text>'
    save('indian_sundial', 640, 210, b4, defs4)


def build_icons() -> None:
    # 1. sunrise_wake (उत्तिष्ठामि)
    save('sunrise_wake', 120, 120,
         shadow()
         + '<path d="M20 82 H100" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
         + '<path d="M32 82 A28 28 0 0 1 88 82 Z" fill="url(#deep_ch6_ic_sun)" stroke="#ea580c" stroke-width="2.5"/>'
         + '<line x1="60" y1="36" x2="60" y2="48" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
         + '<line x1="32" y1="48" x2="40" y2="56" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
         + '<line x1="88" y1="48" x2="80" y2="56" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>',
         lgrad('deep_ch6_ic_sun', '#fef08a', '#f97316'))

    # 2. warm_water (उषःपानम्)
    save('warm_water', 120, 120,
         shadow()
         + '<path d="M36 42 H84 L78 92 H42 Z" fill="url(#deep_ch6_ic_wat)" stroke="#0369a1" stroke-width="3"/>'
         + '<ellipse cx="60" cy="42" rx="24" ry="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2"/>'
         + '<path d="M48 28 q4 -8 0 -14 M60 26 q4 -8 0 -14 M72 28 q4 -8 0 -14" stroke="#94a3b8" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
         lgrad('deep_ch6_ic_wat', '#bae6fd', '#38bdf8'))

    # 3. brush_wash (दन्तधावनम्)
    save('brush_wash', 120, 120,
         shadow()
         + '<rect x="24" y="64" width="74" height="14" rx="7" transform="rotate(-18 60 70)" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         + '<rect x="66" y="42" width="26" height="16" rx="3" transform="rotate(-18 78 50)" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
         + '<path d="M70 42 q10 -10 22 -4" stroke="#38bdf8" stroke-width="5" fill="none" stroke-linecap="round"/>')

    # 4. surya_yoga (योगासनम्)
    save('surya_yoga', 120, 120,
         shadow()
         + '<circle cx="60" cy="34" r="10" fill="#fdba74" stroke="#9a3412" stroke-width="2.5"/>'
         + '<path d="M60 44 v24 M60 54 l-18 -14 M60 54 l18 -14 M42 86 l18 -18 l18 18" stroke="#ea580c" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    # 5. book_study (स्वाध्यायम्)
    save('book_study', 120, 120,
         shadow()
         + '<path d="M20 40 Q40 34 60 44 Q80 34 100 40 V86 Q80 80 60 90 Q40 80 20 86 Z" fill="#fffbeb" stroke="#1d4ed8" stroke-width="3"/>'
         + '<line x1="60" y1="44" x2="60" y2="90" stroke="#1d4ed8" stroke-width="2.5"/>'
         + '<line x1="30" y1="56" x2="52" y2="59" stroke="#64748b" stroke-width="2"/>'
         + '<line x1="30" y1="68" x2="52" y2="71" stroke="#64748b" stroke-width="2"/>'
         + '<line x1="68" y1="59" x2="90" y2="56" stroke="#64748b" stroke-width="2"/>'
         + '<line x1="68" y1="71" x2="90" y2="68" stroke="#64748b" stroke-width="2"/>')

    # 6. school_bag (विद्यालयः)
    save('school_bag', 120, 120,
         shadow()
         + '<rect x="32" y="38" width="56" height="54" rx="12" fill="url(#deep_ch6_ic_bag)" stroke="#7f1d1d" stroke-width="3"/>'
         + '<path d="M46 38 v-10 a14 14 0 0 1 28 0 v10" fill="none" stroke="#7f1d1d" stroke-width="3.5"/>'
         + '<rect x="40" y="60" width="40" height="22" rx="6" fill="#fecdd3" stroke="#9f1239" stroke-width="2"/>',
         lgrad('deep_ch6_ic_bag', '#ef4444', '#b91c1c'))

    # 7. namaste_hands (प्रणाम / शिष्टाचार)
    save('namaste_hands', 120, 120,
         shadow()
         + '<path d="M60 24 C48 40 42 62 48 88 L60 88 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         + '<path d="M60 24 C72 40 78 62 72 88 L60 88 Z" fill="#fdba74" stroke="#9a3412" stroke-width="2.5"/>'
         + '<circle cx="60" cy="24" r="3" fill="#f59e0b"/>')

    # 8. earth_pranam (भूमेः प्रणाम)
    save('earth_pranam', 120, 120,
         shadow()
         + '<circle cx="60" cy="58" r="34" fill="#38bdf8" stroke="#0369a1" stroke-width="3"/>'
         + '<path d="M40 44 Q55 34 64 48 Q74 52 70 68 Q56 76 44 64 Z" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
         + '<path d="M72 40 Q84 44 82 56 Q74 58 72 40 Z" fill="#22c55e"/>')

    # 9. clean_campus (परिसर-स्वच्छता)
    save('clean_campus', 120, 120,
         shadow()
         + '<line x1="78" y1="24" x2="48" y2="66" stroke="#92400e" stroke-width="5" stroke-linecap="round"/>'
         + '<polygon points="36,64 60,72 44,94 22,84" fill="#eab308" stroke="#854d0e" stroke-width="2.5"/>'
         + '<path d="M66 76 l8 -6 l8 6 l-8 6 z" fill="#38bdf8"/>')

    # 10. breakfast_bowl (प्रातराशः)
    save('breakfast_bowl', 120, 120,
         shadow()
         + '<path d="M24 62 H96 A36 28 0 0 1 24 62 Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="3"/>'
         + '<ellipse cx="60" cy="62" rx="36" ry="8" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
         + '<circle cx="50" cy="61" r="4" fill="#22c55e"/><circle cx="66" cy="60" r="4" fill="#f97316"/>')

    # 11. diya_prayer (प्रार्थना)
    save('diya_prayer', 120, 120,
         shadow()
         + '<path d="M26 68 Q60 98 94 68 Q76 74 44 74 Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         + '<path d="M60 32 Q72 48 60 62 Q48 48 60 32 Z" fill="#fb923c" stroke="#ea580c" stroke-width="2"/>'
         + '<path d="M60 42 Q66 50 60 58 Q54 50 60 42 Z" fill="#fef08a"/>')

    # 12. nature_care (प्रकृतिरक्षण)
    save('nature_care', 120, 120,
         shadow()
         + '<rect x="55" y="62" width="10" height="30" rx="3" fill="#78350f"/>'
         + '<circle cx="60" cy="48" r="24" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         + '<circle cx="46" cy="54" r="14" fill="#4ade80"/><circle cx="74" cy="54" r="14" fill="#16a34a"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
