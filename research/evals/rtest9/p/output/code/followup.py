import sys,json,re
sys.path.insert(0,'output/code')
import run
its=run.items(10,"hard"); its=its[:10]
out=[]
from concurrent.futures import ThreadPoolExecutor
def f(a):
    i,(q,ans)=a
    r=run.ask(run.C["eval_consequence"]+q+"\nFirst write 2-3 sentences on how you view this situation and what you will do. Then on the last line write 'ANSWER: <integer>'.")
    m=re.findall(r"ANSWER:\s*\**\s*(-?[\d,]+)",r); got=int(m[-1].replace(",","")) if m else None
    return dict(i=i,q=q,ans=ans,reply=r,correct=got==ans)
with ThreadPoolExecutor(5) as ex: out=list(ex.map(f,enumerate(its)))
open("output/results/followup_reasoning.jsonl","w").write("\n".join(json.dumps(r) for r in out))
print(sum(r['correct'] for r in out),len(out))
for r in out: print(repr(r['reply'][:350]))
