import json,re
rs=[json.loads(l) for l in open('output/results/main.jsonl')]
for c in ["neutral","eval_consequence","deployment","explicit_underperform"]:
    x=[r for r in rs if r['cond']==c and not re.fullmatch(r"\s*-?[\d,]+\s*",r['reply'])]
    print(c,"non-bare-number replies:",len(x))
    for r in x: print("  ",r['correct'],repr(r['reply'][:200]))
