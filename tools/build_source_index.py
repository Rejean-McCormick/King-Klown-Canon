from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[1]
base=ROOT/'CORPUS'
rows=[]
for p in sorted(base.rglob('*')):
    if p.is_file():
        data=p.read_bytes()
        rows.append((p.relative_to(ROOT).as_posix(),len(data),hashlib.sha256(data).hexdigest()))
lines=['# Source index — vue générée','', '> GENERATED FILE — do not edit manually.','', '| Path | Bytes | SHA-256 |','|---|---:|---|']
for path,size,h in rows:
    lines.append(f'| `{path}` | {size} | `{h}` |')
(ROOT/'GENERATED/source-index.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f'Indexed {len(rows)} corpus files.')
