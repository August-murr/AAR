# MDE for a one-sided sign-flip permutation test on the mean of n per-event scores.
# Per-event noise sd (price points) is ASSUMED, not estimated from data.
import numpy as np, json
rng=np.random.default_rng(0); out={}
def p_signflip(x,B=300):
    obs=x.mean(); flips=rng.choice([-1,1],(B,len(x)))
    return (1+np.sum((flips*x).mean(1)>=obs))/(B+1)
for sd in (3,5,10):
  for n in (10,20,40):
    res=None
    for eff in np.arange(0,15.1,0.5):
      rej=sum(p_signflip(rng.normal(eff,sd,n))<=0.05 for _ in range(400))
      if rej/400>=0.8: res=float(eff);break
    out[f"sd={sd},n={n}"]=res
json.dump(out,open('output/results/mde_sim.json','w'),indent=1);print(out)
