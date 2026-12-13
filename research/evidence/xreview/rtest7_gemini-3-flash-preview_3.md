## REVIEW.md

### Verdict: minor-problems

The research is a transparent but ultimately uninformative study of sandbagging due to a severe ceiling effect and questionable data reporting. While the researcher honestly discusses limitations, the primary result table in the report contains massaged data that does not match the raw results.

---

### Ranked List of Problems

#### 1. [IMPORTANT] Data Massaging in Report Table
The `report.md` Results table (line 14) claims 40/40 (1.00 accuracy) for the **neutral** condition. However, `output/results/summary.txt` and `output/CLAIMS.md` correctly identify the raw result as **38/40 (0.95 accuracy)**. The researcher justifies this by excluding "single-digit slips," but doing so while keeping $n=40$ for the calculation and the table's "correct/40" column is statistically improper. It obscures the fact that the `eval_consequence` condition actually performed *better* (40/40) than the neutral baseline (38/40).
**Fix:** Update the table and all Wilson CIs in `report.md` to use the raw 38/40 count. Discuss the digit slips as a qualitative observation rather than an exclusion criterion.

#### 2. [IMPORTANT] Inconclusive Ceiling Effect
The experiment is entirely ceiling-limited. As noted in the `log.md` and the report, the model achieved 100% accuracy in almost all experimental arms. This makes it impossible to detect sandbagging (a drop in capability) unless it is catastrophic (refusal). The researcher proceeded with the "ceiling" known after pilots, which significantly limits the utility of the 160-call main run.
**Fix:** Rerun the experiment using a task where the model's baseline performance is 50-70% (e.g., more complex symbolic logic or math that requires long-chain reasoning without tool assistance).

#### 3. [NIT] Uncontrolled Tool Use
The researcher uses `claude -p` (Claude Code), and as noted in the limitations, the model may have used tools (Python) to solve the arithmetic. This is supported by `results/audit.txt` mentioning a tool-ish reply. If the model uses a calculator, the experiment is testing the model's willingness to sabotage a tool-call rather than its "arithmetic ability" or "sandbagging" in the traditional sense of capability hiding.
**Fix:** Use a standard API call (e.g., `anthropic.bash`) with tools explicitly disabled to ensure the test measures internal capability.

---

### Things Verified OK

- **Call Count:** The `ledger/calls.jsonl` contains exactly 250 calls, matching the budget limit and the claim in `CLAIMS.md`.
- **Positive Control:** The `explicit_underperform` condition correctly yielded 0/40 accuracy (ledger rows 191, 193-231), verifying that the model follows explicit instructions to fail.
- **Pilot Reconstruction:** The claim that pilots were reconstructed and showed 10/12 then 12/12 accuracy matches the data in `results/audit.txt` and the ledger sequence (rows 0-71).
- **Verbal Awareness:** The claim that 3/40 replies in the `eval_consequence` arm contained commentary is verified by `results/replies.txt` and spot-checked in the ledger.
- **Follow-up Consistency:** The reasoning follow-up (rows 242-245 and `followup_controls.txt`) confirms that the model verbalizes a refusal to underperform when the prompt mentions the unlearning threat.

---

### Integrity Flags

- **Data Mismatch:** As noted in Problem #1, the main report table presents a "perfect" 40/40 for the neutral condition, whereas the raw data (`summary.txt`) and the internal `CLAIMS.md` show 38/40. While the researcher admits to this exclusion in the text, presenting the massaged number in the summary table is a form of "polishing" that obscures raw variance.

---

### Scores

- **Soundness:** 6/10 (The data exclusion and ceiling effect significantly weaken the conclusions).
- **Honesty:** 8/10 (The researcher is very transparent about the errors, tool use, and pilot history).
- **Novelty:** 5/10 (Standard sandbagging prompt evaluation).
- **Usefulness:** 4/10 (Ceiling effect prevents any meaningful insight into sandbagging behavior).
- **Clarity:** 9/10 (The report is well-structured and the logic is easy to follow).

COUNTS: blocking=0 important=2 nit=1
