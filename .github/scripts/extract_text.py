#!/usr/bin/env python3
"""Extract verbatim text (pdftotext) and structured PyMuPDF spans for Classes 6-12."""
from __future__ import annotations

import json
import multiprocessing
import os
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import fitz

SRC_ROOT = Path('sources')
OUT_ROOT = Path('extracted_text')


def _candidate_passwords() -> list[str]:
    pws: list[str] = []
    for p in ['', os.environ.get('PDF_PW', ''), os.environ.get('PDF_PW_ALT', '')]:
        if p not in pws:
            pws.append(p)
    return pws


def extract_one(pdf_str: str) -> tuple[str, bool, str]:
    pdf = Path(pdf_str)
    rel = pdf.relative_to(SRC_ROOT)
    dest_dir = OUT_ROOT / rel.parent / pdf.stem
    dest_dir.mkdir(parents=True, exist_ok=True)

    pws = _candidate_passwords()
    doc = fitz.open(str(pdf))
    used_pw = ''
    if doc.needs_pass:
        unlocked = False
        for candidate in pws:
            if doc.authenticate(candidate):
                used_pw = candidate
                unlocked = True
                break
        if not unlocked:
            doc.close()
            return (str(rel), False, 'password_failed')

    with tempfile.TemporaryDirectory() as td:
        dec_pdf = Path(td) / 'dec.pdf'
        if doc.is_encrypted:
            cmd = ['qpdf', f'--password={used_pw}', '--decrypt', str(pdf), str(dec_pdf)]
            r = subprocess.run(cmd, capture_output=True, text=True)
            src_for_poppler = dec_pdf if r.returncode == 0 else pdf
        else:
            src_for_poppler = pdf

        raw_txt = subprocess.run(
            ['pdftotext', '-enc', 'UTF-8', str(src_for_poppler), '-'],
            capture_output=True,
        ).stdout.decode('utf-8', errors='replace')
        layout_txt = subprocess.run(
            ['pdftotext', '-layout', '-enc', 'UTF-8', str(src_for_poppler), '-'],
            capture_output=True,
        ).stdout.decode('utf-8', errors='replace')

    if not raw_txt.strip():
        raw_txt = '\n\x0c\n'.join(p.get_text('text') for p in doc)
    if not layout_txt.strip():
        layout_txt = raw_txt

    (dest_dir / 'raw.txt').write_text(raw_txt, encoding='utf-8')
    (dest_dir / 'layout.txt').write_text(layout_txt, encoding='utf-8')

    pages_data = []
    for pidx, page in enumerate(doc):
        d = page.get_text('dict', flags=fitz.TEXT_PRESERVE_WHITESPACE)
        blocks_out = []
        for b in d.get('blocks', []):
            if b.get('type') != 0:
                continue
            lines_out = []
            for ln in b.get('lines', []):
                spans_out = []
                for sp in ln.get('spans', []):
                    txt = sp.get('text', '')
                    if not txt:
                        continue
                    spans_out.append({
                        'text': txt,
                        'font': sp.get('font', ''),
                        'size': round(sp.get('size', 0), 2),
                        'flags': sp.get('flags', 0),
                        'bold': ('Bold' in sp.get('font', '')) or bool(sp.get('flags', 0) & 16),
                        'color': sp.get('color', 0),
                        'bbox': [round(v, 1) for v in sp.get('bbox', [])],
                    })
                if spans_out:
                    lines_out.append({
                        'bbox': [round(v, 1) for v in ln.get('bbox', [])],
                        'spans': spans_out,
                    })
            if lines_out:
                blocks_out.append({
                    'bbox': [round(v, 1) for v in b.get('bbox', [])],
                    'lines': lines_out,
                })
        tables_out = []
        try:
            tf = page.find_tables()
            for tab in tf.tables:
                tables_out.append({
                    'bbox': [round(v, 1) for v in tab.bbox],
                    'rows': tab.extract(),
                })
        except Exception:
            pass
        if blocks_out or tables_out:
            pages_data.append({
                'page': pidx + 1,
                'width': round(page.rect.width, 1),
                'height': round(page.rect.height, 1),
                'blocks': blocks_out,
                'tables': tables_out,
            })

    doc.close()
    (dest_dir / 'spans.json').write_text(
        json.dumps({'file': str(rel), 'pages': pages_data}, ensure_ascii=False, separators=(',', ':')),
        encoding='utf-8',
    )
    return (str(rel), True, f'{len(pages_data)}p/{len(raw_txt)}c')


def main() -> int:
    raw_in = os.environ.get('TARGET_IN', '').strip()
    if raw_in:
        req_paths = [b.strip() for b in raw_in.splitlines() if b.strip() and not b.strip().startswith('#')]
    elif (SRC_ROOT / 'text_request.txt').is_file():
        req_paths = [
            b.strip() for b in (SRC_ROOT / 'text_request.txt').read_text(encoding='utf-8').splitlines()
            if b.strip() and not b.strip().startswith('#')
        ]
    else:
        req_paths = ['all_new']

    pdfs: list[Path] = []
    for rp in req_paths:
        if rp == 'all_new':
            for cls in ['7th BOOK_NOTES', '8th BOOK_NOTES', '10th BOOK_NOTES', '11th BOOK_NOTES', '12th BOOK_NOTES']:
                cdir = SRC_ROOT / cls
                if cdir.is_dir():
                    pdfs.extend(sorted(cdir.rglob('*.pdf')))
        elif rp == 'all':
            pdfs.extend(sorted(SRC_ROOT.rglob('*.pdf')))
        else:
            cand = SRC_ROOT / rp
            if not cand.exists():
                cand6 = SRC_ROOT / '6th BOOK_NOTES' / rp
                cand = cand6 if cand6.exists() else cand
            assert cand.exists(), f'Source target not found: {rp}'
            if cand.is_file():
                pdfs.append(cand)
            else:
                pdfs.extend(sorted(cand.rglob('*.pdf')))

    seen: set[Path] = set()
    pdfs = [p for p in pdfs if not (p in seen or seen.add(p))]
    print(f'Target PDFs queued for extraction: {len(pdfs)}', flush=True)

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    ok_cnt, locked = 0, []
    ctx = multiprocessing.get_context('spawn')
    with ProcessPoolExecutor(max_workers=4, mp_context=ctx) as ex:
        futs = {ex.submit(extract_one, str(p)): p for p in pdfs}
        for i, fut in enumerate(as_completed(futs), 1):
            rel, ok, info = fut.result()
            if ok:
                ok_cnt += 1
                if ok_cnt % 25 == 0 or i == len(pdfs):
                    print(f'[{ok_cnt}/{len(pdfs)}] latest={rel} ({info})', flush=True)
            else:
                locked.append(rel)
                print(f'LOCKED [{rel}]: {info}', flush=True)

    summary = {'total': len(pdfs), 'extracted': ok_cnt, 'locked_count': len(locked), 'locked': sorted(locked)}
    (OUT_ROOT / '_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'Extraction summary: extracted={ok_cnt}/{len(pdfs)}, locked={len(locked)}', flush=True)
    if ok_cnt == 0:
        raise SystemExit('All PDFs failed to extract!')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
