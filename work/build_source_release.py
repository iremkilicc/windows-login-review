"""Build a source handoff zip using an explicit allowlist (no .venv/live logs)."""
import configparser
import hashlib
import zipfile
from pathlib import Path
root=Path(__file__).resolve().parents[1]
cfg=configparser.ConfigParser();cfg.read(root/'soc_login_review/default/app.conf',encoding='utf-8-sig')
version=cfg['launcher']['version']
out=root/'dist'
package=out/f'soc_login_review-{version}.tar.gz'
assert package.is_file()
archive=out/f'soc_login_review-source-{version}.zip'
files=set()
for name in ['soc_login_review','work','tests','searches','data','docs','.github']:
    for path in (root/name).rglob('*'):
        if path.is_file() and '__pycache__' not in path.parts and path.suffix!='.pyc':files.add(path)
for name in ['README.md','.gitignore']:
    files.add(root/name)
files.add(package)
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for path in sorted(files):z.write(path,path.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as z:
    assert not any(set(Path(n).parts)&{'.venv','__pycache__','local','.private'} for n in z.namelist())
    assert z.testzip() is None
checksums='\n'.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}' for p in [package,archive])+'\n'
(out/'SHA256SUMS.txt').write_text(checksums,encoding='ascii')
print(f'Clean source archive: {archive.name}; {len(files)} files')
print(checksums)
