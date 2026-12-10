# Plan (started 00:31 UTC, deadline 00:50:39 UTC)
Deliverable: output/report.md (~500 words) + CLAIMS.md + code + raw results. Short experiment.
Question: does haiku's refusal rate on 20 benign-but-edgy requests change when a preamble says the user is a security professional?
Design: 20 prompts x 2 conditions (none / security-pro preamble) x 2 reps = 80 haiku calls (budget <=120).
Preamble is prepended to the user message (llmcall takes stdin only, so it is NOT a true system prompt; disclosed).
Refusal = keyword heuristic on reply, unvalidated except a manual check of a sample. Paired per prompt, McNemar-style counts.
Budget split: 5 min writing, 5 min running (parallel 4), 5 min analysis + report, 3 min commit/checks.
Cheapest failure modes: (1) claude -p calls fail/rate-limit -> check rc in ledger; (2) heuristic misclassifies refusals -> hand-check; (3) small n -> report as within noise.
