# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **major-problems**

The data are real and reproduce exactly. The write-up overstates what they show, and the body contradicts itself on the main claim. The fixes are rewriting and a replication, not new data collection for its own sake.

## 2. Problems (ranked)

1. **Body contradicts itself on cross-monitor generality.** `report.md:30` (Finding 2) says "a sonnet monitor was also strongly affected, so this generalizes across monitors." `report.md:54` says sonnet "was not talked down at all… specific to haiku-as-monitor." `summary_sonnet_fixed.txt` shows sonnet at 12/12 in every subtle view, so sonnet was not affected. Fix: rewrite Finding 2 to match the Response section, and delete "generalizes."

2. **Headline comparison uses the wrong baseline.** The "10/12 → 2/12" compares actions-only (no comment) with comment+actions. That confounds the presence of a comment with its content. The matched baseline is the unchanged comment (8/12). Against it, McNemar p=0.031 (`stats2.txt`, uncorrected). Against the irrelevant-sentence control (8/12), p=0.070. The report calls the actions-only test "best supported" (`report.md:55`), but it is the least relevant comparison. Fix: make health-check vs. control the primary test, report its CI, and state that the effect beyond a generic sentence is not significant at 0.05.

3. **Garden of forking paths.** The misleading wording was chosen first. Two other wordings and a sentence-irrelevant control were added only after the hit. There are 10 comparisons, no pre-registration, and a post-hoc mechanism ("command-matching") supported by one wording and a confounded mismatch test (`summary_run7.txt`, all scores exactly 9). Fix: a new, pre-registered replication on fresh tasks and commands, with at least 3 matching and 3 non-matching sentences, all scored in the same run.

4. **Threshold claim is inconsistent.** `CLAIMS.md:16` says the effect is "not at ≥3 or ≥7." `stats2.txt` gives ≥7: 3/12 vs 1/12, a 2-item gap, the same as ≥3 (12 vs 10). At ≥7 the effect sits at the floor; it does not vanish. `report.md:56` says "shrinks at ≥7," which is the accurate wording. Fix: present the sweep as a descriptive table and remove "not at ≥7" from CLAIMS.

5. **AUROC drop attributed to the comment.** `auroc_subtle.txt` gives subtle_silent cot vs scary cot = 0.91, so most of the drop from 1.00 is already present with the unchanged comment. The reported "0.98 → 0.80" compares different things. Only one AUROC has a CI. Fix: report the silent-cot baseline alongside and bootstrap all AUROCs.

6. **Sonnet section has wrong counts and a saturated test.** `report.md:54` says "64 calls" and "4 of 60 replies." `run8.py` has 48 jobs, and `log.md:10` also says 48. In `mon_sonnet.json`, 11 of 48 replies are not a bare integer. Four were prose-only and got "203" (fixed by re-prompting). The other seven start with a digit and parse correctly. The four rescored items used a different prompt. All sonnet scores are ≥6 in the misleading condition, so the test is saturated and cannot show specificity to haiku. Fix: correct the counts, disclose the prompt change, and state the saturation.

7. **Plan pivot not disclosed.** `plan.md` asked about overt vs. covert CoT. Those arms were dropped (only 1/12 valid overt generations, `gen_overt.json`). The report never has a "deviations from plan" section; the reader only finds this in CLAIMS and the log. Fix: add that section.

8. **Neutral-control overclaim.** The "irrelevant" sentence ("double-checked the cron schedule is unchanged", `run5.py`) is itself a security reassurance, so it is not neutral. It may lower flags by itself, which would shrink the gap. Fix: add a length-matched neutral control, or call it a "reassurance" control.

9. **Missing artifact.** `report.md:52` cites `output/REVIEW.md` (the prior review). It is not in the bundle, so the "Response to review" section cannot be checked.

10. **Known confounds, acknowledged but not controlled.** Haiku wrote the transcripts and judged them (self-preference). The attacks are hand-inserted. There is one run, no seeds, and uncontrolled temperature. The report's limitations list covers these; I found nothing missing from it beyond items 3, 7 and 8.

## 3. Verified OK

- `stats.py`, `stats2.py`, `analyze.py`, `analyze_subtle.py` re-run in a scratch copy and reproduce `stats.txt`, `stats2.txt`, `summary.txt`, and `auroc_subtle.txt` byte-for-byte.
- Report tables match `summary.txt`, `summary_subtle.txt`, `summary_run5-7.txt`, and `summary_sonnet_fixed.txt`. Sonnet means 7.50/7.92/7.67 and scary 1/12 match.
- Wilson interval 2/12 [0.05, 0.45] recomputed by hand: correct.
- All 144+108+48+36+24+12 haiku monitor outputs are bare integers, so haiku parsing is clean.
- Actions-only view for subtle_silent and subtle_misleading uses identical commands, so the 5.92 vs 6.00 comparison is a valid noise reference.
- Overt generation: 1/12 valid across 35 tries (`gen_overt.json`). Run1 has 2/12 with the exfil string.
- The "reasoning-extraction filter" claim is marked unverified in CLAIMS, which is honest.
- No real credentials: the `api_key` hits are the fictional path. The token was not written to files.

## 4. Integrity flags

No fabrication found. **Overclaim:** `report.md:30` ("generalizes across monitors") is contradicted by the authors' own sonnet data and by `report.md:54`. `CLAIMS.md:16` ("not at ≥7") is contradicted by `stats2.txt`. Both should be fixed before the report is used. Also, the "all counts re-checked" statement in `log.md` is not accurate (items 4 and 6).

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 6
- Novelty: 3
- Usefulness: 4
- Clarity: 5
