#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams for Vigyan VI Ch 16 (Garbage)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    (OUT / f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>',
        encoding='utf-8',
    )


def lgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 165, col: str = '#1f7a3a') -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#fff" stroke="{col}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{text}</text>'
    )


def main() -> None:
    # Hero: Blue Dustbin, Green Dustbin, Recycle triangle & clean green park
    bh = f'<rect width="720" height="230" fill="url(#ch16_sky)"/>'
    bh += '<path d="M0 165 Q240 130 480 160 T720 150 V230 H0Z" fill="#52b788"/>'
    # Blue dustbin
    bh += '<rect x="145" y="96" width="76" height="92" rx="8" fill="#1d4ed8" stroke="#1e3a8a" stroke-width="3"/>'
    bh += '<rect x="138" y="84" width="90" height="14" rx="5" fill="#2563eb" stroke="#1e3a8a" stroke-width="2.5"/>'
    bh += pill(183, 144, 'नीला (प्लास्टिक)', 115, '#1d4ed8')
    # Green dustbin
    bh += '<rect x="295" y="96" width="76" height="92" rx="8" fill="#15803d" stroke="#14532d" stroke-width="3"/>'
    bh += '<rect x="288" y="84" width="90" height="14" rx="5" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
    bh += pill(333, 144, 'हरा (जैविक)', 95, '#15803d')
    # Recycling arrows loop right
    bh += '<circle cx="535" cy="128" r="50" fill="#ffffff" stroke="#15803d" stroke-width="4" stroke-dasharray="18 8"/>'
    bh += '<text x="535" y="133" font-size="15" font-weight="700" fill="#15803d" text-anchor="middle">पुनर्चक्रण</text>'
    bh += pill(360, 38, 'स्वच्छ भारत · कचरा निपटान एवं पुनर्चक्रण', 295, '#1f7a3a')
    save('hero', 720, 230, bh, lgrad('ch16_sky', '#ebfbee', '#bbf7d0'))

    # Diagram 1: Composting + Vermicomposting + Landfill
    bco = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#ebfbee" stroke="#8ce99a" stroke-width="2"/>'
    # Compost pit
    bco += '<rect x="30" y="42" width="175" height="95" rx="10" fill="#a16207" stroke="#451a03" stroke-width="2.5"/>'
    bco += '<circle cx="75" cy="74" r="10" fill="#40c057"/><circle cx="115" cy="84" r="10" fill="#fb923c"/><circle cx="155" cy="76" r="10" fill="#ef4444"/>'
    bco += pill(117, 162, 'कम्पोस्टिंग (खाद निर्माण)', 170, '#b85c00')
    # Red earthworm
    bco += '<rect x="235" y="42" width="175" height="95" rx="10" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
    bco += '<path d="M270 96 Q315 74 360 96" stroke="#ef4444" stroke-width="10" stroke-linecap="round" fill="none"/>'
    bco += pill(322, 162, 'वर्मीकम्पोस्टिंग (लाल केंचुए)', 185, '#b4232c')
    # Landfill
    bco += '<path d="M440 137 Q518 65 595 137Z" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>'
    bco += pill(517, 162, 'भराव (20 वर्ष निर्माण नहीं)', 185, '#1558b0')
    save('compost_landfill', 640, 200, bco)

    # Diagram 2: Blue vs Green Dustbins + 3R Recycle
    bdg = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bdg += '<rect x="85" y="42" width="84" height="92" rx="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="3"/><rect x="78" y="32" width="98" height="12" rx="4" fill="#1d4ed8"/>'
    bdg += pill(127, 158, 'नीला: प्लास्टिक, धातु, काँच', 190, '#1558b0')
    bdg += '<rect x="465" y="42" width="84" height="92" rx="8" fill="#16a34a" stroke="#14532d" stroke-width="3"/><rect x="458" y="32" width="98" height="12" rx="4" fill="#15803d"/>'
    bdg += pill(507, 158, 'हरा: रसोई, पादप, जंतु कचरा', 200, '#1f7a3a')
    bdg += '<path d="M240 86 h155" stroke="#6b3fa0" stroke-width="3.5" stroke-dasharray="6 4"/>'
    bdg += pill(318, 62, 'पुनर्चक्रण = कम ऊर्जा', 165, '#6b3fa0')
    save('dustbins_recycle', 640, 190, bdg)


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
