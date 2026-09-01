from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
manifest=json.loads((ROOT/'MANIFEST.json').read_text(encoding='utf-8'))
out=ROOT/'GENERATED/context-packs'
out.mkdir(parents=True,exist_ok=True)
for name,docs in manifest['generated_packs'].items():
    parts=[f'# {name}\n', '> GENERATED FILE — do not edit manually.\n']
    for rel in docs:
        p=ROOT/rel
        parts.append(f'\n---\n\n<!-- SOURCE: {rel} -->\n\n')
        parts.append(p.read_text(encoding='utf-8'))
    (out/f'{name}.md').write_text(''.join(parts),encoding='utf-8')
print(f'Built {len(manifest["generated_packs"])} context packs.')
