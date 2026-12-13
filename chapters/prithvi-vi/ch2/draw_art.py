#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 2 (Globe: Akshansh aur Deshantar)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 165, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: Tilted Globe with Axis, Equator, Tropics & Meridians
    defs = lg('prithvi_ch2_hero_bg', '#e0f2fe', '#dcfce7', 1, 1) + lg('prithvi_ch2_hero_globe', '#60a5fa', '#1d4ed8')
    b = '<rect width="720" height="230" fill="url(#prithvi_ch2_hero_bg)"/>'
    # Tilted axis rod
    b += '<line x1="398" y1="16" x2="322" y2="214" stroke="#7c2d12" stroke-width="5" stroke-linecap="round"/>'
    # Globe sphere
    b += '<circle cx="360" cy="115" r="78" fill="url(#prithvi_ch2_hero_globe)" stroke="#1e3a8a" stroke-width="2.5"/>'
    # Latitudes
    b += '<ellipse cx="360" cy="115" rx="78" ry="16" fill="none" stroke="#fef08a" stroke-width="3"/>'
    b += '<ellipse cx="360" cy="84" rx="71" ry="13" fill="none" stroke="#fed7aa" stroke-width="2" stroke-dasharray="5 3"/>'
    b += '<ellipse cx="360" cy="146" rx="71" ry="13" fill="none" stroke="#fed7aa" stroke-width="2" stroke-dasharray="5 3"/>'
    # Prime Meridian arc
    b += '<ellipse cx="360" cy="115" rx="26" ry="78" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-dasharray="4 3"/>'
    b += pill(145, 52, 'अक्षांश रेखाएँ (समानांतर)', 185, '#1e3a8a', '#1d4ed8')
    b += pill(145, 115, 'विषुवत वृत्त (0°)', 155, '#b45309', '#d97706')
    b += pill(145, 178, 'दक्षिणी गोलार्ध (मकर)', 175, '#15803d', '#16a34a')
    b += pill(575, 52, 'देशांतर (0° ग्रीनविच)', 175, '#b91c1c', '#dc2626')
    b += pill(575, 115, 'भारत: 82°30\' पूर्व (+5:30)', 195, '#7c3aed', '#7c3aed')
    b += pill(575, 178, '24 समय क्षेत्र (15°/घंटा)', 185, '#0369a1', '#0284c7')
    save('hero', 720, 230, b, defs)

    # Diagram 1: 3 Heat Zones on Globe
    b2 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    # Sun on left
    b2 += '<circle cx="62" cy="120" r="32" fill="#f59e0b"/>'
    for yy in (95, 120, 145):
        b2 += f'<line x1="98" y1="{yy}" x2="155" y2="{yy}" stroke="#f59e0b" stroke-width="3" stroke-dasharray="5 3"/>'
    # Globe sliced by heat zones
    b2 += '<circle cx="240" cy="120" r="82" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
    # Torrid band
    b2 += '<path d="M161 98 h158 v44 h-158 z" fill="#fca5a5" opacity="0.65"/>'
    # Temperate bands
    b2 += '<path d="M174 62 h132 v36 h-132 z" fill="#fde68a" opacity="0.7"/>'
    b2 += '<path d="M174 142 h132 v36 h-132 z" fill="#fde68a" opacity="0.7"/>'
    b2 += '<line x1="158" y1="120" x2="322" y2="120" stroke="#b91c1c" stroke-width="2.5"/>'
    b2 += '<circle cx="240" cy="120" r="82" fill="none" stroke="#1e3a8a" stroke-width="2.5"/>'
    # Labels
    b2 += '<line x1="305" y1="48" x2="405" y2="48" stroke="#0369a1" stroke-width="2" stroke-dasharray="4 3"/>'
    b2 += pill(525, 48, 'शीत कटिबंध (ध्रुवों के पास ठंड)', 245, '#0369a1', '#0369a1', 12)
    b2 += '<line x1="312" y1="80" x2="405" y2="95" stroke="#b45309" stroke-width="2" stroke-dasharray="4 3"/>'
    b2 += pill(525, 98, 'शीतोष्ण कटिबंध (मध्यम तापमान)', 245, '#b45309', '#b45309', 12)
    b2 += '<line x1="322" y1="120" x2="405" y2="148" stroke="#dc2626" stroke-width="2" stroke-dasharray="4 3"/>'
    b2 += pill(525, 148, 'उष्ण कटिबंध (अधिकतम ऊष्मा)', 245, '#dc2626', '#dc2626', 12)
    b2 += pill(525, 198, 'कर्क (23°30\' उ.) व मकर (23°30\' द.)', 245, '#15803d', '#15803d', 11.5)
    save('heat_zones', 680, 240, b2, '')

    # Diagram 2: IST vs Greenwich Time Comparison
    b3 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    clocks = [
        (120, 'पश्चिम (-1 घंटा/15°)', 'लंदन से 11 बजे सुबह', '#64748b', '#f8fafc'),
        (340, 'ग्रीनविच (0° प्रमुख)', 'दोपहर के 12:00 / 2:00 बजे', '#1d4ed8', '#dbeafe'),
        (560, 'भारत (82°30\' पूर्व)', 'लंदन से 5:30 घंटे आगे (शाम 7:30)', '#15803d', '#dcfce7'),
    ]
    for i, (cx, hd, sub, col, bg) in enumerate(clocks):
        b3 += f'<rect x="{cx - 98}" y="30" width="196" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b3 += f'<text x="{cx}" y="66" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b3 += f'<text x="{cx}" y="102" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b3 += f'<line x1="{cx + 100}" y1="95" x2="{cx + 120}" y2="95" stroke="#475569" stroke-width="3"/>'
    save('time_zones_ist', 680, 190, b3, '')

    # Custom 120x120 Icons
    save('globe_axis', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="74" y1="16" x2="46" y2="100" stroke="#7c2d12" stroke-width="4" stroke-linecap="round"/>'
         '<circle cx="60" cy="58" r="32" fill="url(#prithvi_ch2_ic_gl)" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="58" rx="32" ry="9" fill="none" stroke="#fef08a" stroke-width="2.5"/>',
         lg('prithvi_ch2_ic_gl', '#93c5fd', '#2563eb'))
    save('torrid_sun', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#fca5a5" stroke="#dc2626" stroke-width="3"/>'
         '<rect x="32" y="48" width="56" height="16" rx="4" fill="#ef4444" opacity="0.6"/>', '')
    save('prime_meridian', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="34" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/>'
         '<line x1="60" y1="22" x2="60" y2="90" stroke="#dc2626" stroke-width="3.5"/>', '')
    save('ist_clock', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="34" fill="#dcfce7" stroke="#15803d" stroke-width="3"/>'
         '<line x1="60" y1="56" x2="60" y2="34" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>'
         '<line x1="60" y1="56" x2="78" y2="66" stroke="#dc2626" stroke-width="3" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
