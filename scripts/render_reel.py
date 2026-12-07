#!/usr/bin/env python3
"""X SUPREME Animation Studio — Universal Render Dispatcher.

Created by razpreetwander (X SUPREME) for local & GitHub Actions cloud rendering.
Detects and builds quick spec-driven skills (graph, minimalistic-graphics, dan-koe,
kurzgesagt, map-route, breakdown, low-poly, minecraft) as well as full explainer
engines (stick-figure, zach-d-films / zach-3d-films).

Examples:
    python3 scripts/render_reel.py render reels/my-graph/growth.graph.json
    python3 scripts/render_reel.py render reels/pirate --voice keep
    python3 scripts/render_reel.py render reels/armour --mode stills --snap 1.5,6.8,14
    python3 scripts/render_reel.py check-voice reels/my-graph/growth.graph.json
    python3 scripts/render_reel.py discover --base HEAD~1 --head HEAD
    python3 scripts/render_reel.py smoke --out-dir build-artifacts/smoke
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / 'kit'
SKILLS = ROOT / 'skills'

QUICK_SKILLS = {
    'graph',
    'minimalistic-graphics',
    'map-route',
    'breakdown',
    'dan-koe',
    'kurzgesagt',
    'low-poly',
    'minecraft',
}
ENGINE_SKILLS = {'stick-figure', 'zach-d-films', 'zach-3d-films'}
ALL_SKILLS = QUICK_SKILLS | ENGINE_SKILLS

SUFFIX_TO_SKILL = {
    '.graph.json': 'graph',
    '.minimal.json': 'minimalistic-graphics',
    '.minimalistic-graphics.json': 'minimalistic-graphics',
    '.map-route.json': 'map-route',
    '.map.json': 'map-route',
    '.breakdown.json': 'breakdown',
    '.dankoe.json': 'dan-koe',
    '.dan-koe.json': 'dan-koe',
    '.kurzgesagt.json': 'kurzgesagt',
    '.lowpoly.json': 'low-poly',
    '.low-poly.json': 'low-poly',
    '.minecraft.json': 'minecraft',
}


def run_cmd(cmd: list[str | Path], cwd: Path | None = None, env: dict[str, str] | None = None) -> None:
    full_env = os.environ.copy()
    full_env.setdefault('ONNXRUNTIME_NODE_INSTALL_CUDA', 'skip')
    if env:
        full_env.update(env)
    cmd_str = [str(c) for c in cmd]
    print(f'+ {" ".join(cmd_str)}', flush=True)
    subprocess.run(cmd_str, cwd=str(cwd) if cwd else None, env=full_env, check=True)


def infer_skill_from_filename(path: Path) -> str | None:
    name = path.name.lower()
    for suffix, skill in SUFFIX_TO_SKILL.items():
        if name.endswith(suffix):
            return skill
    return None


def is_stick_figure_dir(path: Path) -> bool:
    return (path / 'web' / 'shots.js').is_file() and (path / 'audio.py').is_file()


def is_zach_dir(path: Path) -> bool:
    return (path / 'src' / 'shots.js').is_file() and (path / 'render.mjs').is_file() and (path / 'index.html').is_file()


def load_manifest(folder: Path) -> dict | None:
    manifest = folder / 'reel.json'
    if not manifest.is_file():
        return None
    data = json.loads(manifest.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError(f'{manifest} must be a JSON object')
    return data


def resolve_targets(raw_targets: list[str], skill_override: str = 'auto') -> list[tuple[str, Path, dict]]:
    """Resolve CLI/CI paths into unique (skill, target_path, options) render jobs."""
    jobs: list[tuple[str, Path, dict]] = []
    seen: set[tuple[str, Path]] = set()

    def add_job(skill: str, target: Path, opts: dict | None = None) -> None:
        key = (skill, target.resolve())
        if key not in seen:
            seen.add(key)
            jobs.append((skill, target.resolve(), opts or {}))

    for raw in raw_targets:
        if not raw.strip():
            continue
        p = (ROOT / raw).resolve() if not Path(raw).is_absolute() else Path(raw).resolve()
        if not p.exists():
            print(f'note: skipping missing target {raw}')
            continue

        if p.is_file():
            # If a file inside a reel engine folder changed, bubble up to the reel root.
            for parent in p.parents:
                if parent == ROOT or parent == parent.parent:
                    break
                if is_stick_figure_dir(parent) or is_zach_dir(parent):
                    manifest = load_manifest(parent) or {}
                    skill = 'stick-figure' if is_stick_figure_dir(parent) else 'zach-d-films'
                    if skill_override != 'auto':
                        skill = skill_override
                    elif manifest.get('skill'):
                        skill = manifest['skill']
                    add_job(skill, parent, manifest)
                    break
            else:
                if p.name == 'reel.json':
                    manifest = load_manifest(p.parent) or {}
                    skill = skill_override if skill_override != 'auto' else manifest.get('skill', '')
                    spec_rel = manifest.get('spec')
                    if skill in QUICK_SKILLS and spec_rel:
                        add_job(skill, p.parent / spec_rel, manifest)
                    elif skill in ENGINE_SKILLS:
                        add_job(skill, p.parent, manifest)
                    continue

                if p.suffix.lower() == '.json':
                    skill = skill_override if skill_override != 'auto' else (infer_skill_from_filename(p) or '')
                    if skill in QUICK_SKILLS:
                        add_job(skill, p)
                        continue
                # If a template.html / helper inside a quick-skill reel folder changed, trigger sibling specs.
                sibling_specs = [f for f in p.parent.glob('*.json') if infer_skill_from_filename(f)]
                for spec in sibling_specs:
                    s = skill_override if skill_override != 'auto' else infer_skill_from_filename(spec)
                    if s:
                        add_job(s, spec)
            continue

        # Directory target
        manifest = load_manifest(p)
        if manifest:
            skill = skill_override if skill_override != 'auto' else manifest.get('skill', '')
            if skill in QUICK_SKILLS and manifest.get('spec'):
                add_job(skill, p / manifest['spec'], manifest)
                continue
            if skill in ENGINE_SKILLS:
                add_job(skill, p, manifest)
                continue

        if is_stick_figure_dir(p):
            add_job('stick-figure' if skill_override == 'auto' else skill_override, p)
        elif is_zach_dir(p):
            add_job('zach-d-films' if skill_override == 'auto' else skill_override, p)
        else:
            specs = sorted(f for f in p.rglob('*.json') if infer_skill_from_filename(f))
            for spec in specs:
                s = skill_override if skill_override != 'auto' else infer_skill_from_filename(spec)
                if s:
                    add_job(s, spec)

    return jobs


def ensure_symlink(src: Path, dst: Path) -> None:
    if dst.is_symlink() and dst.resolve() == src.resolve():
        return
    if dst.exists() and not dst.is_symlink():
        return
    if dst.is_symlink():
        dst.unlink()
    dst.symlink_to(src)


def render_quick(
    skill: str,
    spec_path: Path,
    mode: str,
    snap_times: str | None,
    aspect: str | None = None,
) -> list[Path]:
    builder = SKILLS / skill / 'build.py'
    cmd: list[str | Path] = [sys.executable, builder, spec_path]
    if mode == 'stills':
        times = snap_times or '2.0'
        cmd.extend(['--snap', times])
    env = {'ANIM_ASPECT': aspect} if aspect else None
    run_cmd(cmd, cwd=spec_path.parent, env=env)

    spec_data = json.loads(spec_path.read_text(encoding='utf-8'))
    out = Path(spec_data['out']) if spec_data.get('out') else spec_path.with_suffix('.mp4')
    if not out.is_absolute():
        out = spec_path.parent / out
    if mode == 'stills':
        snaps = out.with_suffix('.snaps')
        return sorted(snaps.glob('frame-*.png')) if snaps.exists() else []
    outputs = [out]
    sheet = out.with_suffix('.sheet.jpg')
    if sheet.exists():
        outputs.append(sheet)
    return outputs


def render_stick_figure(
    folder: Path,
    mode: str,
    snap_times: str | None,
    voice: str,
    workers: int,
    aspect: str = '9:16',
) -> list[Path]:
    engine = SKILLS / 'stick-figure' / 'engine'
    env = {'NODE_PATH': str(KIT / 'node_modules'), 'WORKERS': str(workers)}
    py_venv = KIT / '.venv' / 'bin' / 'python'
    if mode == 'stills':
        if voice.startswith('edge') and not (folder / 'audio' / 'lines.json').exists() and py_venv.exists():
            edge_args = [py_venv, engine / 'tools' / 'tts_edge.py']
            if ':' in voice:
                edge_args.append(voice.split(':', 1)[1])
            run_cmd(edge_args, cwd=folder, env=env)
        times = snap_times or '1.5,4.2,9.0'
        run_cmd(['node', engine / 'tools' / 'render.js', 'stills', times], cwd=folder, env=env)
        stills_dir = folder / 'stills'
        return sorted(stills_dir.glob('*')) if stills_dir.exists() else []

    try:
        run_cmd(['bash', engine / 'make.sh', folder, voice], cwd=ROOT, env=env)
    except subprocess.CalledProcessError:
        for log in sorted((folder / 'seg').glob('log*.txt')):
            print(f'=== {log} ===')
            print(log.read_text(encoding='utf-8', errors='replace')[-2000:])
        raise

    mp4 = folder / f'{folder.name}.mp4'
    outputs = [mp4] if mp4.exists() else []
    if mp4.exists():
        if aspect == '16:9':
            if str(KIT) not in sys.path:
                sys.path.insert(0, str(KIT))
            import anim as kit_anim
            vw, vh = kit_anim.dimensions(mp4)
            if vw < vh:
                kit_anim.to_landscape(mp4)
        sheet = folder / f'{folder.name}.sheet.jpg'
        run_cmd([sys.executable, KIT / 'anim.py', 'sheet', mp4, sheet])
        if sheet.exists():
            outputs.append(sheet)
    return outputs


def render_zach(
    folder: Path,
    mode: str,
    snap_times: str | None,
    voice: str,
    aspect: str = '9:16',
) -> list[Path]:
    ensure_symlink(KIT / 'node_modules', folder / 'node_modules')
    env = {'GL': os.environ.get('GL', 'swiftshader'), 'ANIM_ASPECT': aspect}

    if mode == 'stills':
        times = snap_times or '1.5,6.8,14.0'
        run_cmd(['node', folder / 'render.mjs', 'stills', times, 'stills'], cwd=folder, env=env)
        stills_dir = folder / 'stills'
        return sorted(stills_dir.glob('*.png')) if stills_dir.exists() else []

    audio_dir = folder / 'audio'
    audio_dir.mkdir(parents=True, exist_ok=True)
    vo_wav = audio_dir / 'vo.wav'
    py_venv = KIT / '.venv' / 'bin' / 'python'
    if not vo_wav.exists() and (folder / 'script.json').is_file():
        if voice == 'elevenlabs':
            run_cmd([py_venv, SKILLS / 'stick-figure' / 'engine' / 'tools' / 'tts_elevenlabs.py', 'audio/vo_el.mp3'], cwd=folder)
            run_cmd(['ffmpeg', '-v', 'error', '-y', '-i', 'audio/vo_el.mp3', '-ac', '1', '-ar', '44100', 'audio/vo.wav'], cwd=folder)
        elif voice.startswith('edge') and py_venv.exists():
            edge_args = [py_venv, SKILLS / 'stick-figure' / 'engine' / 'tools' / 'tts_edge.py']
            if ':' in voice:
                edge_args.append(voice.split(':', 1)[1])
            run_cmd(edge_args, cwd=folder)
        elif py_venv.exists():
            run_cmd([py_venv, SKILLS / 'stick-figure' / 'engine' / 'tools' / 'tts_kokoro.py'], cwd=folder)
            if (audio_dir / 'vo_kokoro.wav').exists():
                shutil.copy(audio_dir / 'vo_kokoro.wav', vo_wav)

    silent = folder / 'silent.mp4'
    run_cmd(['node', folder / 'render.mjs', 'video', 'silent.mp4', '30'], cwd=folder, env=env)

    out_mp4 = folder / f'{folder.name}.mp4'
    scale_vf = 'scale=1920:1080:flags=lanczos' if aspect == '16:9' else 'scale=1080:1920:flags=lanczos'
    if vo_wav.exists():
        run_cmd([
            'ffmpeg', '-v', 'error', '-y',
            '-i', 'silent.mp4', '-i', 'audio/vo.wav',
            '-map', '0:v', '-map', '1:a',
            '-vf', scale_vf,
            '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p',
            '-af', 'apad,loudnorm=I=-14:TP=-1.5',
            '-c:a', 'aac', '-b:a', '192k', '-shortest',
            '-movflags', '+faststart', str(out_mp4.name),
        ], cwd=folder)
    else:
        run_cmd([
            'ffmpeg', '-v', 'error', '-y',
            '-i', 'silent.mp4',
            '-vf', scale_vf,
            '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p',
            '-movflags', '+faststart', str(out_mp4.name),
        ], cwd=folder)

    outputs = [out_mp4] if out_mp4.exists() else []
    if out_mp4.exists():
        sheet = folder / f'{folder.name}.sheet.jpg'
        run_cmd([sys.executable, KIT / 'anim.py', 'sheet', out_mp4, sheet])
        if sheet.exists():
            outputs.append(sheet)
    return outputs


def git_changed_files(base: str, head: str) -> list[str]:
    try:
        res = subprocess.run(
            ['git', 'diff', '--name-only', '--diff-filter=ACMR', base, head, '--', 'reels/'],
            cwd=str(ROOT), capture_output=True, text=True, check=True,
        )
        files = [line.strip() for line in res.stdout.splitlines() if line.strip()]
        if files:
            return files
    except subprocess.CalledProcessError:
        pass
    # Fallback on initial commit or missing base SHA
    res = subprocess.run(
        ['git', 'ls-files', 'reels/'],
        cwd=str(ROOT), capture_output=True, text=True, check=True,
    )
    return [line.strip() for line in res.stdout.splitlines() if line.strip()]


def cmd_render(args: argparse.Namespace) -> int:
    jobs = resolve_targets(args.targets, args.skill)
    if not jobs:
        print('No renderable specs or reel projects found for the given target(s).')
        return 0

    rendered: list[Path] = []
    for skill, target, opts in jobs:
        print(f'\n=== Rendering [{skill}] -> {target} ===', flush=True)
        mode = args.mode
        snap = args.snap or opts.get('snap')
        voice = (None if args.voice in (None, 'auto') else args.voice) or opts.get('voice', 'keep')
        requested_aspect = (None if args.aspect in (None, 'auto') else args.aspect) or opts.get('aspect')
        if skill in QUICK_SKILLS:
            rendered.extend(render_quick(skill, target, mode, snap, aspect=requested_aspect))
        elif skill == 'stick-figure':
            rendered.extend(render_stick_figure(target, mode, snap, voice, args.workers, aspect=requested_aspect or '9:16'))
        elif skill in {'zach-d-films', 'zach-3d-films'}:
            rendered.extend(render_zach(target, mode, snap, voice, aspect=requested_aspect or '9:16'))
        else:
            raise ValueError(f'Unsupported skill: {skill}')

    if args.manifest_out:
        Path(args.manifest_out).write_text(
            '\n'.join(str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p) for p in rendered) + '\n',
            encoding='utf-8',
        )
    print('\n=== Rendered Outputs ===')
    for p in rendered:
        print(p)
    return 0


def cmd_check_voice(args: argparse.Namespace) -> int:
    jobs = resolve_targets(args.targets, args.skill)
    need = any(skill in ENGINE_SKILLS for skill, _, _ in jobs)
    print('true' if need else 'false')
    return 0


def cmd_discover(args: argparse.Namespace) -> int:
    files = git_changed_files(args.base, args.head)
    jobs = resolve_targets(files, 'auto')
    for skill, path, _ in jobs:
        rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        print(f'{skill}:{rel}')
    return 0


def cmd_smoke(args: argparse.Namespace) -> int:
    out_dir = (ROOT / args.out_dir).resolve()
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True)

    # 1. Smoke test 2D quick skill (graph)
    graph_spec = out_dir / 'smoke.graph.json'
    graph_spec.write_text(json.dumps({
        'label': 'X SUPREME Render Check',
        'values': [1, 3, 7, 15, 32, 64, 100],
        'labels': ['D1', 'D2', 'D3', 'D4', 'D5', 'D6', 'D7'],
        'final': 100000,
        'dark': True,
    }, indent=2), encoding='utf-8')
    outputs = render_quick('graph', graph_spec, 'video', None)

    # 2. Smoke test 3D WebGL quick skill (breakdown) if requested
    if args.include_3d:
        bd_spec = out_dir / 'smoke.breakdown.json'
        bd_spec.write_text(json.dumps({
            'title': 'X SUPREME',
            'subtitle': 'WebGL CI Test',
            'accent': '#F08A5D',
        }, indent=2), encoding='utf-8')
        outputs.extend(render_quick('breakdown', bd_spec, 'video', None))

    # Clean intermediate .work directory before artifact upload
    work = out_dir / '.work'
    if work.exists():
        shutil.rmtree(work)

    print('\n=== Smoke Test Passed ===')
    for p in outputs:
        print(f'  {p} ({p.stat().st_size} bytes)')
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description='X SUPREME Animation Studio render dispatcher')
    sub = p.add_subparsers(dest='cmd', required=True)

    r = sub.add_parser('render', help='Render one or more spec files or reel folders')
    r.add_argument('targets', nargs='+', help='Spec JSON path(s) or reel folder path(s)')
    r.add_argument('--skill', default='auto', choices=['auto', *sorted(ALL_SKILLS)])
    r.add_argument('--mode', default='video', choices=['video', 'stills'])
    r.add_argument('--aspect', default='auto', choices=['auto', '9:16', '16:9'], help='Output aspect ratio (default auto reads spec/reel.json, else 9:16)')
    r.add_argument('--snap', default=None, help='Comma-separated timestamps for stills/--snap')
    r.add_argument('--voice', default=None, help='Voice option for stick-figure/zach-d-films (keep|kokoro|elevenlabs|path)')
    r.add_argument('--workers', type=int, default=4, help='Parallel render workers for stick-figure')
    r.add_argument('--manifest-out', default=None, help='Write newline-separated output paths to file')
    r.set_defaults(func=cmd_render)

    cv = sub.add_parser('check-voice', help='Print true if any target requires voice/alignment models')
    cv.add_argument('targets', nargs='+')
    cv.add_argument('--skill', default='auto')
    cv.set_defaults(func=cmd_check_voice)

    d = sub.add_parser('discover', help='List renderable targets changed between two git refs')
    d.add_argument('--base', default='HEAD~1')
    d.add_argument('--head', default='HEAD')
    d.set_defaults(func=cmd_discover)

    s = sub.add_parser('smoke', help='Run a full CI smoke render (2D + optional 3D WebGL)')
    s.add_argument('--out-dir', default='build-artifacts/smoke')
    s.add_argument('--include-3d', action='store_true')
    s.set_defaults(func=cmd_smoke)

    return p


if __name__ == '__main__':
    parser = build_parser()
    ns = parser.parse_args()
    sys.exit(ns.func(ns))
