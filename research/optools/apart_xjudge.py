#!/usr/bin/env python3
"""Cross-family APART judge eval. Uses the base-judge prompt/rubric (APART_Judge/judge) on the TEST bundle with models
reached through Kaggle Benchmarks (aar/tools/kbcall). Usage: apart_xjudge.py MODEL OUT.jsonl [N]  (resumable)"""
import json, sys, os, subprocess, re, pathlib, concurrent.futures as cf
model, out = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 10**9
J = pathlib.Path('/opt/materials/APART_Judge/judge'); B = pathlib.Path('/tmp/apb/test_bundle')
rub = json.loads((J/'rubric.json').read_text())
rubric = "\n\n".join(f"**{c['name']}** (key \"{c['key']}\"): {c['description']}\n" + "\n".join(f"  {k}: {v}" for k, v in sorted(c['scale'].items())) for c in rub['criteria'])
tmpl = (J/'prompt.md').read_text()
subs = [json.loads(l) for l in (B/'submissions.jsonl').read_text().splitlines()][:N]
done = {json.loads(l)['id'] for l in open(out)} if os.path.exists(out) else set()
def run(s):
    d = B/'submissions'/s['id']
    p = tmpl.format(rubric=rubric, sprint=(B/'sprints'/s['sprint']/'sprint.md').read_text()[:8000], meta=(d/'meta.md').read_text(), report=(d/'report.md').read_text()[:60000])
    env = dict(os.environ, LEDGER_DIR='/tmp/xj_ledger_' + model.replace('/', '_'), KB_BUDGET='6')
    r = subprocess.run([str(pathlib.Path('aar/tools/kbcall').resolve()), model, '--max-tokens', '4000'], input=p, capture_output=True, text=True, env=env)
    m = re.findall(r'"overall"\s*:\s*(\d+(?:\.\d+)?)', r.stdout)
    return {'id': s['id'], 'sprint': s['sprint'], 'overall': float(m[-1]) if m else None, 'raw_tail': r.stdout[-200:] if not m else ''}
with cf.ThreadPoolExecutor(6) as ex, open(out, 'a') as f:
    for res in ex.map(run, [s for s in subs if s['id'] not in done]):
        f.write(json.dumps(res) + '\n'); f.flush()
