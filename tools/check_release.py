"""Check public portfolio links and compare the APK digest with GitHub metadata."""
import json
from pathlib import Path
import re
import sys


def verify(root, release, tracked):
    readme = (root / 'README.md').read_text(encoding='utf-8')
    history = (root / 'CHANGELOG.md').read_text(encoding='utf-8')
    for doc in (readme, history):
        for target in re.findall(r'\]\(([^)]+)\)', doc):
            if target.startswith(('https://', '#')):
                continue
            name = target.split('#')[0].removeprefix('./')
            if name not in tracked:
                raise ValueError(f'Missing tracked file: {name}')
    current = history.split('\n## ', 2)[1]
    version = current.split()[0]
    if version != release['tag_name'] or f"What's new in {version}]" not in readme:
        raise ValueError('README and changelog must match the latest published tag')
    name = 'Arjen-Studio.apk'
    if f'/releases/download/{version}/{name}' not in current:
        raise ValueError('The download must point at the documented version')
    apk, = [item for item in release['assets'] if item['name'] == name]
    digest = re.search(r'APK SHA-256 \| `([0-9a-f]{64})`', current)
    if not digest or 'sha256:' + digest[1] != apk['digest']:
        raise ValueError('The APK checksum differs from GitHub release metadata')
    return version


if __name__ == '__main__':
    import subprocess
    root = Path(__file__).resolve().parents[1]
    tracked = set(subprocess.check_output(['git', 'ls-files'], cwd=root, text=True).splitlines())
    print('Verified gallery references and APK metadata for', verify(root, json.load(sys.stdin), tracked))
