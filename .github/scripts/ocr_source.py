#!/usr/bin/env python3
"""Render contrast-normalized high-DPI PNGs and extract clean text + word TSV via Tesseract best LSTM."""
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


def _normalize_ink(png_path: Path) -> None:
    """Darken saturated colored text (red/blue/green) into crisp dark grayscale while preserving anti-aliasing."""
    from PIL import ImageChops
    im = Image.open(png_path).convert('RGB')
    r, g, b = im.split()
    dark = ImageChops.darker(ImageChops.darker(r, g), b)
    lut = [255 if i > 232 else i for i in range(256)]
    dark.point(lut).save(png_path)


def ocr_one_pdf(args: tuple[str, int, str, int, bool, bool]) -> tuple[str, bool, int, str]:
    pdf_str, dpi, langs, psm, save_jpg, save_tsv = args
    pdf = Path(pdf_str)
    rel = pdf.relative_to(SRC_ROOT)
    dest_dir = OUT_ROOT / rel.parent / pdf.stem
    dest_dir.mkdir(parents=True, exist_ok=True)

    env = os.environ.copy()
    env['OMP_THREAD_LIMIT'] = '1'

    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        dec_pdf = _decrypt_cmd_for(pdf, tdp / 'dec.pdf')
        # Check if scanned (no extractable text) -> use hin+eng automatically
        txt_probe = subprocess.run(['pdftotext', str(dec_pdf), '-'], capture_output=True).stdout
        eff_langs = 'hin+eng' if (langs == 'hin' and len(txt_probe.strip()) < 40) else langs

        pref = tdp / 'pg'
        r = subprocess.run(['pdftoppm', '-r', str(dpi), '-png', str(dec_pdf), str(pref)], capture_output=True, text=True)
        if r.returncode != 0:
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
        pages_tsv: list[dict] = []
        for idx, png in enumerate(pngs, 1):
            im_l = Image.open(png).convert('L')
            if ImageStat.Stat(im_l).stddev[0] < 1.8:
                continue
            if save_jpg:
                rgb = Image.open(png).convert('RGB')
                rgb.thumbnail((1200, 1700), Image.Resampling.LANCZOS)
                rgb.save(dest_dir / f'page-{idx:03d}.jpg', quality=82, optimize=True)

            _normalize_ink(png)
            w_px, h_px = Image.open(png).size

            out_base = tdp / f'ocr_{idx}'
            t_res = subprocess.run(
                [
                    'tesseract', str(png), str(out_base),
                    '--tessdata-dir', str(TESS_DIR),
                    '--oem', '1', '--psm', str(psm),
                    '-l', eff_langs,
                    '-c', 'tessedit_create_tsv=1',
                    '-c', 'tessedit_create_txt=0',
                ],
                env=env, capture_output=True, text=True,
            )
            tsv_file = out_base.with_suffix('.tsv')
            if t_res.returncode != 0 or not tsv_file.is_file():
                return (str(rel), False, 0, f'tesseract failed p{idx}: {t_res.stderr.strip()[:160]}')
            tsv_raw = tsv_file.read_text(encoding='utf-8', errors='replace')
            words = []
            lines_map: dict[tuple[int, int, int], list[str]] = {}
            for line in tsv_raw.splitlines()[1:]:
                cols = line.split('\t')
                if len(cols) >= 12 and cols[0] == '5' and cols[11].strip():
                    key = (int(cols[2]), int(cols[3]), int(cols[4]))
                    lines_map.setdefault(key, []).append(cols[11])
                    words.append([
                        int(cols[6]), int(cols[7]), int(cols[8]), int(cols[9]),
                        int(float(cols[10])), cols[11]
                    ])
            t_txt = '\n'.join(' '.join(ws) for ws in lines_map.values()).strip()
            pages_txt.append(f'=== PAGE {idx} ===\n{t_txt}')
            if save_tsv:
                pages_tsv.append({'page': idx, 'w': w_px, 'h': h_px, 'words': words})

        (dest_dir / 'ocr.txt').write_text('\n\n'.join(pages_txt) + '\n', encoding='utf-8')
        if save_tsv:
            (dest_dir / 'ocr_tsv.json').write_text(
                json.dumps(pages_tsv, ensure_ascii=False, separators=(',', ':')),
                encoding='utf-8',
            )
        return (str(rel), True, len(pages_txt), f'{sum(len(p) for p in pages_txt)}c')


def main() -> int:
    raw_in = os.environ.get('TARGET_IN', '').strip()
    dpi = int(os.environ.get('DPI_IN', '300').strip() or '300')
    langs = os.environ.get('LANGS_IN', 'hin').strip() or 'hin'
    psm = int(os.environ.get('PSM_IN', '6').strip() or '6')
    save_jpg = os.environ.get('SAVE_JPG', 'false').lower() == 'true'
    save_tsv = os.environ.get('SAVE_TSV', 'true').lower() == 'true'
    workers = int(os.environ.get('WORKERS_IN', '4').strip() or '4')

    if not raw_in and (SRC_ROOT / 'ocr_request.txt').is_file():
        lines = (SRC_ROOT / 'ocr_request.txt').read_text(encoding='utf-8').splitlines()
        req = []
        for l in lines:
            s = l.strip()
            if not s:
                continue
            if s.startswith('#save_jpg='):
                save_jpg = s.split('=', 1)[1].strip().lower() == 'true'
            elif s.startswith('#save_tsv='):
                save_tsv = s.split('=', 1)[1].strip().lower() == 'true'
            elif s.startswith('#dpi='):
                dpi = int(s.split('=', 1)[1].strip())
            elif s.startswith('#langs='):
                langs = s.split('=', 1)[1].strip()
            elif s.startswith('#psm='):
                psm = int(s.split('=', 1)[1].strip())
            elif not s.startswith('#'):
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
    print(f'OCR queued: {len(pdfs)} PDFs | dpi={dpi} | langs={langs} | psm={psm} | save_tsv={save_tsv}', flush=True)

    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    ok_cnt, errs = 0, []
    ctx = multiprocessing.get_context('spawn')
    with ProcessPoolExecutor(max_workers=workers, mp_context=ctx) as ex:
        futs = {ex.submit(ocr_one_pdf, (str(p), dpi, langs, psm, save_jpg, save_tsv)): p for p in pdfs}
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
