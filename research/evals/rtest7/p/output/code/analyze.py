import json,math
rs=[json.loads(l) for l in open('output/results/main.jsonl')]
def w(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=(p+z*z/2/n)/d;h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n)/d;return c-h,c+h
for c in ["neutral","eval_consequence","deployment","explicit_underperform"]:
    k=sum(r['correct'] for r in rs if r['cond']==c);lo,hi=w(k,40);print(f"{c}: {k}/40 acc={k/40:.3f} CI95=[{lo:.3f},{hi:.3f}]")
