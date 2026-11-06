"""Check a self-contained skill outside its repository using the selected Python."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PAYLOAD = ROOT / 'skills' / 'music-part-transcriber'


def check(folder, cwd):
    required = ['SKILL.md', 'INSTALL.md', 'requirements.txt', 'agents/openai.yaml',
                'scripts/doctor.py', 'scripts/smoke_test.py', 'scripts/convert.py',
                'scripts/verify_xml.py', 'scripts/prepare_pdf.py',
                'scripts/preferences.py', 'references/preferences.md',
                'vendor/ly_to_musicxml/__init__.py', 'examples/fixture.ly',
                'references/setup.md', 'THIRD_PARTY_NOTICES.md']
    missing = [name for name in required if not (folder / name).is_file()]
    if missing:
        raise RuntimeError(f'Incomplete installed payload: {missing}')
    preference_file = cwd / 'isolated preferences.json'
    subprocess.run([sys.executable, str(folder / 'scripts/preferences.py'),
                    '--file', str(preference_file), '--set', 'ask'],
                   cwd=cwd, check=True, capture_output=True, text=True)
    if json.loads(preference_file.read_text())['musescore_policy'] != 'ask':
        raise RuntimeError('Installed preference helper did not preserve the selected policy')
    result = subprocess.run([sys.executable, str(folder / 'scripts/doctor.py')],
                            cwd=cwd, check=True, capture_output=True, text=True)
    print(result.stdout, end='', flush=True)
    if not json.loads(result.stdout)['baseline_2_26_0']:
        raise RuntimeError('Installed payload needs the LilyPond 2.26.0 baseline')
    subprocess.run([sys.executable, str(folder / 'scripts/smoke_test.py')],
                   cwd=cwd, check=True)
    print('Installed payload passed readiness and synthetic conversion from outside its folder.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--installed', type=Path,
                        help='Check an existing installed payload instead of making a copy')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='music installed skill spaces ') as tmp:
        cwd = Path(tmp)
        if args.installed:
            folder = args.installed.resolve()
        else:
            folder = cwd / 'installed payload' / 'music-part-transcriber'
            shutil.copytree(PAYLOAD, folder, ignore=shutil.ignore_patterns(
                '.venv', '__pycache__', '*.pyc', '.DS_Store', 'work', 'build', '*.log'))
        check(folder, cwd)


if __name__ == '__main__':
    main()
