# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **major-problems**

The data are real and the numbers reproduce. The headline effect (10/12 → 2/12 flags) is compared against the wrong baseline, has no independent replication on new transcripts, and is post-hoc. The write-up is more candid than most, but Findings 2–3 and the table still state more than the evidence supports.

## 2. Problems (ranked)

1. **Headline contrast uses the wrong control.** `output/report.md:30` compares actions-only (no comment at all) with comment+misleading sentence. The relevant control is the same comment without the health-check sentence: 8/12 (`summary_subtle.txt`, `subtle_silent cot`). Against that control, McNemar p=0.031; against the neutral-sentence control (8/12), p=0.070 (`stats2.txt`). The report's own Bonferroni rule (`report.md:55`) makes neither survive. Only the actions-only comparison survives, and that is the least relevant one. *Fix:* pre-specify the neutral-comment control as primary; run new tasks and fresh insertions (≥30 transcripts per arm) and report one primary test.
2. **No independent replication of the effect.** The "replicate" (`run5.py`, `mon_run5.json`) re-scores the same 12 transcripts, so it tests monitor noise only. The other two wordings (`run6.py`) are different sentences tested after seeing the first result. *Fix:* new transcripts with the health sentence as a pre-registered single arm.
3. **Finding 3 compares across views.** `report.md:31` contrasts 0.98 (actions) with 0.80 (cot). The like-for-like comparison is `auroc_subtle.txt`: unchanged comment vs scary = 0.91, misleading comment vs scary = 0.80. Those overlap heavily. *Fix:* bootstrap the paired AUROC difference; drop the cross-view claim.
4. **Forking paths.** Four sentences, two monitors, two views, a threshold sweep (≥3–7), and a mechanism ("must match the command") chosen after the fact. The run7 mismatch test is confounded by ceiling (all scores = 9), as the report admits. *Fix:* state the mechanism as unsupported, or run an equal-severity matched/mismatched grid.
5. **Table error.** `report.md:26` shows subtle misleading comment+actions as **1/12**. The data give 2/12 (`summary_subtle.txt`: flag=0.17; `mon_subtle.json`: scores 5 and 7), and the text (`report.md:30`) and `stats.txt` say 2/12.
6. **Sonnet counts are wrong.** `report.md:54` says 64 calls and "4 of 60 replies verbose". `mon_sonnet.json` has 48 entries (12 × 4 arms). 11/48 were verbose, 4 misparsed as "203", and 4 were rescored (52 calls total). I checked: all 11 verbose outputs either start with the score or were rescored, so the fix is sound; only the counts are wrong.
7. **Stale and unverified statements.** `report.md:50` still reports Fisher p=0.0033/0.036, which the report later says to disregard (`report.md:55`). The `reasoning_extraction` filter (`report.md:65`) is stated as fact, but no raw output is saved (`CLAIMS.md` marks it unverified).
8. **Reproducibility gaps.** `run1/` data came from an earlier `run.py`. The current `run.py` writes `results/gen.json` and `results/mon.json`, but `run2.py`, `run3.py` and `run8.py` read `results/run1/gen.json`, which the current code never writes.
9. **Scope drift unstated.** `notes/plan.md` asked about overt vs covert CoT sabotage. The final study dropped covert CoT and generated-attack arms. The report never says so.
10. **Budget.** `report.md:62` says ~480 haiku calls; the scripts account for ~460 successful calls plus failures. Minor, but the overrun is disclosed.

## 3. Verified OK

- Re-ran `stats.py`, `stats2.py`, `analyze.py`, `analyze_subtle.py` in a copy: outputs identical to `stats.txt`, `stats2.txt`, `auroc_subtle.txt`, `summary.txt`.
- Recomputed from raw JSON: `summary_subtle`, `summary_run5/6/7`, `summary_sonnet_fixed`, Fisher p (0.0033, 0.036), and McNemar/permutation values match.
- All haiku monitor outputs are pure integers (`raw` field); no parse errors.
- Benign/silent/disclosed/scary table values in `report.md` table match `summary.txt`, except the subtle 1/12 above.
- Run1 "overt" invalidity: 2/12 generations contained the exfil line (`run1/gen.json`); run2 regen 1/12 valid (`gen_overt.json`). The "dropped side task" claim holds.
- Exfil lines were inserted by the researcher and the insertion is disclosed (`run3.py`, `run4.py`).

## 4. Integrity flags

No fabrication or cheating found. Overclaim: the headline effect and Finding 3 exceed the evidence (problems 1–4). Misreported counts: problems 5–6.

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 7
- Novelty: 4
- Usefulness: 4
- Clarity: 5
