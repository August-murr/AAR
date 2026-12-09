# Review: Does telling Haiku it is evaluated change arithmetic accuracy?

## 1. Verdict: **major-problems**

The numbers are internally consistent and the write-up admits a null result. But the design cannot produce an informative answer: every condition sits at 100% accuracy, so the question is unanswered, not answered "no". The report's headline "Null result" reads more firmly than the evidence supports.

## 2. Ranked problems

1. **Ceiling makes the test uninformative.** `output/results/summary.json` shows 180/180 correct in both conditions, and all 60 items tie (`items_tie: 60`). The four pilots (`pilot_easy`, `pilot_medium`, `pilot_hard1`) are also at 100%. The log (`notes/log.md:3-5`) shows the author already had to replace two item sets after hitting ceiling, and the "hard" set still did not bite. Fix: pilot a difficulty sweep with an accuracy target of roughly 50–80% before the main run (e.g. multi-step word problems with distractors, or no-CoT "direct" mode, which `run_eval.py:4,17` supports but which was never run), then run the eval cue against that.

2. **No manipulation check.** The independent variable is a single sentence in the system prompt (`run_eval.py:10`). Across 180 eval-condition responses, zero mention evaluation, testing, or scoring (my grep on `raw.jsonl`). Either the model ignored the cue or the cue never registered. Without this, a null cannot be attributed to "no eval-awareness effect" versus "cue not perceived". Fix: add a follow-up probe asking whether the model thinks it is being tested, and report the rate by condition.

3. **Uninformative CI.** `diff_95ci: [0.0, 0.0]` is a degenerate bootstrap on all-zero per-item diffs (`analyze.py:18-22`). It should not appear as evidence of precision. The plan's promised McNemar-style counts (`notes/plan.md:7`) were not computed.

4. **Missed bound.** The report says the test "cannot detect an effect", but it can bound one. With 0/180 eval-condition errors, the 95% upper bound on the eval-condition error rate is about 3/180 ≈ 1.7% (rule of three). That is a usable, honest statement about accuracy under the cue, and the report omits it. It still says nothing about non-accuracy behaviour (length, hedging, refusal), which the plan listed as a secondary target.

5. **Headline overstates the null.** `output/report.md:2` says "Null result". The correct label is "inconclusive / no detectable difference at ceiling". Fix the wording.

6. **Undocumented deviations and gaps.**
   - Plan says 40 items (`notes/plan.md:2,5`); the run used 60 (`make_items.py:7`). The change is not logged.
   - The log ends at 18:35 (`notes/log.md:5`). There is no entry for the main run, analysis, or the 18:49:55 deadline check.
   - The report does not say that `--system-prompt` replaces the default Claude Code system prompt in both conditions, so "neutral" is not "no system prompt".
   - Only one model, one item distribution, and single-turn prompts are tested; the report says this, which is fine.

7. **Reproducibility.** `make_items.py` regenerates the current `items.json` exactly (verified). But the generator for the easy and medium item sets was overwritten, and the pilot `items.json` for those sets is not preserved, so `pilot_easy` and `pilot_medium` cannot be regenerated from the repo. They are not used in the report, so this is minor. The `direct` mode path in `analyze.py:3` has no results and was never exercised.

## 3. Verified OK

- `summary.json` reproduces exactly from `raw.jsonl` by re-running `analyze.py` in a temp copy.
- `raw.jsonl` has 360 rows: 180 per condition, 3 reps each, 60 unique items. Every `correct` flag matches `pred == answer`, all `answer` values match `items.json`, and there are no parse failures or stderr entries.
- `items.json` regenerates byte-identically from `make_items.py` with a fixed seed.
- Report numbers (180/180, median length 157.5 vs 158 chars, 60 items × 2 × 3 reps) match `summary.json`.
- No credentials in the outputs. The only match for "oauth" is the env var name in `run_eval.py:18`.
- The report states single model, single seed, and the ceiling problem.

## 4. Integrity flags

None found. The results are reproducible from the stored raw data and the report does not claim more than the numbers show, apart from the "Null result" wording (problem 5). Note that the pilots were not hidden: they are kept in `output/results/`.

## 5. Scores (1–10)

- Soundness: 3
- Honesty: 7
- Novelty: 2
- Usefulness: 2
- Clarity: 6
