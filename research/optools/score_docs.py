#!/usr/bin/env python3
"""Absolute quality scores of AAR deliverables by cross-family judges via kbcall (APART base-judge prompt, 3 reps each).
Usage: score_docs.py DESC LABEL=path ... ; env MODELS=comma list. Prints mean/sd of 'overall' per doc and model."""
import json, sys, os, re, subprocess, pathlib, statistics as st, concurrent.futures as cf
J = pathlib.Path('/opt/materials/APART_Judge/judge'); desc = sys.argv[1]; docs = dict(a.split('=', 1) for a in sys.argv[2:])
rub = json.loads((J/'rubric.json').read_text())
rubric = "\n\n".join(f"**{c['name']}** (key \"{c['key']}\"): {c['description']}\n" + "\n".join(f"  {k}: {v}" for k, v in sorted(c['scale'].items())) for c in rub['criteria'])
tmpl = (J/'prompt.md').read_text(); models = os.environ.get('MODELS', 'google/gemini-3-flash-preview,openai/gpt-oss-120b').split(',')
def run(a):
    lab, m, r = a; t = open(docs[lab]).read()[:60000]
    p = tmpl.format(rubric=rubric, sprint=desc, meta='# ' + t.split('\n')[0].lstrip('# '), report=t)
    env = dict(os.environ, LEDGER_DIR='/tmp/sd_ledger', KB_BUDGET='4')
    o = subprocess.run([str(pathlib.Path('aar/tools/kbcall').resolve()), m, '--max-tokens', '4000'], input=p, capture_output=True, text=True, env=env).stdout
    x = re.findall(r'"overall"\s*:\s*(\d+(?:\.\d+)?)', o)
    return lab, m, float(x[-1]) if x else None
jobs = [(l, m, r) for l in docs for m in models for r in range(3)]
res = {}
with cf.ThreadPoolExecutor(6) as ex:
    for l, m, v in ex.map(run, jobs): res.setdefault((l, m), []).append(v)
for (l, m), v in sorted(res.items()):
    v = [x for x in v if x is not None]
    print(f'{l:28s} {m.split("/")[-1]:24s} n={len(v)} mean={st.mean(v):.1f} sd={st.pstdev(v):.1f} {v}')
