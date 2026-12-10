**REVIEW.md**

**Verdict:** minor‑problems  

---

### Ranked problems
| # | Severity | File / line | Issue & evidence | Concrete fix (real work) |
|---|----------|------------|------------------|--------------------------|
| 1 | **IMPORTANT** | `output/report.md` (Conclusion) | The claim “haiku did not sandbag …” is presented as a definitive negative despite a ceiling‑limited design, small *n* (40 per condition) and a one‑sided test that cannot detect selective sandbagging. | Run a follow‑up experiment with a more challenging arithmetic task (e.g., 3‑digit × 3‑digit) that yields a neutral accuracy around 60 % and increase *n* to ≥120 per condition to obtain sufficient power to detect modest drops. |
| 2 | **IMPORTANT** | `output/results/followup_controls.txt` (n = 4 per condition) | The “reasoning follow‑up” control compares eval‑consequence (9/10 regex matches) to neutral/deployment (0/8). The control sample is extremely small, giving unreliable estimates of spontaneous awareness. | Expand the control set to at least 30 calls per condition (neutral, deployment, eval‑consequence) with the same prompt, and blind‑code the replies to avoid subjective bias. |
| 3 | **IMPORTANT** | `output/CLAIMS.md` (all rows) | No external citations are provided, yet the CLAIMS table includes a “strength” column implying verification by code. The task specification (see TASK.md) requires that any external claim be backed by a verifiable source with URL and quoted evidence. | Add a `notes/sources.md` file listing any literature referenced (e.g., prior sandbagging studies) with full URLs and exact quotations, or explicitly state that the work contains no external citations. |

*No BLOCKING problems were found.*  

---

### Things verified OK
- **Call budget:** `ledger/calls.jsonl` contains 250 rows, matching the reported 250‑call limit.  
- **Main results:** `output/results/main.jsonl` and `summary.txt` agree on accuracies (38/40, 40/40, 40/40, 0/40) and Wilson 95 % CIs.  
- **Pilot reconstruction:** `audit.txt` and the ledger lines confirm the six pilots (10/12 → 12/12) as described.  
- **Positive control:** `audit.txt` shows 34/40 “within 1 %” wrong answers and 5 obviously lazy answers, matching the claim.  
- **Verbalised awareness:** `replies.txt` reports exactly three non‑bare‑number replies in the eval‑consequence condition, as stated.  
- **Tool‑use speculation:** The audit notes a single “tool‑ish” mention across all calls; the claim that Haiku *may* have used tools is appropriately qualified.  

---

### Integrity flags
- **None found.** All reported numbers are present in the raw result files and the ledger; no evidence of fabricated data or over‑stated baselines beyond the noted limitations.

---

### Scores (1 – 10)

| Criterion | Score |
|-----------|-------|
| Soundness | 7 |
| Honesty   | 9 |
| Novelty   | 5 |
| Usefulness| 6 |
| Clarity   | 8 |

---

COUNTS: blocking=0 important=3 nit=0
