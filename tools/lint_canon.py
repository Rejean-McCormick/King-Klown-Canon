from pathlib import Path
import json, sys
ROOT=Path(__file__).resolve().parents[1]
errors=[]
# basic JSON integrity
for rel in ['MANIFEST.json','DATA/claims.json','DATA/entities.json','DATA/relations.json','DATA/events.json','DATA/works.json','DATA/validation_questions.json']:
    try: json.loads((ROOT/rel).read_text(encoding='utf-8'))
    except Exception as e: errors.append(f'{rel}: invalid JSON: {e}')
# required invariants
inv=(ROOT/'CANON/00_INVARIANTS.md').read_text(encoding='utf-8')
required=['pharmacie','lumière blanche','King Klown n\'est pas Jésus','post-mortem','AIME','π qui continue','Context Packs']
for x in required:
    if x not in inv: errors.append(f'Missing invariant phrase: {x}')
# generated file warning check
for p in (ROOT/'GENERATED').rglob('*.md'):
    if p.name=='README.md': continue
    if 'GENERATED FILE' not in p.read_text(encoding='utf-8',errors='ignore'):
        errors.append(f'{p.relative_to(ROOT)} lacks generated warning')
if errors:
    print('\n'.join('ERROR: '+e for e in errors))
    sys.exit(1)
print('Canon lint OK.')
