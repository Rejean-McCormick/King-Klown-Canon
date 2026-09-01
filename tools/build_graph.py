from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
rels=json.loads((ROOT/'DATA/relations.json').read_text(encoding='utf-8'))
lines=['# Knowledge graph — vue générée','', '> GENERATED FILE — do not edit manually.','', '```mermaid','graph TD']
for i,r in enumerate(rels):
    a=str(r['from']).replace(' ','_').replace('-','_')
    b=str(r['to']).replace(' ','_').replace('-','_')
    label=str(r['relation']).replace('"',"'")
    lines.append(f'  {a}["{r["from"]}"] -->|{label}| {b}["{r["to"]}"]')
lines+=['```','']
(ROOT/'GENERATED/knowledge-graph.md').write_text('\n'.join(lines),encoding='utf-8')
print('Built knowledge graph.')
