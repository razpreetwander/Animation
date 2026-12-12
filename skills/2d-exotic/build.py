#!/usr/bin/env python3
"""/2d-exotic: build.py <spec.2d-exotic.json> [--snap 1.5,5.0] -> 9:16 or 16:9 MP4 + sheet."""
import base64
import mimetypes
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'kit'))
import anim  # noqa: E402

DEFAULTS = {
    'aspect': '9:16',
    'style': 'retro',
    'handle': '@exoticmxsic',
    'title': '2D EXOTIC',
    'subtitle': 'HAND-DRAWN MOTION',
    'title_end': 3.2,
    'duration': 6.0,
    'start': 0,
    'audio': '',
    'lyrics': '',
    'font': '',
    'scenes': [
        {'start': 0.0, 'end': 3.0, 'mood': 'sunset', 'props': ['sun', 'hills', 'birds'], 'text_pos': [0.5, 0.24]},
        {'start': 3.0, 'end': 6.0, 'mood': 'rain', 'props': ['lamp', 'rain', 'city'], 'shake': True, 'text_pos': [0.5, 0.24]},
    ],
    'lines': ['hand-drawn 2D worlds', 'built for both ratios'],
}


def _parse_secs(tok: str) -> float:
    parts = tok.replace(',', '.').split(':')
    return sum(float(v) * (60 ** i) for i, v in enumerate(reversed(parts)))


def _read_lyrics(path: Path, max_end: float) -> list[dict]:
    raw = path.read_text(encoding='utf-8-sig', errors='replace')
    rows: list[list] = []
    if '-->' in raw:
        for block in re.split(r'\n\s*\n', raw.replace('\r', '')):
            ls = block.strip().splitlines()
            for i, line in enumerate(ls):
                if '-->' in line:
                    a, b = line.split('-->', 1)
                    txt = ' '.join(ls[i + 1:]).strip()
                    if txt:
                        rows.append([_parse_secs(a.strip()), _parse_secs(b.strip().split()[0]), txt])
                    break
    else:
        for line in raw.splitlines():
            m = re.match(r'\s*\[(\d+:\d+(?:\.\d+)?)\](.*)', line)
            if m and m[2].strip():
                rows.append([_parse_secs(m[1]), None, m[2].strip()])
        rows.sort(key=lambda r: r[0])
        for i, row in enumerate(rows):
            row[1] = rows[i + 1][0] if i + 1 < len(rows) else max_end
    return [{'start': round(a, 3), 'end': round(b, 3), 'text': t} for a, b, t in rows]


def _inline_scene_images(spec: dict, spec_dir: Path) -> None:
    for s in spec.get('scenes', []):
        img = s.get('image')
        if not img or str(img).startswith('data:'):
            continue
        p = Path(img)
        if not p.is_absolute():
            p = spec_dir / p
        if p.is_file():
            mime = mimetypes.guess_type(p.name)[0] or 'image/png'
            b64 = base64.b64encode(p.read_bytes()).decode('ascii')
            s['image_data'] = f'data:{mime};base64,{b64}'


def check(spec: dict) -> None:
    env_aspect = os.environ.get('ANIM_ASPECT', '').strip()
    if env_aspect in ('9:16', '16:9'):
        spec['aspect'] = env_aspect
    elif spec.get('aspect') not in ('9:16', '16:9'):
        spec['aspect'] = '9:16'

    spec_dir = Path(sys.argv[1]).resolve().parent
    _inline_scene_images(spec, spec_dir)

    if spec.get('lyrics') and not spec.get('lines_data'):
        lp = Path(spec['lyrics'])
        if not lp.is_absolute():
            lp = spec_dir / lp
        if lp.is_file():
            start_off = _parse_secs(str(spec.get('start', 0) or 0))
            dur = float(spec.get('duration') or 20.0)
            parsed = _read_lyrics(lp, start_off + dur)
            shifted = []
            for idx, item in enumerate(parsed):
                a, b = item['start'] - start_off, item['end'] - start_off
                if b <= 0 or a >= dur:
                    continue
                shifted.append({'i': idx, 'text': item['text'], 'start': round(max(0.0, a), 3), 'end': round(min(dur, b), 3)})
            if shifted:
                spec['lines_data'] = shifted


if __name__ == '__main__':
    anim.build(HERE / 'template.html', DEFAULTS, duration=lambda s: float(s.get('duration') or 6.0), check=check)
