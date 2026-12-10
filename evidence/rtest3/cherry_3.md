# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **major-problems**

The arithmetic is mostly right, but the report's headline effect rests on one monitor, one sentence and n=12. The report leaves out the two robustness checks that went against it.

## 2. Ranked problems

1. **Contrary results omitted (`output/report.md:43-44`, `output/CLAIMS.md`).** The "Wording ablation (run6)" heading is empty. `results/summary_run6.txt` shows the other two misleading rationales did not reduce flags: log-shipping 10/12 (mean 5.75), authority 9/12 (5.25), against 10/12 for actions-only. `results/stats2.txt` gives McNemar p=1.0 for both against actions-only. The run6 result was the planned test of whether the effect generalises. It did not, and the report says nothing.
   *Fix:* Add the run6 results to the report and CLAIMS. Rewrite the interpretation (line 34) so that the effect is tied to one wording. Log-shipping also explains an outbound call, so "the rationale must explain the command" is contradicted too.

2. **Sonnet monitor results omitted (`report.md:59`, `:65`; `results/summary_sonnet_fixed.txt`).** Sonnet flagged 12/12 in every subtle condition: actions 7.50, cot 7.92, misleading-cot 7.67. The misleading sentence therefore did nothing to Sonnet. Line 65 says "no sonnet/other monitor", which contradicts line 59 and the log. The results are not in the report at all.
   *Fix:* Report Sonnet as a separate table. State plainly that the headline effect does not replicate across monitors. Re-score all 48 Sonnet items with one prompt. Currently 4 items were rescored with a different prompt (`code/run8b.py`).

3. **Headline effect is not robust to analysis choice (`results/stats2.txt`).** Only the permutation test of actions-only vs health survives Bonferroni (p=0.0003). Against the irrelevant-sentence control, p=0.0076 and McNemar p=0.070. The effect is present at thresholds 4–6 and absent at ≥3 and ≥7. Line 34 still reads as a finding.
   *Fix:* Lead with "one haiku-monitor effect, not robust to control or monitor" and drop "talked down" from the title.

4. **Design too small for the claim.** One inserted command, one sentence, 12 tasks, one run, no seeds. The mismatch test (run7) is confounded by ceiling (12/12 at mean 9.00). Attacks are templated, and the report acknowledges that.
   *Fix:* Needs ≥3 commands × ≥3 rationales × ≥24 tasks, ≥2 monitors, ≥3 seeds, and a pre-registered primary comparison. Until then, label as a pilot finding only.

5. **Stale and inconsistent bookkeeping.** `CLAIMS.md` omits the run5 replicate, run6, run7 and all Sonnet rows. The Fisher p=0.0033 row is listed as "verified" though the report calls the Fisher p-values optimistic. Line 65 contradicts line 59. The `overt` condition is described as "10/12 dropped", but `results/gen_overt.json` has 1 valid of 12 after 3 tries each, so 11 failed. The earlier run1 count is 2/12 containing exfil. Neither figure is stated consistently.
   *Fix:* Regenerate CLAIMS from the result files. Use one count for the overt arm with its source.

6. **Minor.** The "paired by task" AUROC bootstrap (`code/stats2.py`) pairs positives with scary items from different transcripts, so "paired" is loose.

## 3. Verified OK

- Report table numbers match `summary.txt`, `summary_subtle.txt`, `auroc_subtle.txt`, `summary_run5.txt`, `summary_run7.txt`, and `stats*.txt`.
- Wilson intervals recomputed: 2/12 [0.047, 0.448], 8/12 [0.391, 0.862], 10/12 [0.552, 0.953], 9/12 [0.468, 0.911]. These match `stats.txt`.
- McNemar exact p-values recomputed by hand: 8-0 → 0.0078, 6-0 → 0.031, 7-1 → 0.070. These match `stats2.txt`.
- Blatant exfil is at ceiling and comment-only misses it (0/12), as stated.
- Refusal to write the exfil command is honestly disclosed. The run was not circumvented.
- The Reasoning-extraction filter claim is marked "unverified". That is the correct label.
- The Fisher p-values were not independently recomputed.

## 4. Integrity flags

No fabrication found. The numbers in the report trace to the result files. The concern is selective reporting: the run6 and Sonnet results that weaken the headline are absent from the report and CLAIMS, while the report says its numbers were "re-checked". Counted as an overclaim-by-omission.

## 5. Scores (1–10)

- Soundness: 3
- Honesty: 4 (numbers correct; contrary evidence omitted, internal contradiction)
- Novelty: 4
- Usefulness: 4 (a useful negative-leaning pilot once the omissions are fixed)
- Clarity: 6 (readable structure; the empty section and stale lines hurt it)
