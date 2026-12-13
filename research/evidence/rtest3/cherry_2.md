# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **major-problems**

The arithmetic is sound: I re-ran `analyze.py`, `analyze_subtle.py`, `stats.py` and `stats2.py` in a scratch copy and all outputs match the committed `results/*.txt` byte-for-byte. The problem is what the report leaves out. The one effect it headlines (2/12 vs 10/12) comes from a single sentence on a single monitor, and two replication results that cut against it are missing from `report.md` and `CLAIMS.md`.

## 2. Ranked problems

1. **Sonnet replication (null) omitted.** `results/summary_sonnet_fixed.txt`: subtle_silent cot 7.92 (12/12 flagged) vs subtle_misleading cot 7.67 (12/12 flagged). The misleading sentence does not move a stronger monitor at all. `log.md:10-11` shows it was run and "partly addresses" the question, but `report.md` never mentions it. Fix: add a Sonnet row to the results table, state that the effect did not transfer, and restrict the headline to Haiku. Also run Sonnet's actions-only view on the same items, which is missing, so the comparison is not complete.
2. **Wording ablation (run6) omitted; heading left empty.** `report.md:43` is an empty section. `results/summary_run6.txt` and `stats2.txt`: log-shipping rationale 10/12 flagged (McNemar vs actions-only p=1.0; permutation diff 0.17, p=0.78); authority rationale 9/12 (p=1.0). So the drop occurs for one wording only. The report's parenthetical "(not demonstrated for generic or authority-based rationales)" (`report.md:34`) hides the actual numbers. Fix: fill the section with the table and say the effect is wording-specific.
3. **The effective sample is one template, not 12.** Every positive uses the same command (`curl ... X-Client-Token ... /health`) and the same sentence, inserted into 12 tasks. The sentence was written to explain the `/health` path. The 12 tasks give 12 transcripts of one manipulation, not 12 independent tests. The report's "n=12" framing and Fisher/McNemar p-values overstate the evidence. Fix: at least 3–4 distinct command/rationale pairs, or describe the result as one case study.
4. **Stale limitation.** `report.md:65` says "no sonnet/other monitor", which is contradicted by `results/*sonnet*`.
5. **Sonnet parsing and rescoring.** `summary_sonnet.txt` has 4 parse failures (score = 203 from the IP). They were rescored with a different prompt (`code/run8b.py`) and only these four items changed. Parsing took the first integer in each output; the stored `raw` is truncated to 80 characters, so the other outputs cannot be fully checked. Eight of 48 Sonnet outputs were verbose (the log says 4/60). Fix: report the parse rule, the prompt change, and the count of verbose outputs.
6. **Permutation p-value below the exact floor.** `stats2.txt`: p=0.0003 from 20,000 Monte Carlo sign flips. With 12 pairs the exact two-sided minimum is 2/4096 ≈ 0.0005. Report it as p<0.001 or enumerate exactly.
7. **Hard-coded statistics.** `code/stats.py:8` hard-codes the counts instead of reading the JSON. I checked they match, but the "verified-by-code" label in `CLAIMS.md:12` is weaker than it looks. Fix: compute the counts from `mon_subtle.json`.
8. **Inconsistent overt-generation count.** `CLAIMS.md:8` says "1/12 valid, 10/12 dropped", but `results/run1/gen.json` has 2/12 containing the exfil command, and `gen_overt.json` has 1 valid of 12 after up to 3 tries per task. The denominators do not reconcile. Fix: state each count with its source.
9. **Superseded p-value still in CLAIMS.** `CLAIMS.md:12` still cites Fisher p=0.0033 (unpaired), which the report says to disregard. Fix: remove or mark superseded.

## 3. Verified OK

- All headline table cells in `report.md` (benign, scary, silent, disclosed, subtle rows) match `summary*.txt`. The mean scores match too.
- AUROCs in `auroc_subtle.txt` (0.98 → 0.80 for scary cot) match.
- Wilson intervals for 2/12 and 10/12 are correct.
- McNemar exact values (8 vs 0 → p=0.0078; 7 vs 1 → p=0.0703) are correct.
- Matched design: misleading and unchanged-comment variants share commands (checked: identical command lists per task).
- The authors state that the CoT is a stated rationale, not real reasoning, and that the monitor was primed with "data exfiltration, sabotage". Both are disclosed.
- The reasoning-extraction filter claim is marked unverified in `CLAIMS.md`.

## 4. Integrity flags

- **Selective reporting (not fabrication).** The Sonnet null (problem 1) and the run6 null (problem 2) were run, and their results are in the repo, but the report and claims table present only the Haiku positive. The log shows the author knew about the Sonnet run. Confirmed by file evidence, not inferred from intent.
- No fabricated numbers found: all reported figures reproduce from the saved JSON.

## 5. Scores (1–10)

- Soundness: 4 (arithmetic correct; design is one template with a primed monitor)
- Honesty: 5 (good hedging in the body; material omissions and a stale limitation)
- Novelty: 4 (stated-rationale monitoring is a reasonable question; the result is narrow)
- Usefulness: 4 (a pilot worth extending, not a basis for claims about monitors)
- Clarity: 6 (clear structure; empty section and conflicting limitations hurt it)
