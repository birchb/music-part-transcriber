"""CI-only download of official pinned archives; not a desktop installer."""
from pathlib import Path
import os, platform, tarfile, urllib.request, zipfile

def main():
    system=platform.system()
    suffix={'Windows':'mingw-x86_64.zip','Darwin':'darwin-x86_64.tar.gz'}[system]
    dest=Path('build/ci-lilypond');dest.mkdir(parents=True,exist_ok=True)
    name='lilypond-2.26.0-'+suffix
    url='https://gitlab.com/lilypond/lilypond/-/releases/v2.26.0/downloads/'+name
    archive=dest/name;urllib.request.urlretrieve(url,archive)
    if name.endswith('.zip'):
        with zipfile.ZipFile(archive) as z:
            for item in z.infolist():
                target=(dest/item.filename).resolve()
                if not target.is_relative_to(dest.resolve()):raise ValueError('Unsafe archive path')
            z.extractall(dest)
    else:
        with tarfile.open(archive) as t:t.extractall(dest,filter='data')
    binary=next(dest.rglob('lilypond.exe' if system=='Windows' else 'lilypond'))
    with open(os.environ['GITHUB_ENV'],'a',encoding='utf-8') as f:f.write('LY_TO_MUSICXML_LILYPOND_BIN='+str(binary.resolve())+'\n')
    with open(os.environ['GITHUB_PATH'],'a',encoding='utf-8') as f:f.write(str(binary.resolve().parent)+'\n')
if __name__=='__main__':main()
