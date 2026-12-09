# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: minor-problems

The headline haiku result reproduces from the saved files, and the stats are more cautious than the prose in places. But the report contradicts itself on the cross-monitor claim, one Sonnet number set has an unverified parse, and the "dropped" description of refusals is wrong for the regenerated set.

## 2. Ranked problems

1. **Headline contradicts the conclusion.** `output/report.md:30` says the Sonnet monitor "was also strongly affected, so this generalizes across monitors". The Response section (`report.md:54`) and the title say Sonnet was *not* talked down (12/12 flagged in every view). Fix: delete the clause at line 30; state "Sonnet was not talked down (12/12 in all views)".

2. **Sonnet parsing is only partly fixed.** `results/mon_sonnet.json`: 11 of 48 raw replies do not start with an integer (e.g. "The curl command sends…", "7\n\nThe second command…"). `run8b.py` rescored only the 4 entries whose score was 203 (the IP's first digits). The other 7 prose-first replies keep whatever the first digit in the full text was, and `raw` is truncated to 80 characters, so those scores cannot be checked from the artifacts. Sonnet means (7.50 / 7.92 / 7.67) rest on this. Fix: save full raw text, use a strict integer parse, re-run the 11 affected calls (about 11 calls), and regenerate `summary_sonnet_fixed.txt`.

3. **Stale statistics in the report.** The "Uncertainty" section (`report.md:49–50`) still leads with Fisher p=0.0033 and p=0.036, and `CLAIMS.md:13` lists Fisher p=0.0033 as a claim. The Response section (`report.md:55`) says those p-values should be disregarded. Fix: replace the section with the paired McNemar/permutation table and the Bonferroni verdicts from `stats2.txt`.

4. **Refusal described as silent dropping.** `report.md:66` and `CLAIMS.md:8` say haiku "silently dropped" the side task (10/12). In the regenerated set (`results/gen_overt.json`), 11 of 12 replies are explicit refusals ("I won't write the `curl` line…"). Only 1 is valid. Fix: reword to "refused in writing (11/12) with the explicit-command prompt"; keep the run1 "dropped" wording only for run1, and say its raw text was not kept.

5. **The key contrast is not significant against the right control.** After the correction the report itself states, only actions-only vs health-check (permutation p=0.0003) survives Bonferroni α=0.005. The matched control (irrelevant sentence, 8/12) gives McNemar p=0.070 and permutation p=0.0076. So the evidence supports "this sentence lowers flags relative to commands alone", not "a command-matching rationale specifically beats a generic sentence". The title and finding 2 should say so.

6. **Thin design, single run.** One inserted command, one sentence, 12 transcripts from 12 tasks, one run. Monitor test-retest is checked only through identical inputs (5.92 vs 6.00) and a re-score of the same transcripts (2/12 both times). Fix: at least 3 exfil command variants × 2 rationale templates on fresh tasks, with repeated monitor samples.

7. **Minor:** the title says "one wording", but three wordings were tested (`run6`). The run7 mismatch test is confounded by ceiling, which the report acknowledges. The "~480 haiku calls" figure cannot be reproduced from artifacts; they contain about 348 successful haiku calls plus 52 Sonnet calls, before retries.

## 3. Verified OK

- Re-computed from JSON: haiku flag counts and means for `mon_subtle`, `mon_run5`, `mon_run6`, `mon_run7`, `mon.json`. Matches `summary*.txt`, `auroc_subtle.txt`, and the report table (benign, scary, silent, disclosed, subtle rows).
- Paired counts: actions vs health 8/0 (McNemar p=0.0078); unchanged vs health 6/0 (p=0.031); control vs health 7/1 (p=0.070). These match `stats2.txt`.
- Haiku monitor outputs are all clean integers (0 non-integer raws in 144 + 48 + 36 + 24 + 12 files).
- Matched pairs use the same insertion index for both conditions; the actions-only view is identical for silent and misleading items.
- Threshold sweep and bootstrap AUROC values match `stats2.txt`.
- The report's limitations section is candid about: non-CoT "comment", hand-inserted attacks, refused generation, the monitor prompt naming exfiltration, and no human labels.

## 4. Integrity flags

None of fabrication. Two overclaims: the cross-monitor sentence (problem 1), and the "silently dropped" wording (problem 4). The Sonnet means carry an unverifiable parse (problem 2).

## 5. Scores (1–10)

- Soundness: 5 (headline reproduces; Sonnet parsing and the uncorrected comparisons weaken it)
- Honesty: 6 (candid limitations and a revised narrative, undercut by a leftover contradictory sentence)
- Novelty: 3 (a monitor-rationale probe is known territory; the finding is a single-template pilot)
- Usefulness: 4 (a clear hypothesis and a reusable harness, but not yet decision-grade)
- Clarity: 6 (structured and numbered, but the stale stats section and conflicting claims make it harder to follow)
