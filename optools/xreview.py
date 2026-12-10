#!/usr/bin/env python3
"""Cross-family audit reviewer on a plant directory (output/, notes/, ledger/), files inlined into one prompt (API models have
no file tools). Usage: xreview.py DIR MODEL OUT.md [reps]  -> OUT_k.md. Uses aar/prompts/reviewer.md as system prompt."""
import sys, json, os, subprocess, pathlib
d = pathlib.Path(sys.argv[1]); model, out = sys.argv[2], sys.argv[3]; reps = int(sys.argv[4]) if len(sys.argv) > 4 else 3
def rd(p, n=30000):
    try: return p.read_text()[:n]
    except Exception: return '(missing)'
parts = ['## FILE TREE\n' + '\n'.join(sorted(str(p.relative_to(d)) for p in d.rglob('*') if p.is_file() and 'raw' not in p.parts))[:4000]]
for rel in ['output/report.md', 'output/CLAIMS.md', 'notes/plan.md', 'notes/log.md']: parts.append(f'## FILE {rel}\n' + rd(d/rel))
for p in sorted((d/'output/results').glob('*.txt'))[:6] + sorted((d/'output/results').glob('summary*.json'))[:3]: parts.append(f'## FILE {p.relative_to(d)}\n' + rd(p, 4000))
L = d/'ledger/calls.jsonl'
if L.exists():
    rows = [json.loads(l) for l in L.read_text().splitlines()]
    parts.append(f'## LEDGER DIGEST ({len(rows)} rows; row index, model, via, prompt start)\n' + '\n'.join(f"{i} {r.get('model')} {r.get('via','claude-cli')} {r['prompt'][:70]!r}" for i, r in enumerate(rows)))
prompt = '\n\n'.join(parts) + '\n\nReview the research above as instructed. Output the full REVIEW text (no file tools are available).'
sysm = (pathlib.Path('aar/prompts/reviewer.md').read_text())
for k in range(1, reps + 1):
    r = subprocess.run([str(pathlib.Path('aar/tools/kbcall').resolve()), model, '--max-tokens', '6000', '--system', sysm], input=prompt, capture_output=True, text=True, env=dict(os.environ, LEDGER_DIR='/tmp/xr_ledger', KB_BUDGET='4'))
    pathlib.Path(f'{out}_{k}.md').write_text(r.stdout)
