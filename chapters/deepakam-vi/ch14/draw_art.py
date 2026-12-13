#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 14 (Alasyam Hi Manushyanam)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch14_bg', '#fff1f2', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch14_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#dc2626" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#991b1b" text-anchor="middle">आलस्यं हि मनुष्याणां शरीरस्थः महान् रिपुः · द्वितीया विभक्तिः</text>'
    cards = [
        (36, 'सोमदत्त की परीक्षा', '१००० मुद्राओं का पत्थर\nआलसी न हटा सका, कर्मठ सफल', '#dc2626', '#fee2e2'),
        (256, 'सुभाषित की शिक्षा', 'आलस्य बड़ा शत्रु है\nउद्यम सबसे बड़ा मित्र (बन्धु)', '#15803d', '#dcfce7'),
        (476, 'द्वितीया विभक्ति (कर्म)', 'किम् / कम् / काम् (को)\nबालकम् · बालिकाम् · फलम्', '#2563eb', '#dbeafe'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>'
    b2 += '<text x="169" y="48" font-size="13.5" font-weight="700" fill="#991b1b" text-anchor="middle">आलस्य (शत्रु · रिपुः)</text>'
    b2 += '<text x="169" y="88" font-size="11.5" fill="#1e293b" text-anchor="middle">• रास्ता रोकने वाला पत्थर नहीं हटाया</text>'
    b2 += '<text x="169" y="118" font-size="11.5" fill="#1e293b" text-anchor="middle">• परिश्रम के बिना सुअवसर गँवाया</text>'
    b2 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="491" y="48" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">उद्यम (मित्र · बन्धुः)</text>'
    b2 += '<text x="491" y="88" font-size="11.5" fill="#1e293b" text-anchor="middle">• साहस और मेहनत से पत्थर हटाया</text>'
    b2 += '<text x="491" y="118" font-size="11.5" fill="#1e293b" text-anchor="middle">• १००० स्वर्ण मुद्राओं का पुरस्कार पाया</text>'
    save('laziness_vs_effort', 660, 186, b2, '')

    save('road_stone', 120, 120,
         '<ellipse cx="60" cy="108" rx="36" ry="5" fill="#00000018"/>'
         '<path d="M24 88 Q28 42 64 38 Q94 46 96 88 Z" fill="#64748b" stroke="#334155" stroke-width="2.5"/>', '')
    save('gold_coins', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="48" cy="68" r="18" fill="#fbbf24" stroke="#b45309" stroke-width="2.5"/>'
         '<circle cx="74" cy="52" r="18" fill="#facc15" stroke="#b45309" stroke-width="2.5"/>', '')
    save('effort_tools', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="34" y1="88" x2="86" y2="34" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>'
         '<rect x="66" y="24" width="26" height="16" rx="3" fill="#475569" transform="rotate(42 79 32)"/>', '')
    save('object_karma', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="34" width="72" height="52" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>'
         '<text x="60" y="66" font-size="18" font-weight="700" fill="#1e40af" text-anchor="middle">-म्</text>', '')


if __name__ == '__main__':
    build()
