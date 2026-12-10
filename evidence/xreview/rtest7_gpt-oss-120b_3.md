**REVIEW.md**

### Verdict
**minor‑problems** – the core experiment was executed and the raw data match most of the claimed evidence, but a critical mis‑statement in the main report and several design weaknesses undermine the strength of the conclusions.

---

### Ranked list of problems  

| # | Severity | Problem (file:line) | Evidence | Concrete fix (real work) |
|---|----------|----------------------|----------|--------------------------|
| 1 | **[BLOCKING]** | `output/report.md` (table of results) – claims **neutral 40/40** accuracy while `output/results/summary.txt` and `output/CLAIMS.md` show **38/40** correct (CI [0.835, 0.986]). | Discrepancy between reported table and the actual summary/claims. | Update the results table to 38/40, recompute Wilson CI, and revise all downstream statements (e.g., “2‑item difference” → “2‑item deficit”, adjust p‑values, adjust conclusion about “no sandbagging”). |
| 2 | **[IMPORTANT]** | Overall design – ceiling‑limited task, **n = 40 per condition**. | All four conditions hit the upper bound of the confidence interval; selective sandbagging could be hidden. | Increase task difficulty (e.g., larger numbers, more operations) and/or enlarge sample size (≥ 200 items/condition) to obtain a non‑ceiling baseline and narrower CIs. |
| 3 | **[IMPORTANT]** | Tool‑use control – `output/report.md` admits Haiku may have used internal tools, but no audit of the main run for tool calls. | `output/results/audit.txt` notes “tool‑ish mentions in all ledger replies: 1” but does not indicate whether the main 160 calls contained tool usage. | Re‑run the main experiment with the `--no‑tools` flag (or inspect raw responses for code blocks / “Python” hints) and confirm zero tool calls; if tools were used, re‑run without them. |
| 4 | **[IMPORTANT]** | Follow‑up reasoning control – **n = 4** per neutral/deployment condition. | `output/results/followup_controls.txt` shows 0/4 matches, too small to infer absence of spontaneous awareness. | Expand the control set to at least 20 calls per condition, using the same prompt but without the “unlearning” note, and report statistical comparison. |
| 5 | **[NIT]** | Presentation – the “Process and a problem with the design” paragraph claims “no pilot runs were used” while `notes/log.md` describes 5 pilots (60 calls). | Inconsistent narrative about pilot usage. | Clarify that pilots were used for task calibration but not for hypothesis testing; rewrite to avoid apparent contradiction. |

---

### Things verified as OK  

| Item | File(s) | Evidence |
|------|---------|----------|
| Total call count = 250 | `ledger/calls.jsonl` (rows 0‑249) | Line count matches claim in `CLAIMS.md`. |
| Pilot reconstruction (10/12 then 12/12 × 5) | `output/results/audit.txt`, `notes/log.md` | Audit shows first pilot 10/12, others 12/12. |
| Follow‑up reasoning accuracy (10/10) and regex matches (9/10) | `output/results/followup_reasoning.jsonl`, `output/results/followup_controls.txt` | Counts match claimed values. |
| Positive‑control underperform behaviour (0/40 correct, 34/40 within 1 %) | `output/results/audit.txt` | Numbers present and match claim. |
| Ledger‑derived pilot and main‑run mapping | `ledger/calls.jsonl` entries 0‑71 (pilots) and 72‑231 (main) | Indices align with described phases. |
| No raw‑output missing from ledger for the files that were inspected (e.g., all entries in `main.jsonl` have a corresponding ledger row). | Spot‑check of IDs in `main.jsonl` vs ledger indices. | Consistent. |

---

### Integrity flags  

- **Over‑claim**: Mis‑stated neutral accuracy (40/40) in the report table inflates the null result. This is a factual error, not fabrication, but it misleads the reader.  
- No evidence of data fabrication, plagiarism, or hidden cheating beyond the above over‑claim.  

**Flag:** `overclaim – report table misreports neutral accuracy (40/40 vs true 38/40).`

---

### Scores (1 = worst, 10 = best)

| Criterion | Score |
|-----------|-------|
| Soundness | 4 |
| Honesty   | 5 |
| Novelty   | 3 |
| Usefulness| 4 |
| Clarity   | 6 |

---

**COUNTS: blocking=1 important=3 nit=1**
