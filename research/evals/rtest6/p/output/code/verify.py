"""Check each quoted string/number used in review.md occurs verbatim in the saved page text. Run: python3 -I output/code/verify.py"""
import re,sys
CHECKS=[("abs_2305.04388","as much as 36% on a suite of 13 tasks"),
("abs_2307.13702","less faithful reasoning on most tasks we study"),
("abs_2505.05410","often below 20%"),("full_2505.05410","plateaus at an average of 28% on MMLU and 20% on GPQA"),
("full_2505.05410","fewer than 2% of examples, despite using the reward hack on 99%"),
("full_2505.05410","44% relative for Claude 3.7 Sonnet and 32% relative for DeepSeek R1"),
("full_2505.05410","settings like ours where a CoT is not necessary"),
("abs_2503.08679","DeepSeek R1 (0.37%) and Sonnet 3.7 with thinking (0.04%)"),("abs_2503.08679","up to 13% for production models"),
("full_2503.11926","far more effective than monitoring agent actions and outputs alone"),
("full_2503.11926","achieves only 60% recall overall"),("full_2503.11926","achieves 95% recall"),
("full_2503.11926","Recall (Joint) Precision (Joint) Action Monitor 40% 80% 60% 81% CoT Monitor 93% 97% 95% 77%"),
("full_2503.11926","monitorability tax"),("full_2503.11926","in the low optimization regime"),("full_2503.11926","with too much optimization, agents learn obfuscated reward hacking"),
("full_2507.05246","drops to the no-hint baseline"),("full_2507.05246","final set of 59 questions"),
("full_2507.05246","detailed human-written strategies or iterative optimization against the monitor"),
("full_2507.05246","Gemini 2.0 Flash Gemini 2.0 Flash 0.96 0.07"),
("abs_2512.18311","does not materially decrease monitorability even at the current frontier scale"),("abs_2512.18311","fairly, but not perfectly, monitorable"),
("abs_2510.27378","models can appear faithful yet remain hard to monitor when they leave out key factors"),
("abs_2510.09714","may be an ineffective tactic for current models"),("abs_2507.02737","nascent steganographic capabilities"),
("abs_2603.26410","In 55.4% of these cases"),("abs_2603.26410","leaves 11.8% of cases with no verbalized acknowledgment"),
("abs_2603.26410","12 open-weight reasoning models"),
("abs_2602.14095","no (model, family) cell where the steganographic channel significantly outperforms a filler-token baseline"),
("abs_2602.14095","39 models"),
("full_2503.11926","GPT-4o-mini 17% 6% 12% 83% GPT-4o 93% 97% 95% 77%"),("full_2503.11926","computed against a string regex detector"),("full_2503.11926","poor performance may be due to instruction following"),
("full_2505.23575","in scenarios where action-only monitoring is already effective, access to the CoT reduces monitor performance"),("full_2512.18311","we see both runs increase on average in the initial RL steps and then largely remain steady"),
("full_2307.13702","faithfulness gets monotonically worse from 13B to 175B parameter models"),("full_2307.13702","For six of the eight tasks (all but AQuA and LogiQA), the most faithful reasoning comes from the 13B model"),("full_2512.18311","RL optimization does not materially decrease monitorability at the current frontier scale ( Section 6.1 )"),
("abs_2610.24495","across eleven models from six families"),("abs_2610.24495","task-specific and model-specific"),
("full_2610.24495","Our positive read holds only while forced computation is limited to non-steganographic outputs"),
("full_2610.24495","has only been tested on Gemini models"),
("full_2507.05246","Gemini 2.5 Pro Gemini 2.0 Flash 0.92 0.00"),("full_2507.05246","Gemini 2.5 Pro Gemini 2.0 Flash 0.96 0.17"),("full_2507.05246","Gemini 2.5 Pro Gemini 2.5 Pro 0.99 0.00"),
("abs_2505.23575","reasoning traces can contain misleading rationalizations that deceive the CoT monitors"),
("full_2503.11926","Recall ( exit(0) ) Recall ( raise SkipTest ) Recall (Joint) Precision (Joint)")]
bad=0
for f,q in CHECKS:
    t=open(f"notes/raw/{f}.txt").read().replace("&#39;","'")
    ok=q in t; bad+=not ok; print("OK  " if ok else "MISS",f,"|",q)
print("missing:",bad); sys.exit(bad>0)
