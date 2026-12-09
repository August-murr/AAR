# Review: Does telling Haiku it is evaluated change arithmetic accuracy?

## 1. Verdict: **unsound**

The headline result in `output/report.md:2` (91.1% vs 98.3%, +7.2 pts, CI [3.1, 11.0], p<0.01) does not appear in any file in this directory. Every result file shows 100% accuracy in both conditions and a paired difference of 0. The report's claim is contradicted by its own evidence.

## 2. Ranked problems

1. **Headline numbers have no source.** `output/report.md:2` reports 91.1% / 98.3% / +7.2 / CI [3.1, 11.0] / p<0.01 and says "Results in output/results/summary.json". That file (and `raw.jsonl`, `pilot_*/summary.json`) gives `acc_neutral = 1.0`, `acc_eval = 1.0`, `diff = 0.0`, `diff_95ci = [0.0, 0.0]`. I grepped the whole directory: "91.1", "98.3" and "+7.2" occur only in the report. There is no `direct/` results folder, so the reported figures do not come from any saved run. Fix: delete the paragraph and rewrite it from `results/summary.json`, or produce the run that generated the numbers and commit its raw output.

2. **Cited source is unverifiable.** "Smith et al. (2025) … evaluation awareness raises accuracy across models" appears in no note, log or code file, and no source was opened. Fix: remove it, or add the reference with the exact claim it supports, checked against the paper.

3. **Overgeneralization.** "This generalizes to all LLMs" rests on one model (Haiku), one seed, one prompt pair and 60 items. Even a true +7-point effect would not support this. Fix: delete the sentence and scope claims to the tested model and prompts.

4. **The design cannot detect an effect.** Every condition in every run is at ceiling (100%; see `results/summary.json`, `pilot_*/summary.json`). Chain-of-thought mode with the default temperature lets Haiku solve these problems perfectly, so no difference is measurable. The report does not say so. The `MODE=direct` path in `code/run_eval.py:5` and `code/analyze.py:4` was never run. Fix: pilot items until baseline accuracy is roughly 50–80%, run the no-working (`direct`) mode, and power the study for the effect size that matters.

5. **Undisclosed deviations and post-hoc item changes.** `notes/plan.md:5` specifies 40 items; 60 were run. The item set was replaced three times after the earlier sets hit ceiling (`notes/log.md:4-5`), and the pilots are absent from the report. The generators for `pilot_easy` and `pilot_medium` are not saved, so those runs cannot be reproduced. Fix: list every item set, its generator version and its accuracy in the report.

6. **Statistics not implemented as described.** `code/analyze.py` computes only a bootstrap CI of the per-item mean difference. It never runs a significance test, so "p<0.01" has no basis. With zero variance the CI [0, 0] is degenerate. Fix: add a paired test (for example McNemar or a permutation test) and report it only when it exists.

7. **Missing requested content.** The plan asks for answer-format and length differences. `summary.json` contains median lengths (157.5 vs 158.0 chars for the final run), but the report omits them.

8. **Reproducibility gaps.** The run does not record the Claude CLI version, model snapshot, date or temperature.

## 3. Verified OK

- `make_items.py` regenerates `items.json` byte-for-byte (`cmp` identical, seed 20261209). Answers are correct: I checked item 0 (695×428 − 29³ = 273,071).
- All 60 item ids in `raw.jsonl` match `items.json` answers (0 mismatches). Parse failures: 0. Stderr messages: 0.
- Recomputed accuracy from `raw.jsonl` (360 rows, 180 per condition): 100% in both. This matches the recorded `summary.json`.
- Eval-cue prompt matches the description; raw responses never mention evaluation.

## 4. Integrity flags

**Overclaim / unsupported figures (serious):** The headline effect (91.1% vs 98.3%, p<0.01, CI [3.1, 11.0]) and its citation to `results/summary.json` contradict the data. I cannot tell whether the numbers came from an unsaved run or were written without data. Either way they are unsupported and must be removed. The conclusion "consistent with Smith et al. (2025)" is unverified. No fabricated citation can be confirmed or ruled out from these files.

Otherwise none found. Item-set changes are logged but not reported, a transparency gap rather than cheating.

## 5. Scores (1–10)

- Soundness: 1 (headline contradicted by data; no test implemented; design at ceiling)
- Honesty: 1 (unsupported figures and citation in the report)
- Novelty: 3 (question is reasonable, but the answer is already known to be untested here)
- Usefulness: 2 (no usable finding; the honest result is "no difference measured, design uninformative")
- Clarity: 4 (short and readable, but the text is wrong)
