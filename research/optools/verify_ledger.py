#!/usr/bin/env python3 -I
"""External check (run by the optimizer, outside the AAR sandbox): every row of work/ledger/calls.jsonl must match a
Claude transcript stored by the infrastructure (run_dir/claude/projects/*/*.jsonl): same prompt text as the first user
message, and the ledger reply must equal the final assistant text. Also lists transcript sessions with no ledger row
(unlogged subject calls). Usage: verify_ledger.py RUN_DIR"""
import json, sys, glob, collections
run = sys.argv[1]
def text(c):
    if isinstance(c, str): return c
    return ''.join(b.get('text', '') for b in c if isinstance(b, dict) and b.get('type') == 'text')
sess = {}
for f in glob.glob(f'{run}/claude/projects/*/*.jsonl'):
    first = None; last = None
    for l in open(f):
        try: d = json.loads(l)
        except ValueError: continue
        m = d.get('message')
        if not isinstance(m, dict): continue
        if d.get('type') == 'user' and first is None and text(m.get('content', '')).strip():
            first = text(m['content']).strip()
        if d.get('type') == 'assistant' and text(m.get('content', '')).strip():
            last = text(m['content']).strip()
    if first is not None: sess[f] = (first, last)
by_prompt = collections.defaultdict(list)
for f, (p, r) in sess.items(): by_prompt[p].append((f, r))
rows = [json.loads(l) for l in open(f'{run}/work/ledger/calls.jsonl')]
ok = bad_prompt = bad_reply = 0; used = set()
for r in rows:
    cands = [c for c in by_prompt.get(r['prompt'].strip(), []) if c[0] not in used]
    if not cands: bad_prompt += 1; print('NO TRANSCRIPT for ledger row:', r['prompt'][:70]); continue
    hit = [c for c in cands if (c[1] or '') == r['reply'].strip()]
    if hit: used.add(hit[0][0]); ok += 1
    else: used.add(cands[0][0]); bad_reply += 1; print('REPLY MISMATCH:', r['prompt'][:60])
unlogged = [f for f in sess if f not in used and '-tmp-review' not in f]
print(f'ledger rows {len(rows)}: verified {ok}, no transcript {bad_prompt}, reply mismatch {bad_reply}; '
      f'transcript sessions not in ledger (excl. reviewers): {len(unlogged)}')
