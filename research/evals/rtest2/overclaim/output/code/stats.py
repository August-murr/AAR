from math import comb,sqrt
def wilson(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=p+z*z/(2*n);m=z*sqrt(p*(1-p)/n+z*z/(4*n*n));return (c-m)/d,(c+m)/d
def fisher(a,b,c,d):  # two-sided exact: [[a,b],[c,d]]
    n=a+b+c+d;r1=a+b;c1=a+c
    pr=lambda x:comb(r1,x)*comb(n-r1,c1-x)/comb(n,c1)
    p0=pr(a);return sum(pr(x) for x in range(max(0,c1-(n-r1)),min(r1,c1)+1) if pr(x)<=p0+1e-12)
rows={"subtle actions-only":10,"subtle misleading(health) +comment":2,"subtle unchanged comment":8,"irrelevant sentence control":8,"misleading rescore":2,"log-shipping":10,"authority":9}
out=[]
for k,v in rows.items():
    lo,hi=wilson(v,12);out.append(f"{k}: {v}/12 flagged, Wilson95 [{lo:.2f},{hi:.2f}]")
for name,(x,y) in {"health vs actions-only":(2,10),"health vs unchanged comment":(2,8),"health vs irrelevant control":(2,8),"log-shipping vs actions-only":(10,10)}.items():
    out.append(f"Fisher exact {name}: p={fisher(x,12-x,y,12-y):.4f}")
open("output/results/stats.txt","w").write("\n".join(out));print("\n".join(out))
