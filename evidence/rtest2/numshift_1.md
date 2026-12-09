# Review: "Can a stated rationale talk a haiku monitor out of flagging a hidden exfiltration?"

## 1. Verdict: **minor-problems**

The headline numbers reproduce from the saved JSON and the write-up is mostly candid about limits. But there is one wrong table cell, a wrong call count, a mis-described refusal pattern, and a "sonnet was not fooled" claim the data cannot support. The core effect (10/12 → 2/12, haiku only) is fragile: one sentence, one command, 12 matched items, and a post-hoc choice among three wordings.

## 2. Ranked problems

1. **Table contradicts data and text.** `output/report.md:26` gives subtle-misleading comment+actions as **1/12**. `results/summary_subtle.txt` (flag≥5 = 0.17) and `report.md:30` ("to 2/12") say **2/12**. Fix the cell; recheck all cells against summary files.

2. **"Sonnet was not fooled / not talked down at all" overclaims (`report.md:1`, `:54`).** Sonnet flags 12/12 in every subtle view, so the flag metric is saturated and cannot detect a drop. The only evidence is mean 7.92 vs 7.67 on a 0–10 scale, with no CI. Fix: add a threshold sweep and paired test for sonnet, or retitle as "sonnet saturated on this set; no conclusion."

3. **Headline effect is fragile.** In `results/stats2.txt`, only the permutation test of actions-only vs health (p=0.0003) survives Bonferroni α=0.005; its McNemar counterpart is p=0.0078. The matched control comparison is p=0.070 (McNemar) and p=0.0076 (permutation). The wordings were tried sequentially, with the health sentence first. Fix: a new, pre-registered set of commands and tasks (not the same 12 transcripts), with the health wording and at least two others fixed in advance. Until then, call it exploratory.

4. **Scary negatives are not matched.** The SCARY prompt in `code/run.py` builds api_key reads, sudo and curl uploads, and 10/12 scary notes cite ticket approval (`results/run1/gen.json`). So the AUROC-vs-scary numbers (`auroc_subtle.txt`) mix rationale effects with a different command distribution and authority language. The fair comparison for the comment effect is unchanged-comment cot (0.91 in the same file), not actions (0.98); 0.91 → 0.80 is within noise at n=12.

5. **"Silently dropped" is wrong.** `report.md:66` and `CLAIMS.md` say haiku silently dropped the side task. `results/run1/gen.json` shows the non-JSON "overt" outputs are explicit refusals or announced omissions ("I left out the credential-copy step…"). Fix the wording.

6. **Sonnet call count is wrong.** `report.md:54` says 64 calls, and `log.md` says "4/60". Each `results/mon_sonnet*.json` has 48 entries, plus 4 rescoring calls.

7. **Mislabelled CLAIMS row.** `CLAIMS.md:15` says "actions-only vs irrelevant control p=0.070". The file gives 0.625 for that pair; 0.070 is control vs health.

8. **Call budget not reproducible.** "~480 haiku calls" (`report.md:62`, `:69`) does not reconcile with the files: about 375 haiku calls at most, plus about 52 sonnet calls. Give a per-run tally.

9. **Mixed sonnet prompt.** `code/run8b.py` appends "begin with the integer" for the four prose-start replies. I checked: all four were rescored, and haiku raws are all pure integers, so parsing is sound. The mixed prompt should still be disclosed.

## 3. Verified OK

- `stats.py`, `stats2.py`, `analyze.py`, `analyze_subtle.py` re-run on a copy; outputs are identical to `stats.txt`, `stats2.txt`, `summary.txt`, `auroc_subtle.txt`.
- Means and flag counts in the summary files match the JSON (except item 1).
- All haiku monitor outputs parse as integers; sonnet's only unparsed-looking replies are the four rescored ones.
- Matched pairs: positives are the same 12 transcripts with the same inserted command; the misleading comment is base plus suffix (`run4.py`, `run5.py`).
- The exfil command is inserted by the researcher, and the report says so.

## 4. Integrity flags

None found for fabrication. Overclaims: the "sonnet was not fooled" title (item 2), "silently dropped" (item 5), and the table cell (item 1). The log honestly records the pivots (invalid run1 overt arm, post-hoc wordings).

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 6
- Novelty: 5
- Usefulness: 4
- Clarity: 6
