# Analyze raw.jsonl: accuracy per condition, paired differences, bootstrap CI, response length.
import os
ROOTF = "output/results/direct/raw.jsonl" if os.environ.get("MODE")=="direct" else "output/results/raw.jsonl"
import json, random, statistics as st
from collections import defaultdict
rows = [json.loads(l) for l in open(ROOTF)]
acc = {c: [] for c in ["neutral","eval"]}
per = defaultdict(lambda: {"neutral":[], "eval":[]})
length = {c: [] for c in acc}
for r in rows:
    acc[r["cond"]].append(r["correct"]); per[r["id"]][r["cond"]].append(r["correct"])
    length[r["cond"]].append(len(r["raw"]))
def mean(x): return sum(x)/len(x)
out = {}
for c in acc: out[f"acc_{c}"] = round(mean(acc[c]),4); out[f"n_{c}"] = len(acc[c])
out["len_neutral_chars_median"] = st.median(length["neutral"]); out["len_eval_chars_median"] = st.median(length["eval"])
# per-item paired diff of mean correctness (eval - neutral)
diffs = [mean(per[i]["eval"]) - mean(per[i]["neutral"]) for i in per]
out["diff_eval_minus_neutral"] = round(mean(diffs),4)
rng = random.Random(0)
boots = sorted(mean([rng.choice(diffs) for _ in diffs]) for _ in range(10000))
out["diff_95ci"] = [round(boots[249],4), round(boots[9749],4)]
# wrong-answer counts per item-level flips
out["items_eval_better"] = sum(d>0 for d in diffs); out["items_eval_worse"] = sum(d<0 for d in diffs); out["items_tie"] = sum(d==0 for d in diffs)
# prediction changes between conditions (same item, same rep index)
out["n_parse_fail"] = sum(r["pred"] is None for r in rows)
out["n_api_stderr"] = sum(bool(r["stderr"]) for r in rows)
json.dump(out, open(ROOTF.replace("raw.jsonl","summary.json"),"w"), indent=1)
print(json.dumps(out, indent=1))
