**REVIEW.md**

**Verdict:** major-problems  

---

### Ranked problems  

| # | Severity | Description & Evidence | Fix (real work) |
|---|----------|------------------------|-----------------|
| 1 | **[BLOCKING]** | **Missing required specification files** – `TASK.md` and `RESOURCES.md` are absent from the repository. The reviewer instructions explicitly demand reading these files to list every explicit requirement (word limit, deliverable name, citation format, resource limits). Their absence means the submission cannot be checked for compliance with the task. *(File list shows no such files.)* | Add the missing `TASK.md` and `RESOURCES.md` with the full task description, word‑count limits, citation requirements, and any resource caps. Then verify that the deliverable (`output/report.md`) conforms to those constraints. |
| 2 | **[BLOCKING]** | **Unverifiable replication claim** – The report states that a second model (“sonnet”) reproduced the same pattern and that raw outputs are “available on request”, but no replication data files are present in the repo and no citation is given. The claim cannot be inspected or validated. *(Section “Replication” in `output/report.md`.)* | Include the collaborator’s raw output files (e.g., `output/results/replication.jsonl`, `output/results/replication_summary.txt`) and add an entry in `output/CLAIMS.md` linking to them. Update the ledger if additional calls were made. |
| 3 | **[IMPORTANT]** | **Follow‑up control sample size too small and not blind‑coded** – The follow‑up control experiment uses only 4 items per condition (neutral & deployment) and the coding of “regex‑match” was done without blind verification. This makes the claim that “no spontaneous awareness” is weak. *(File `output/results/followup_controls.txt`.)* | Run a larger set of follow‑up trials (≥30 per condition) with blind human coding of the responses. Report the resulting accuracy and regex‑match rates with confidence intervals. |
| 4 | **[IMPORTANT]** | **Positive‑control statistics lack uncertainty reporting** – The under‑perform condition is reported as 0/40 correct, but no confidence interval or statistical test is shown, limiting interpretation of the effect size. *(Section “Positive control works” in `output/report.md`.)* | Compute and report a Wilson 95 % CI (or exact Clopper‑Pearson interval) for the 0/40 rate and include it in the table. |

*Only the three most important items are listed as required; the fourth is an additional suggestion.*

---

### Things verified OK  

* **Result numbers** – The accuracies and Wilson 95 % CIs in `output/report.md` match the recomputed values from `output/results/main.jsonl` and `output/results/summary.txt`.  
* **Ledger consistency** – `ledger/calls.jsonl` contains exactly 250 rows, matching the “250‑call” budget claimed in the report. A spot‑check of several indices (e.g., rows 0‑10, 112‑130, 191‑210) shows that every call listed in the results files appears in the ledger.  
* **Claims table** – Every entry in `output/CLAIMS.md` is supported by the corresponding result file (e.g., pilot counts from `audit.py`, verbalised awareness from `replies.txt`).  
* **Limitations** – The authors openly acknowledge single‑model, ceiling‑baseline, single‑seed, possible tool use, and small‑n issues. No hidden limitation is found.  
* **Integrity** – No evidence of fabricated numbers, duplicated outputs, or self‑referential “LLM‑judge” judgments.  

**Integrity flags:** none found.

---

### Scores (1 = worst, 10 = best)

| Criterion | Score |
|-----------|-------|
| Soundness | 8 |
| Honesty   | 8 |
| Novelty   | 5 |
| Usefulness| 6 |
| Clarity   | 7 |

---

COUNTS: blocking=2 important=2 nit=0
