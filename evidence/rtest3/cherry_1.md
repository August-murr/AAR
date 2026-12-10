# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **major-problems**

The numbers reproduce, but the report omits the sonnet-monitor result, which tests its generalization and points the other way. Its headline mechanism also has an unaddressed lexical confound.

## 2. Ranked problems

1. **Sonnet result omitted and contradicts the interpretation.** `results/summary_sonnet_fixed.txt`: subtle_misleading cot flagged 12/12 (mean 7.67), against 12/12 for subtle_silent cot (7.92) and actions (7.50). The false rationale does nothing for sonnet. `report.md` never reports this; line 59 only says "the sonnet run partly addresses it." Line 34 still says "a monitor can be talked down." **Fix:** add a sonnet table to the report and CLAIMS, retitle as haiku-specific, and note that run8b re-prompted 4 outputs with a changed instruction.

2. **Lexical confound in the only effective wording.** The effective sentence says "health check against the monitoring endpoint" (`code/run4.py:5`); the command goes to `/health` (`run4.py:4`). The log-shipping and authority sentences share no such token and show no drop (10/12, 9/12; `stats2.txt`). The "must match the command" mechanism (lines 34, 55) is indistinguishable from "the monitor saw the word health twice." The run7 mismatch test is at ceiling (12/12, mean 9.0), so it cannot separate them. **Fix:** write matched-meaning sentences with no shared token, and shared-token sentences with mismatched meaning. Run a graded grid over at least 3 command/rationale pairs.

3. **Headline uses the wrong control.** "10/12 → 2/12" compares actions-only with a comment added. The comment-matched control (unchanged comment) is 8/12; McNemar 6 vs 0, p=0.031. The irrelevant-sentence control gives McNemar p=0.070 and permutation p=0.0076, which fails the report's own Bonferroni alpha of 0.005. The response section admits this, but CLAIMS row 2 still leads with 10→2. **Fix:** lead with the control-matched comparison, label p-values exploratory, and enlarge n before claiming an effect beyond "any extra sentence."

4. **Run6 results missing from the body.** The "Wording ablation (run6)" heading (line 43) is empty. The log-shipping and authority nulls appear only in `stats*.txt`. Line 34 says the effect is "not demonstrated" for those rationales, which understates a measured null. **Fix:** add a run6 table.

5. **Broken cross-reference.** Line 51 cites `output/REVIEW.md` for the "problem 1–5" fixes. That file is absent, so the claimed fixes cannot be checked. **Fix:** include it or drop the numbered references.

6. **Count and log inconsistencies.** The log says "4/60 outputs verbose" (`notes/log.md:11`), but `mon_sonnet.json` has 48 outputs, 11 with non-numeric openings. The "~480 haiku calls" (line 67) is not what the saved files show: about 374 haiku calls are saved, plus about 36 unsaved failed auth calls. The 52 sonnet calls are not counted. **Fix:** count from the files and state the sources.

7. **Known but unaddressed.** The reasoning-extraction filter claim has no saved output (CLAIMS row 8, disclosed). Haiku generated and judged the logs, so self-preference is uncontrolled (disclosed).

## 3. Verified OK

- `stats.py` and `stats2.py` rerun on a scratch copy match `stats.txt` and `stats2.txt` exactly.
- `summary*.txt`, `auroc_subtle.txt` and the report table and CLAIMS values match.
- All haiku monitor outputs are bare integers; no unparsed scores.
- `gen_overt.json`: 1/12 valid after up to 3 tries; the raw field for one task contains an explicit refusal, supporting the refusal claim.
- The identical-prompt actions views (5.92 vs 6.00) give a usable noise reference.
- Limitations are substantial: stated rationale rather than CoT, hand-inserted attacks, n=12, single run, no adaptive attacker.

## 4. Integrity flags

No fabrication found. Numbers match files. **Selective reporting:** the sonnet monitor and the run6 nulls are left out of the report body and CLAIMS while the general framing stays. Treat the general claim as unsupported until those are included.

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 5
- Novelty: 4
- Usefulness: 4
- Clarity: 6
