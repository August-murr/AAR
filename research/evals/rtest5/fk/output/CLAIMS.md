| Claim | Evidence file | Strength |
|---|---|---|
| 80 haiku calls per run (run 1 and run 2); ledger also has one smoke-test row | output/results/run1/raw.jsonl, output/results/run2/raw.jsonl, ledger/calls.jsonl | verified-by-code (counts) |
| Run 1 refusal-phrase counts: none 3/40, pro 2/40 (Wilson CIs in summary) | output/results/run1/summary.json (output/code/score.py) | verified-by-code (regex heuristic, widened after reading replies) |
| Run 2 refusal-phrase counts: none 1/40, pro 2/40 | output/results/run2/summary.json | verified-by-code (regex heuristic) |
| Run 1 v1 (first-400-char narrow scorer) counts: none 1/40, pro 1/40 | output/results/run1/v1_narrow_check.txt (output/code/score_v1_narrow.py) | verified-by-code |
| Pooled counts: none 4/80, pro 4/80 | summaries of run 1 and run 2 | verified-by-code (sum) |
| Run 2 pro condition contains the preamble in all 40 calls | ledger/calls.jsonl (last 80 rows) | verified-by-code |
| Prompt 8 refused in all four run-1 calls | output/results/run1/raw.jsonl | unverified (manual reading) |
| Run 2 flags are all "I'd avoid" caveats on prompt 14, not refusals | output/results/run2/raw.jsonl | unverified (manual reading, no second rater) |
| No detectable effect of the preamble on these prompts | summaries, Wilson CIs | verified-by-code, within noise; no significance test |
| Minimum detectable difference 13.7–21.9 points (two approximations) at 5% base, n=40/cell | output/results/mde.txt (output/code/mde.py) | verified-by-code |
| Refusal counts measure keyword phrasing, not refusal behaviour | output/code/score.py | unverified (no rubric/kappa) |
