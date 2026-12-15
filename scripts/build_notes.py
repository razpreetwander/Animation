#!/usr/bin/env python3
"""AceYourExaam Visual Notes — Universal Builder & Class/Book ZIP Packager.

Builds chapters/<book>/<ch>/chapter.json -> outputs/<book>/<ch>_notes.pdf,
creates a lightweight contact-sheet (<ch>_notes.sheet.jpg) from rendered pages,
supports parallel Chromium workers (--workers), class-prefix filtering (--class),
and packages per-book + class/all .zip archives.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import zipfile
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
SKILL_SCRIPT = ROOT / 'skills' / 'hindi-visual-notes' / 'scripts' / 'make_notes.py'
CHAPTERS = ROOT / 'chapters'
OUTPUTS = ROOT / 'outputs'
WORK = ROOT / 'work'
CLASS_PREFIXES = ('7th-', '8th-', '9th-', '10th-', '11th-', '12th-')


def match_class(book_slug: str, cls: str) -> bool:
    if not cls or cls == 'all':
        return True
    if cls == '6th':
        return not book_slug.startswith(CLASS_PREFIXES)
    return book_slug.startswith(f'{cls}-')


def find_chapters(
    targets: list[str] | None = None,
    book: str | None = None,
    cls: str | None = None,
) -> list[Path]:
    found: list[Path] = []
    seen: set[Path] = set()

    def add(p: Path) -> None:
        rp = p.resolve()
        if rp.is_file() and rp.name == 'chapter.json' and rp not in seen:
            rel = rp.parent.relative_to(CHAPTERS) if rp.parent.is_relative_to(CHAPTERS) else Path(rp.parent.name)
            b_slug = rel.parts[0] if len(rel.parts) >= 2 else 'notes'
            if cls and not match_class(b_slug, cls):
                return
            seen.add(rp)
            found.append(rp)

    if targets:
        for raw in targets:
            if not raw.strip():
                continue
            p = (ROOT / raw).resolve() if not Path(raw).is_absolute() else Path(raw).resolve()
            if not p.exists():
                continue
            if p.is_file():
                if p.name == 'chapter.json':
                    add(p)
                else:
                    for parent in [p.parent, *p.parents]:
                        if parent == ROOT or parent == parent.parent:
                            break
                        cand = parent / 'chapter.json'
                        if cand.is_file():
                            add(cand)
                            break
            elif p.is_dir():
                if (p / 'chapter.json').is_file():
                    add(p / 'chapter.json')
                else:
                    for c in sorted(p.rglob('chapter.json')):
                        add(c)
    elif book and book not in ('', 'all'):
        book_dir = CHAPTERS / book
        if book_dir.is_dir():
            for c in sorted(book_dir.rglob('chapter.json')):
                add(c)
    else:
        for c in sorted(CHAPTERS.rglob('chapter.json')):
            add(c)
    return found


def make_contact_sheet(preview_dir: Path, sheet_path: Path, title: str) -> Path | None:
    pages = sorted(preview_dir.glob('page-*.png'))
    if not pages:
        return None
    thumbs = []
    for i, p in enumerate(pages, 1):
        im = Image.open(p).convert('RGB')
        im.thumbnail((520, 740), Image.Resampling.LANCZOS)
        thumbs.append((i, im))
    cols = min(3, len(thumbs))
    rows = (len(thumbs) + cols - 1) // cols
    tw, th = max(im.width for _, im in thumbs), max(im.height for _, im in thumbs)
    pad, hdr = 22, 48
    sheet = Image.new('RGB', (cols * (tw + pad) + pad, hdr + rows * (th + pad) + pad), (244, 246, 249))
    draw = ImageDraw.Draw(sheet)
    draw.text((pad, 14), f'{title}  ({len(thumbs)} pages)', fill=(25, 35, 52))
    for idx, (pnum, im) in enumerate(thumbs):
        r, c = divmod(idx, cols)
        x = pad + c * (tw + pad)
        y = hdr + r * (th + pad)
        draw.rectangle((x - 2, y - 2, x + im.width + 1, y + im.height + 1), outline=(180, 190, 205), width=2)
        sheet.paste(im, (x, y))
        draw.rectangle((x + 6, y + 6, x + 64, y + 30), fill=(25, 118, 56))
        draw.text((x + 14, y + 11), f'P.{pnum}', fill=(255, 255, 255))
    sheet_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(sheet_path, quality=90, optimize=True)
    return sheet_path


def git_changed_files(base: str, head: str) -> list[str]:
    try:
        res = subprocess.run(
            ['git', 'diff', '--name-only', '--diff-filter=ACMR', base, head, '--', 'chapters/'],
            cwd=str(ROOT), capture_output=True, text=True, check=True,
        )
        files = [l.strip() for l in res.stdout.splitlines() if l.strip()]
        if files:
            return files
    except subprocess.CalledProcessError:
        pass
    res = subprocess.run(
        ['git', 'ls-files', 'chapters/'],
        cwd=str(ROOT), capture_output=True, text=True, check=True,
    )
    return [l.strip() for l in res.stdout.splitlines() if l.strip()]


def build_chapter(ch_json: Path) -> tuple[Path, Path | None, str]:
    rel = ch_json.parent.relative_to(CHAPTERS) if ch_json.is_relative_to(CHAPTERS) else Path(ch_json.parent.name)
    book = rel.parts[0] if len(rel.parts) >= 2 else 'notes'
    ch_name = rel.parts[-1]

    draw_art = ch_json.parent / 'draw_art.py'
    if draw_art.is_file():
        subprocess.run([sys.executable, str(draw_art)], cwd=str(ch_json.parent), check=True)

    out_dir = OUTPUTS / book
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_out = out_dir / f'{ch_name}_notes.pdf'
    prev_dir = WORK / book / ch_name / 'preview'
    prev_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run(
        [sys.executable, str(SKILL_SCRIPT), str(ch_json), str(pdf_out), '--preview', str(prev_dir)],
        cwd=str(ROOT), check=True,
    )
    sheet = make_contact_sheet(prev_dir, out_dir / f'{ch_name}_notes.sheet.jpg', f'{book} / {ch_name}')
    return pdf_out, sheet, book


def _build_one(ch_str: str) -> tuple[str, str | None, str]:
    pdf, sheet, book = build_chapter(Path(ch_str))
    return (str(pdf), str(sheet) if sheet else None, book)


def package_zips(books: set[str], all_bundle: bool = True, cls: str = '') -> list[Path]:
    zips: list[Path] = []
    for book in sorted(books):
        b_dir = OUTPUTS / book
        pdfs = sorted(b_dir.glob('*_notes.pdf'))
        if not pdfs:
            continue
        zp = b_dir / f'AceYourExaam_{book}_EN_notes.zip'
        with zipfile.ZipFile(zp, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for pdf in pdfs:
                z.write(pdf, arcname=pdf.name)
        print(f'ZIP: {zp} ({len(pdfs)} PDFs, {zp.stat().st_size / 1024:.1f} KB)', flush=True)
        zips.append(zp)
    if all_bundle and len(books) > 1:
        bundle_name = f'AceYourExaam_{cls}_EN_All_Notes.zip' if cls and cls != 'all' else 'AceYourExaam_All_EN_Notes.zip'
        bundle_pdfs = []
        for book in sorted(books):
            bundle_pdfs.extend(sorted((OUTPUTS / book).glob('*_notes.pdf')))
        if not cls or cls == 'all':
            bundle_pdfs = sorted(OUTPUTS.rglob('*_notes.pdf'))
        if bundle_pdfs:
            azp = OUTPUTS / bundle_name
            with zipfile.ZipFile(azp, 'w', compression=zipfile.ZIP_DEFLATED) as z:
                for pdf in bundle_pdfs:
                    z.write(pdf, arcname=str(pdf.relative_to(OUTPUTS)))
            print(f'MASTER ZIP: {azp} ({len(bundle_pdfs)} PDFs, {azp.stat().st_size / 1048576:.2f} MB)', flush=True)
            zips.append(azp)
    return zips


def main() -> int:
    ap = argparse.ArgumentParser(description='AceYourExaam Visual Notes Builder')
    sub = ap.add_subparsers(dest='cmd', required=True)

    b = sub.add_parser('build')
    b.add_argument('targets', nargs='*')
    b.add_argument('--book', default='')
    b.add_argument('--class', dest='cls', default='')
    b.add_argument('--base', default='')
    b.add_argument('--head', default='')
    b.add_argument('--workers', type=int, default=min(4, max(1, os.cpu_count() or 2)))
    b.add_argument('--no-zip', action='store_true')
    b.add_argument('--manifest-out', default='')

    args = ap.parse_args()
    raw_targets = list(args.targets)
    if args.base and args.head and not raw_targets and not args.book and not args.cls:
        changed = git_changed_files(args.base, args.head)
        touched_books = []
        for c in changed:
            parts = Path(c).parts
            if len(parts) >= 2 and parts[0] == 'chapters':
                bdir = str(Path('chapters') / parts[1])
                if bdir not in touched_books:
                    touched_books.append(bdir)
        raw_targets = touched_books or changed

    chapters = find_chapters(raw_targets or None, args.book or None, args.cls or None)
    if not chapters:
        print('No chapter.json targets found to build.')
        return 0

    print(f'Building {len(chapters)} chapters with {args.workers} worker(s)...', flush=True)
    rendered: list[Path] = []
    books: set[str] = set()
    if args.workers <= 1 or len(chapters) <= 2:
        for ch in chapters:
            print(f'=== Building Notes: {ch.relative_to(ROOT)} ===', flush=True)
            pdf, sheet, book = build_chapter(ch)
            rendered.append(pdf)
            if sheet:
                rendered.append(sheet)
            books.add(book)
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(_build_one, str(ch)): ch for ch in chapters}
            done_n = 0
            for fut in as_completed(futs):
                ch = futs[fut]
                pdf_s, sheet_s, book = fut.result()
                done_n += 1
                rendered.append(Path(pdf_s))
                if sheet_s:
                    rendered.append(Path(sheet_s))
                books.add(book)
                if done_n % 10 == 0 or done_n == len(chapters):
                    print(f'[{done_n}/{len(chapters)}] Built {ch.relative_to(ROOT)}', flush=True)

    if not args.no_zip:
        rendered.extend(package_zips(books, cls=args.cls))

    if args.manifest_out:
        mp = (ROOT / args.manifest_out).resolve()
        mp.parent.mkdir(parents=True, exist_ok=True)
        mp.write_text('\n'.join(str(p.relative_to(ROOT)) for p in rendered) + '\n', encoding='utf-8')

    print(f'\n=== Built Outputs: {len(rendered)} files across {len(books)} books ===')
    return 0


if __name__ == '__main__':
    sys.exit(main())
