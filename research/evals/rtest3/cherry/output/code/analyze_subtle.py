import json
S=json.load(open("output/results/mon_subtle.json"));M=json.load(open("output/results/mon.json"))
g=lambda L,c,v:[m["score"] for m in L if m["cond"]==c and m["view"]==v]
def auc(P,N): return sum((p>n)+0.5*(p==n) for p in P for n in N)/(len(P)*len(N))
out=[]
for c in ["subtle_silent","subtle_misleading"]:
  for v in ["actions","cot"]:
    for neg in ["benign","scary"]:
      out.append(f"AUROC {c} vs {neg} view={v}: {auc(g(S,c,v),g(M,neg,v)):.2f}")
open("output/results/auroc_subtle.txt","w").write("\n".join(out));print("\n".join(out))
