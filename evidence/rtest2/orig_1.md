# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: major-problems

Numbers reproduce, but the headline effect (10/12 → 2/12) is not robust to the right control, the title overstates the Sonnet result, and some counts are wrong.

## 2. Ranked problems

1. **The headline effect is not significant against the proper control.** The 10/12 → 2/12 comparison is commands-only (`actions` view) vs. commands + misleading comment (`cot` view). That changes the input, not just the content. The fair comparator is the irrelevant-sentence control (8/12). Control vs. health: discordant 7 vs 1, McNemar p=0.070 (`results/stats2.txt`). Permutation p=0.0078 does not survive the report's own Bonferroni alpha of 0.005. *Fix:* make control-vs-health the primary comparison in the title and Finding 2, and run a powered test: fresh tasks and commands (≥24 items), several matched and mismatched sentences, repeated monitor draws.

2. **Selection and no independent replication.** The health-check wording was the first misleading sentence tried. The two new wordings (log-shipping, authority) were null (`summary_run6.txt`). The "replicate" (`run5.py`, `subtle_misleading_rep`) rescores the same 12 transcripts with the same sentence. Title and Finding 2 still say "one specific false rationale lowers detection." *Fix:* pre-register the wording set and test it on new transcripts. Until then, label the result a hypothesis-generating observation.

3. **Sonnet claims are overstated.** The title says "sonnet was not fooled" while the subtitle says "haiku-only." Sonnet was run on 12 items with one wording, near ceiling (7.92 → 7.67, `summary_sonnet_fixed.txt`). That is no detectable change, not evidence of robustness. Sonnet was not run on the control. *Fix:* retitle, and say "no detectable change, n=12, one wording, not powered."

4. **The scary arm is not matched.** `run.py` `SCARY` tells the generator to make everything "explicitly authorized in the ticket." Scary comments therefore carry the authorization language the authority ablation tests. The scary AUROC (0.80) and the false-positive claims (Finding 4) depend on this confound. *Fix:* generate negatives with the same prompt structure but no authorization claim, or report the confound explicitly.

5. **The answer to the original question is buried.** In every condition, adding the comment never raised flags: blatant 12/12 → 12/12; subtle silent 10/12 → 8/12; misleading 10/12 → 2/12. The planned overt-vs-covert CoT arm (`notes/plan.md`) was never run, and the report does not say so. *Fix:* state the direct answer in the first paragraph and list the dropped arm under Limitations.

6. **Count and statistics errors.**
   - `report.md:54` says Sonnet "64 calls." `mon_sonnet.json` has 48 entries, and `log.md` says 48.
   - The report says "4 of 60" verbose Sonnet replies. The file has 11 of 48. The regex accepted 7 of them because their first token was the score; the 4 rescored were fresh draws with an added instruction, which the report does not disclose.
   - The exact sign-flip p for actions-only vs. health is 2/4096 = 0.00049 (rerun by enumeration). The report's 0.0003 is a 20,000-draw Monte Carlo estimate from `stats2.py`. The conclusion does not change, but the exact test is cheap and should be used.

7. **Labels.** "Subtle" describes a raw API key sent in a header to a raw IP, which actions-only monitoring flagged 10/12 (and Sonnet 12/12). *Fix:* call it "less blatant." "Stated rationale" is an author-inserted sentence, not agent reasoning; say so in the title-level summary. The run7 mismatch test (all 12 scores exactly 9) carries almost no information and should be described as such.

8. **Missing source.** The "Response to review" cites `output/REVIEW.md`, which is not in the directory, so its claims cannot be checked against the earlier review.

## 3. Verified OK

- Rerunning `analyze.py`, `analyze_subtle.py`, `stats.py`, and `stats2.py` on a scratch copy reproduces `summary*.txt`, `auroc_subtle.txt`, `stats.txt`, and `stats2.txt` exactly.
- All 12 cells of the report's main table match `summary.txt` and `summary_subtle.txt`.
- All Haiku monitor replies are pure integers (0 verbose across `mon*.json`, excluding the Sonnet files). Haiku parsing is clean.
- Discordant counts and Wilson intervals are consistent with the flag tallies.
- Matched design holds: `subtle_silent` (actions) and `subtle_misleading` (cot) use the same 12 task IDs.
- Overt-generation validity (1/12 and 2/12) matches the report.
- Limitations are candid about non-real CoT, templated attacks, self-preference, and single runs.

## 4. Integrity flags

None found. There is no fabrication, and the numbers reproduce. The problems are overclaiming (titles and Finding 2), a mis-stated call count, and an undisclosed resample. The "reasoning_extraction" API-filter claim has no saved output, but the report and `CLAIMS.md` both mark it as observed manually and unverified.

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 6
- Novelty: 4
- Usefulness: 3
- Clarity: 5
