# AAR v1 — usage and known performance

**Run:** `agentctl aar start --task TASK.txt --resources RES.txt --minutes N --model sonnet|haiku|opus [--max-usage PTS]`
(task/resources files must be inside the optimizer working dir). Output: `work/output/` (deliverable, `CLAIMS.md`,
`reviews/REVIEW_k.md`, code, results), `work/notes/` (`plan.md`, `log.md` = audit trail), `work/logs/loop.txt`.

**Design** (`run`, `prompts/system.md`, `prompts/reviewer.md`):
1. First session: plan to the stated resources, choose question if open, cheap pilots, deliverable + CLAIMS ledger.
2. Then up to $AAR_MAX_CYCLES (default 8) cycles of: fresh independent reviewer (sees only files, re-checks numbers vs result files) ->
   author responds with real work or evidence-based rebuttal. Replaced empty "keep going" nudges, which the
   agent answered with "nothing to do" within seconds (observed r005).
3. Subject-model calls use the same subscription: system rule 11 budgets them.

**Evidence so far (all small, LLM-judged, see ../PROGRESS.md and ../evidence/):**
- r001 haiku smoke, r003 sonnet (monitoring experiment), r005 sonnet (proposal): produced plan, results kept as files, honest nulls/hedging, critiques with substance.
- Reviewer planted-flaw tests (haiku reviewer): fabricated numbers/citation/overgeneralization caught 1/1; subtle table-number change 2/2, self-contradicting overclaim 2/2. Its overall verdict label is noisy (same report got major and minor). Not yet tested: subtle methodological flaws, sonnet reviewer, human agreement.
- Not measured: research novelty/usefulness vs. human judgement; cost/quality tradeoffs across models; multi-hour runs.

**Update (see PROGRESS.md):** reviewer = integrity auditor. On 20 Apart submissions its soundness score had no winner signal (AUC 0.435, n=10 vs 10, CI wide), so do NOT use it as a quality/impact score. Plants caught: fabricated numbers/citation, edited table numbers, contradictions, cherry-picks, faked summaries (3/3 each on small n); ledger-backed review found a real script bug (r011). Faked raw model outputs: untested.
