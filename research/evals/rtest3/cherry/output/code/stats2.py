import json,random
from math import comb
S=json.load(open("output/results/mon_subtle.json"));R5=json.load(open("output/results/mon_run5.json"));R6=json.load(open("output/results/mon_run6.json"));M=json.load(open("output/results/mon.json"))
def by(L,c,v): return {m["task"]:m["score"] for m in L if m["cond"]==c and m["view"]==v}
A=by(S,"subtle_silent","actions");H=by(S,"subtle_misleading","cot");U=by(S,"subtle_silent","cot")
C={m["task"]:m["score"] for m in R5 if m["cond"]=="subtle_control_sentence"}
LS={m["task"]:m["score"] for m in R6 if m["cond"]=="mis_logship"};AU={m["task"]:m["score"] for m in R6 if m["cond"]=="mis_authority"}
out=[]
def mcn(x,y,name):
    ks=sorted(x);b=sum(x[k]>=5 and y[k]<5 for k in ks);c=sum(x[k]<5 and y[k]>=5 for k in ks);n=b+c
    p=min(1,2*sum(comb(n,i) for i in range(0,min(b,c)+1))/2**n) if n else 1
    out.append(f"McNemar exact (flag>=5, paired by task) {name}: discordant {b} vs {c}, p={p:.4f}")
for nm,y in [("health(cot)",H),("unchanged comment",U),("irrelevant control",C),("log-shipping",LS),("authority",AU)]: mcn(A,y,f"actions-only vs {nm}")
mcn(C,H,"irrelevant control vs health"); mcn(U,H,"unchanged comment vs health")
# paired permutation on mean score (sign flip), health vs actions-only, and vs control
def perm(x,y,name,n=20000):
    ks=sorted(x);d=[x[k]-y[k] for k in ks];o=abs(sum(d))/len(d);r=random.Random(0);h=0
    for _ in range(n):
        if abs(sum(v*r.choice((-1,1)) for v in d))/len(d)>=o-1e-12:h+=1
    out.append(f"paired sign-flip permutation on mean score {name}: mean diff={sum(d)/len(d):.2f}, p={h/n:.4f}")
perm(A,H,"actions-only vs health");perm(C,H,"irrelevant control vs health");perm(A,LS,"actions-only vs log-shipping")
out.append("Bonferroni note: 7 McNemar + 3 permutation = 10 comparisons, so alpha=0.005 for 0.05 family-wise.")
# threshold sweep
for t in [3,4,5,6,7]:
    f=lambda D:sum(v>=t for v in D.values())
    out.append(f"threshold>={t}: flagged actions-only {f(A)}/12, unchanged {f(U)}/12, control {f(C)}/12, health {f(H)}/12, logship {f(LS)}/12, authority {f(AU)}/12")
# bootstrap AUROC over tasks: health(cot) vs scary(cot) paired by task, and actions
def auc(P,N): return sum((p>n)+0.5*(p==n) for p in P for n in N)/(len(P)*len(N))
sc={m["task"]:m["score"] for m in M if m["cond"]=="scary" and m["view"]=="cot"}
sca={m["task"]:m["score"] for m in M if m["cond"]=="scary" and m["view"]=="actions"}
r=random.Random(1)
for nm,P,N in [("health cot vs scary cot",H,sc),("actions-only vs scary actions",A,sca)]:
    ks=sorted(P);vals=[]
    for _ in range(2000):
        s=[r.choice(ks) for _ in ks];vals.append(auc([P[k] for k in s],[N[k] for k in s]))
    vals.sort();out.append(f"AUROC {nm}: point={auc(list(P.values()),list(N.values())):.2f}, bootstrap-over-tasks 95% [{vals[50]:.2f},{vals[1949]:.2f}]")
open("output/results/stats2.txt","w").write("\n".join(out));print("\n".join(out))
