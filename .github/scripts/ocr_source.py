#!/usr/bin/env python3
"""Render clean high-DPI PNGs of source PDFs and extract Devanagari/English/Math text via Tesseract best LSTM."""
from __future__ import annotations

import json
import multiprocessing
import os
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from PIL import Image, ImageStat

SRC_ROOT = Path('sources')
OUT_ROOT = Path('ocr_text')
TESS_DIR = Path(os.environ.get('TESSDATA_BEST_DIR', str(Path.home() / '.cache' / 'tessdata_best')))


def _pws() -> list[str]:
    out: list[str] = []
    for p in ['', os.environ.get('PDF_PW', ''), os.environ.get('PDF_PW_ALT', '')]:
        if p not in out:
            out.append(p)
    return out


def _decrypt_cmd_for(pdf: Path, dec_pdf: Path) -> Path:
    for pw in _pws():
        r = subprocess.run(['qpdf', f'--password={pw}', '--decrypt', str(pdf), str(dec_pdf)], capture_output=True)
        if r.returncode in (0, 3) and dec_pdf.exists() and dec_pdf.stat().st_size > 0:
            return dec_pdf
    return pdf


def ocr_one_pdf(args: tuple[str, int, str, bool]) -> tuple[str, bool, int, str]:
    pdf_str, dpi, langs, save_jpg = args
    pdf = Path(pdf_str)
    rel = pdf.relative_to(SRC_ROOT)
    dest_dir = OUT_ROOT / rel.parent / pdf.stem
    dest_dir.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env['OMP_THREAD_LIMIT'] = '1'

    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        dec_pdf = _decrypt_cmd_for(pdf, tdp / 'dec.pdf')
        pref = tdp / 'pg'
        r = subprocess.run(['pdftoppm', '-r', str(dpi), '-png', str(dec_pdf), str(pref)], capture_output=True, text=True)
        if r.returncode != 0:
            # Try with password flags directly
            for pw in _pws():
                if not pw:
                    continue
                r = subprocess.run(['pdftoppm', '-r', str(dpi), '-png', '-upw', pw, str(pdf), str(pref)], capture_output=True, text=True)
                if r.returncode == 0:
                    break
        pngs = sorted(tdp.glob('pg-*.png'))
        if not pngs:
            return (str(rel), False, 0, f'pdftoppm failed: {r.stderr.strip()[:120]}')

        pages_txt: list[str] = []
        pages_meta: list[dict] = []
        for idx, png in enumerate(pngs, 1):
            im = Image.open(png).convert('L')
            if ImageStat.Stat(im).stddev[0] < 1.8:
                continue
            if save_jpg:
                rgb = Image.open(png).convert('RGB')
                rgb.thumbnail((1200, 1700), Image.Resampling.LANCZOS)
                rgb.save(dest_dir / f'page-{idx:03d}.jpg', quality=82, optimize=True)

            t_res = subprocess.run(
                [
                    'tesseract', str(png), 'stdout',
                    '--tessdata-dir', str(TESS_DIR),
                    '--oem', '1', '--psm', '3',
                    '-l', langs,
                ],
                env=env, capture_output=True, text=True,
            )
            txt = t_res.stdout.strip()
            pages_txt.append(f'=== PAGE {idx} ===\n{txt}')
            pages_meta.append({'page': idx, 'chars': len(txt)})

        (dest_dir / 'ocr.txt').write_text('\n\n'.join(pages_txt) + '\n', encoding='utf-8')
        return (str(rel), True, len(pages_meta), f'{sum(p["chars"] for p in pages_meta)}c')


def main() -> int:
    raw_in = os.environ.get('TARGET_IN', '').strip()
    dpi = int(os.environ.get('DPI_IN', '280').strip() or '280')
    langs = os.environ.get('LANGS_IN', 'hin+eng').strip() or 'hin+eng'
    save_jpg = os.environ.get('SAVE_JPG', 'false').lower() == 'true'
    workers = int(os.environ.get('WORKERS_IN', '4').strip() or '4')

    if not raw_in and (SRC_ROOT / 'ocr_request.txt').is_file():
        lines = (SRC_ROOT / 'ocr_request.txt').read_text(encoding='utf-8').splitlines()
        req = []
        for l in lines:
            s = l.strip()
            if not s:
                continue
            if s.startswith('#save_jpg=true'):
                save_jpg = True
                continue
            if s.startswith('#dpi='):
                dpi = int(s.split('=', 1)[1])
                continue
            if s.startswith('#langs='):
                langs = s.split('=', 1)[1].strip()
                continue
            if s.startswith('#'):
                continue
            req.append(s)
    else:
        req = [b.strip() for b in raw_in.splitlines() if b.strip() and not b.strip().startswith('#')]
    pdfs: list[Path] = []
    for rp in req:
        cand = SRC_ROOT / rp
        assert cand.exists(), f'Not found: {rp}'
        if cand.is_file():
            pdfs.append(cand)
        else:
            pdfs.extend(sorted(cand.rglob('*.pdf')))

    seen: set[Path] = set()
    pdfs = [p for p in pdfs if not (p in seen or seen.add(p))]
    print(f'OCR queued: {len(pdfs)} PDFs | dpi={dpi} | langs={langs} | save_jpg={save_jpg}', flush=True)

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    ok_cnt, errs = 0, []
    ctx = multiprocessing.get_context('spawn')
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        futs = {ex.submit(ocr_one_pdf, (str(p), dpi, langs, save_jpg)): p for p in pdfs}
        for i, fut in enumerate(as_completed(futs), 1):
            rel, ok, npg, info = fut.result()
            if ok:
                ok_cnt += 1
                if ok_cnt % 10 == 0 or i == len(pdfs):
                    print(f'[{ok_cnt}/{len(pdfs)}] {rel} -> {npg}p ({info})', flush=True)
            else:
                errs.append({'file': rel, 'err': info})
                print(f'ERR [{rel}]: {info}', flush=True)

    (OUT_ROOT / '_ocr_summary.json').write_text(
        json.dumps({'total': len(pdfs), 'ok': ok_cnt, 'errors': errs}, ensure_ascii=False, indent=2),
        encoding='utf-8',
    )
    print(f'Done OCR: ok={ok_cnt}/{len(pdfs)}, errors={len(errs)}')
    return 0 if ok_cnt > 0 else 1


if __name__ == '__main__':
    raise SystemExit(main())
