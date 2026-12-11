"""Verify and install the frozen skill without overwriting an existing path."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest', type=Path, help='Full destination skill directory')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    source = root / 'skill-creator'
    manifest = json.loads((root / 'SHA256SUMS.json').read_text(encoding='utf-8'))
    with zipfile.ZipFile(root / 'skill-creator.zip') as archive:
        if archive.testzip() is not None:
            parser.error('Archive CRC verification failed.')
        files = {info.filename.removeprefix('skill-creator/'): archive.read(info)
                 for info in archive.infolist() if not info.is_dir()}
        if any(not info.filename.startswith('skill-creator/') for info in archive.infolist()):
            parser.error('Unexpected archive root.')
    if any(Path(name).is_absolute() or '..' in Path(name).parts or '\\' in name or ':' in name for name in files):
        parser.error('Unsafe archive path.')
    actual = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
    if actual != manifest:
        parser.error('Source files do not match the frozen SHA-256 manifest.')
    home = Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex').expanduser()
    dest = (args.dest or home / 'skills' / 'skill-creator').expanduser().absolute()
    if dest.exists() or dest.is_symlink():
        parser.error(f'Destination already exists; back it up outside skills first: {dest}')
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.mkdir()
    for name, data in files.items():
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    installed = {p.relative_to(dest).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in dest.rglob('*') if p.is_file()}
    if installed != manifest:
        raise RuntimeError(f'Installed-file verification failed: {dest}')
    print(f'Installed and verified {len(installed)} files. Use this explicit skill path:')
    print(dest / 'SKILL.md')


if __name__ == '__main__':
    main()
