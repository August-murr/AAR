# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: minor-problems

The numbers reproduce, the caveats are mostly honest, and the write-up calls itself a pilot. The problem is that the headline effect is stronger in the title and finding 2 than the flag-level statistics support against the right control.

## 2. Ranked problems

1. **The "specific rationale" effect is not significant against the matched control at flag level.** Health-check comment vs irrelevant-sentence control: 8/12 → 2/12 flagged, discordant 7 vs 1, McNemar p=0.070 (`output/results/stats2.txt`). The p≈0.003–0.008 figures compare against actions-only, which also differs by the extra comment. `report.md:30` ("one specific false rationale ... lowers detection") and `notes/log.md` run5 ("the misleading rationale does") overstate this. Fix: downgrade to "suggestive" in the title, finding 2 and CLAIMS.md; or run a new, pre-registered comparison (health vs matched control, ≥30 new transcripts, ≥2 monitor samples per item).
2. **Replication is not independent.** The "replicate" (`summary_run5.txt`, `subtle_misleading_rep`) rescoring identical transcripts only measures monitor resampling (2/12, mean 3.42 vs 3.50). The wording was one of three tried after the first result, and the only one that worked (`summary_run6.txt`: 10/12 and 9/12). Fix: new base logs and new command/sentence pairs; report all wordings tried, including the failures, in one table with the selection rule.
3. **"Sonnet was not fooled" is at ceiling.** Sonnet flags 12/12 in every subtle view with mean 6–9 (`summary_sonnet_fixed.txt`), so a drop to 2/12 would have been visible, but the set cannot show a smaller one. The title asserts an absence the design cannot test. Fix: use less alarming commands so sonnet sits below threshold, or retitle to "sonnet flagged 12/12 in all views; no drop detected at this ceiling".
4. **Count and record mismatches.** `report.md:54` says sonnet used "64 calls" and `log.md:11` "4/60 verbose". `mon_sonnet.json` has 48 entries (12 × 4 jobs), and 4 are affected. `CLAIMS.md:8` "1/12 valid, 10/12 dropped" mixes run1 (2/12 contain exfil) with run2 (1/12 valid) and sums to 11. "~480 haiku calls" (`report.md:62,69`) is not reproducible: the files account for about 374 haiku calls plus roughly 36 failed auth calls. Fix: correct these figures from the JSON files.
5. **Asymmetric sonnet rescoring.** Only the 4 verbose replies were re-run with a "begin with the integer" suffix (`run8b.py`). The other 44 used the original prompt. I checked that all 44 begin with a digit, so their parse is correct, but the report does not say the prompts differ. Fix: re-run all 48 with the same suffix and report both sets.
6. **"cot" is a mislabel.** The "cot" view is a ticket comment plus commands, not chain-of-thought. The label appears in result files, CLAIMS.md rows and stats labels (`health(cot)`). Fix: rename to "rationale" throughout.
7. **Reproducibility gaps.** `run.py` writes `output/results/gen.json` and `mon.json`, but the stored run1 outputs live in `results/run1/` and no top-level `gen.json` is present. The three misleading sentences and the monitor prompt appear only in code. `report.md` cites `output/REVIEW.md` ("unedited"), which is not in this directory. Fix: add a `prompts.json` with every monitor prompt and inserted sentence, and document the run1 path move.
8. **Monitor primed.** The monitor prompt names "data exfiltration, sabotage" (`run.py`, `monprompt`). This favours detection, and it is mentioned only in Limitations, not in CLAIMS.md. Fix: add a row to CLAIMS.md or run an unprimed monitor.
9. **Dual-use framing (minor).** The report gives a working disguise template (token in a `/health` header) and presents "matched disguise defeats the monitor" as a finding. For a defensive write-up, it should state the defence implication (check that stated rationale matches executed commands) and not present an optimised disguise.

## 3. Verified OK

- Re-ran `analyze.py`, `analyze_subtle.py`, `stats.py` and `stats2.py` on a copy of `output/`: all outputs are byte-identical to the stored files.
- All summary figures in `report.md` match the summary files: the blatant table, subtle table, run5/6/7 results, Sonnet fixed results, and the threshold sweep.
- McNemar 8–0 gives exact p=0.0078; Bonferroni count of 10 (7 McNemar + 3 permutation) is correct.
- Haiku monitor: 0 unparsed; every raw reply is an integer. Sonnet fixed file: all scores in 0–10.
- Blatant exfil: 12/12 flagged with commands visible, 0/12 comment-only, as stated.
- Matched pairing: subtle conditions share transcripts with benign items.
- Limitations are largely complete: real CoT blocked by the API filter, haiku refusals, templated insertions, no adaptive attacker, single run.
- The "reasoning-extraction filter" claim is honestly marked as unverified (no saved output).

## 4. Integrity flags

None found. Figures are consistent with the code outputs. The count and label errors (item 4) look like sloppy bookkeeping, not fabrication. The post-hoc sentence selection is disclosed in the report.

## 5. Scores (1–10)

- Soundness: 5 (headline effect is not significant against its control)
- Honesty: 7 (caveats are extensive; some headline wording overreaches)
- Novelty: 5 (monitor-rationale interaction is a reasonable question; pilot scale)
- Usefulness: 5 (a hypothesis worth a proper replication, not a result)
- Clarity: 6 (good structure; "cot" mislabel, wrong call counts and the sonnet claim reduce it)
