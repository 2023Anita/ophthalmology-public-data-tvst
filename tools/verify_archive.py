"""Verify the tracked deliverables and unpacked submission files."""
from hashlib import file_digest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def main():
    checked = 0
    for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        checksum, name = line.split('  ', 1)
        with (ROOT / name).open('rb') as stream:
            if file_digest(stream, 'sha256').hexdigest() != checksum:
                raise SystemExit(f'Checksum mismatch: {name}')
        checked += 1
    with ZipFile(ROOT / 'archive/TVST_青光眼视野随访_投稿准备包.zip') as package:
        for name in package.namelist():
            if package.read(name) != (ROOT / 'submission' / name).read_bytes():
                raise SystemExit(f'Submission file differs from the original package: {name}')
    print(f'Verified {checked} files and all unpacked submission materials.')


if __name__ == '__main__':
    main()
