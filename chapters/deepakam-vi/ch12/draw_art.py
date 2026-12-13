#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 12 (Tvam Apanam Gachchha)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch12_bg', '#fff7ed', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch12_bg)"/>'
    b += '<rect x="125" y="16" width="470" height="32" rx="16" fill="#ffffff" stroke="#ea580c" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#9a3412" text-anchor="middle">बाज़ार संवाद (माता-राकेश) · मुद्रा-लेनदेन · लोट्लकार (आज्ञा/प्रार्थना)</text>'
    cards = [
        (36, 'बाज़ार की सूची', 'गोदूमपिष्टम् · तण्डुलाः\nमाषद्विदलम् · तैलम् · लवणम्', '#ea580c', '#ffedd5'),
        (256, 'मूल्य व शेष राशि', '३७० रूप्यकाणि देयम्\n५०० दत्त्वा १३० शेषम्', '#2563eb', '#dbeafe'),
        (476, 'लोट्लकार (आज्ञा/निर्देश)', 'गच्छ · आनय · लिखतु\nनयतु · यच्छतु · वदतु', '#15803d', '#dcfce7'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    flow = [
        (114, 'माता का निर्देश', 'आलू, आटा, दाल-तेल सूची', '#ea580c', '#ffffff'),
        (330, 'दुकान पर लेन-देन', 'कुल मूल्य ₹370 · ₹500 दिए', '#2563eb', '#eff6ff'),
        (546, 'वापसी व नियम', '₹130 शेष · यातायात-संकेत पालन', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(flow):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#92400e" stroke-width="3"/>'
    save('market_billing', 660, 186, b2, '')

    save('market_bag', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M44 40 a16 16 0 0 1 32 0" fill="none" stroke="#92400e" stroke-width="4"/>'
         '<rect x="28" y="42" width="64" height="54" rx="8" fill="#fbbf24" stroke="#b45309" stroke-width="2.5"/>', '')
    save('rupee_coin', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="28" fill="#fde047" stroke="#b45309" stroke-width="3"/>'
         '<text x="60" y="68" font-size="28" font-weight="700" fill="#78350f" text-anchor="middle">₹</text>', '')
    save('scale_weight', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="34,92 42,46 78,46 86,92" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
         '<text x="60" y="76" font-size="16" font-weight="700" fill="#ffffff" text-anchor="middle">1 kg</text>', '')
    save('lotlakar_command', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="22" y="34" width="76" height="52" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<text x="60" y="66" font-size="20" font-weight="700" fill="#166534" text-anchor="middle">गच्छ</text>', '')


if __name__ == '__main__':
    build()
