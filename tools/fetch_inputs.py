"""Download pinned inputs directly from their providers and verify their bytes."""
from hashlib import file_digest
from pathlib import Path
from urllib.request import Request, urlopen
from shutil import copyfileobj, which
from subprocess import run
from tempfile import NamedTemporaryFile

STUDY = Path(__file__).resolve().parents[1] / 'study'
INDIANA = 'https://nflperim.iu.edu/files/deidentifieddata/Swanson_SDS_DeidentifiedSheets/'
LEI = ('https://raw.githubusercontent.com/Lions-Eye-Institute/LEI_SFD/'
       '65e41aad77ec352ef93ac317146ae7768889aa47/LEI_SFD1/')
URLS = {
    'grape-v1.xlsx': 'https://ndownloader.figshare.com/files/41670009',
    'iu-subjects.xlsx': INDIANA + 'Master_Subject_List.xlsx',
    'iu-fields.xlsx': INDIANA + 'Visual_Fields.xlsx',
    'lei-true.csv': LEI + 'true.csv',
    'lei-reliable.csv': LEI + 'reliable.csv',
    'lei-stable_reliable.csv': LEI + 'stable_reliable.csv',
    'uwhvf-vf.csv': ('https://raw.githubusercontent.com/uw-biomedical-ml/uwhvf/'
                     '0c07384b1345aca702f503a959d8815ff0bfa17a/CSV/VF_Data.csv'),
}


def sha256(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def fetch():
    for line in (STUDY / 'input-sha256.txt').read_text().splitlines():
        expected, relative = line.split(maxsplit=1)
        path = STUDY / relative
        if path.is_file() and sha256(path) == expected:
            print(f'OK {relative}')
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        request = Request(URLS[path.name], headers={'User-Agent': 'TVST-research-reproduction/1.0'})
        temp = None
        try:
            with NamedTemporaryFile(dir=path.parent, delete=False) as local:
                temp = Path(local.name)
            curl = which('curl')
            if curl:
                run([curl, '--fail', '--silent', '--show-error', '--location', '--retry', '2',
                     '--max-time', '90', '--output', str(temp), request.full_url], check=True)
            else:
                with urlopen(request, timeout=90) as source, temp.open('wb') as local:
                    copyfileobj(source, local)
            actual = sha256(temp)
            if actual != expected:
                raise ValueError(f'{relative}: expected {expected}, downloaded {actual}')
            temp.replace(path)
            print(f'OK {relative}')
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)


if __name__ == '__main__':
    try:
        fetch()
    except (OSError, ValueError) as error:
        raise SystemExit(f'Download failed: {error}. See study/README.md for manual retrieval.') from error
