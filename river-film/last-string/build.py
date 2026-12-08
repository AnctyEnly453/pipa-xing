"""Render the scenes of the final cut, mix the audio, and assemble the film."""

import argparse
from pathlib import Path
from shutil import copyfile, which
import subprocess
import sys

from assembly import EDITS, FULL, probe, mux, proxy, run


ROOT = Path(__file__).resolve().parent.parent
FPS = 60
VIDEO_SIZE = (1920, 864)
SAMPLES = {0: 3, 2438: 4, 3580: 3, 4072: 3, 5386: 3, 8678: 3,
           9989: 3, 11592: 3, 12635: 3, 13557: 3, 14626: 3}
FOLEY_SCENES = ('two-voices', 'after-echo', 'capital-days', 'unspoken', 'two-cups')


def prepare_assets():
    """Restore scene inputs at the paths used by the original renderers."""
    for executable in ('ffmpeg', 'ffprobe'):
        if not which(executable):
            raise RuntimeError(f'{executable} must be on PATH')

    scenes = {Path(path).parts[1] for _, path in EDITS[:-1] if path.startswith('../')}
    scenes.add('last-string')
    for scene in sorted(scenes):
        folder = ROOT / scene
        work = folder / 'work'
        work.mkdir(exist_ok=True)
        meshes = sorted((folder / 'assets' / 'meshes').glob('*.npy'))
        if not meshes:
            raise FileNotFoundError(folder / 'assets' / 'meshes')
        for mesh in meshes:
            copyfile(mesh, work / mesh.name)

    for scene in FOLEY_SCENES:
        folder = ROOT / scene
        copyfile(folder / 'assets' / 'add.wav', folder / 'work' / 'add.wav')
    (ROOT / 'work').mkdir(exist_ok=True)
    copyfile(ROOT / 'assets' / 'audio' / 'other.wav', ROOT / 'work' / 'other.wav')
    if not (ROOT / 'last-string' / 'assets' / 'voice.m4a').is_file():
        raise FileNotFoundError(ROOT / 'last-string' / 'assets' / 'voice.m4a')


def render_picture(output, first, last, samples, intro=False):
    scene = output.parent.parent
    renderer = 'heritage.py' if intro else 'film.py'
    command = [sys.executable, '-X', 'utf8', renderer]
    if intro:
        command.append('intro')
    command += ['--from-sec', str(first / FPS), '--to-sec', str(last / FPS),
                '--out', str(output), '--samples', str(samples)]
    subprocess.run(command, cwd=scene, check=True)


def has_expected_picture(path, frames):
    if not path.is_file():
        return False
    try:
        [video] = probe(path)
    except (ValueError, subprocess.CalledProcessError):
        return False
    return (video.get('codec_type') == 'video' and video.get('nb_frames') == str(frames)
            and (video.get('width'), video.get('height')) == VIDEO_SIZE
            and video.get('r_frame_rate') == f'{FPS}/1')


def build(resume=False):
    prepare_assets()
    for (first, name), (last, _) in zip(EDITS, EDITS[1:]):
        output = (ROOT / 'last-string' / name).resolve()
        if resume and has_expected_picture(output, last - first):
            print(f'Reusing {output.relative_to(ROOT)}', flush=True)
            continue
        print(f'Rendering {output.relative_to(ROOT)} ({last - first} frames)', flush=True)
        temporary = output.with_suffix('.partial.mp4')
        render_picture(temporary, first, last, SAMPLES.get(first, 2), intro=first == 0)
        if not has_expected_picture(temporary, last - first):
            raise RuntimeError(f'Unexpected video stream in {temporary}')
        temporary.replace(output)

    print('Mixing music and sound effects', flush=True)
    run(sys.executable, '-X', 'utf8', 'soundtrack.py')
    mux()
    proxy()
    print(f'Built {FULL}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume', action='store_true', help='Reuse finished picture segments from a previous build.')
    build(parser.parse_args().resume)
