import subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for script in ['build_context_packs.py','build_graph.py','build_timelines.py','build_source_index.py']:
    subprocess.check_call([sys.executable,str(ROOT/'tools'/script)])
subprocess.check_call([sys.executable,str(ROOT/'tools/lint_canon.py')])
