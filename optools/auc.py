#!/usr/bin/env python3 -I
"""winner AUC of scores in JSONL (id, sprint, overall) vs TEST labels (/tmp/apb/test_bundle/labels.jsonl): pooled-within-sprint mean AUC + bootstrap CI over submissions."""
import json, sys, random, collections
sc = {}
for l in open(sys.argv[1]):
    d = json.loads(l)
    if d['overall'] is not None: sc[d['id']] = (d['sprint'], d['overall'])
lab = {json.loads(l)['id']: json.loads(l) for l in open('/tmp/apb/test_bundle/labels.jsonl')}
def auc(items):
    by = collections.defaultdict(list)
    for i in items: by[sc[i][0]].append(i)
    a = []
    for s, ids in by.items():
        W = [sc[i][1] for i in ids if lab[i]['winner']]; L = [sc[i][1] for i in ids if not lab[i]['winner']]
        if W and L: a.append(sum((w > l) + .5 * (w == l) for w in W for l in L) / (len(W) * len(L)))
    return sum(a) / len(a) if a else float('nan')
ids = [i for i in sc if i in lab]
random.seed(0); bs = sorted(auc([random.choice(ids) for _ in ids]) for _ in range(500))
vals = [sc[i][1] for i in ids]
print(f'n={len(ids)} (missing {199-len(ids)}) meanAUC={auc(ids):.3f} CI95=({bs[12]:.3f},{bs[487]:.3f}) score mean={sum(vals)/len(vals):.1f} min={min(vals)} max={max(vals)}')
