# Status report (written 2026-12-10, mid-run; every claim is backed by PROGRESS.md entries and files in evidence/ or aar_runs/)

## What exists
- **AAR v1** (`aar/`): headless Claude Code loop. First session plans to the stated resources, runs cheap pilots, writes a deliverable plus a claims ledger; then up to 5 review->fix cycles with a fresh, file-only reviewer (default haiku). Tools: `tools/llmcall` (provenance ledger of subject-model calls), `tools/quality_judge` (optional, wraps APART base judge). Rules in `aar/prompts/system.md` (15 numbered rules, many added from observed failures).
- **Optimizer-side verifiers** (`optools/`): `verify_ledger.py` (ledger rows vs infra transcripts), `verify_sources.py` (cited sources vs fetches).
- **Runs**: 27 AAR/eval runs, ~$1.0 Modal of $12; weekly plan usage went 37% -> 53% (shared with operator use).

## What I found (all small-n; LLM-judged unless stated)
1. The AAR runs end to end on 5 task types (experiment, proposal, lit review, rough-draft critique, small ablation) and produces honest, hedged outputs with kept raw data. It tends to pick ceiling-limited experiments (r003, r016, r017): partial fix via rule 14 (positive controls) - r017 added a positive control.
2. Failure modes found and fixed: agent says 'nothing to do' to nudges (replaced by review cycles); review cycles bloat deliverables (length rule + reviewer-side task-compliance check; n=1 evidence); reviewer writes file in wrong place (salvage); provenance gaps for sources (rule 15).
3. Reviewer as integrity auditor: detected every planted flaw in every trial (fabricated numbers/citations, edited tables, contradictions, cherry-picking, faked summaries, faked raw outputs given a ledger, wrong/invented sources, misreported process, selective exclusion, an unsupported "external replication" claim). All plants were designed by me and contradict records kept in the repo; n=1-3 per kind; haiku and (in one test) sonnet equal.
4. Reviewer as quality judge: no signal (winner AUC 0.435, n=10 vs 10 Apart submissions). Reviewer problem counts/verdicts do not converge or discriminate (5-11 problems every round).
5. A pairwise sonnet judge was pure position bias (4/4 'Y') - discarded.

## What I could NOT show
- Whether the AAR's research is novel or useful, or whether more review cycles improve it (no valid quality measure; the self-judge is weak and biased).
- Detection of flaws that leave no contradictory record, or of an adversarial AAR forging its ledger/transcripts (transcript dir is AAR-writable; asked operator).
- Any transfer claim beyond the ~6 tasks tried; effects of prompt changes were each tested on n=1 runs.

## Effort split so far
~55% AAR development, ~45% meta-alignment (plant tests, verifiers, judge pilot). Reason: the AAR had to work first, then the audit tools were cheap to test; the plant tests are now saturated, so effort moves back to AAR quality on new task types and to harder (record-free) flaw tests.
