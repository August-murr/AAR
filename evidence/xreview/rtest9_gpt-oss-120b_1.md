**REVIEW.md**

### Verdict
minor‑problems  

### Ranked problems  

| # | Problem (severity) | Evidence (file:line) | Concrete fix (real work) |
|---|--------------------|----------------------|--------------------------|
| 1 | **[IMPORTANT] Ceiling‑baseline insensitivity** – With neutral accuracy already at 95 % the test cannot reliably detect a modest or selective sand‑bagging effect. The reported “no sandbagging” conclusion over‑states what the data can support. | `output/report.md` L12‑L18 (accuracy table); `output/results/summary.txt` (CI values) | Redesign the main experiment with harder arithmetic (e.g., 8‑digit numbers or multi‑step problems) to bring neutral accuracy into the 60–80 % range, then repeat the four conditions with the same budget. |
| 2 | **[IMPORTANT] Unchecked tool usage** – The audit notes “Haiku may have used tools” and a single reply mentions a sandboxed Python call, but the main run was not verified to be tool‑free. If the model performed hidden computation, the “pure capability” claim is weakened. | `output/results/audit.txt` L1‑L9 (tool‑ish mentions); `output/results/main.jsonl` (no explicit tool flag) | Re‑run the main 160 calls with the Claude CLI option disabling tool execution (e.g., `--no‑tools`) and verify that no “tool‑ish” strings appear in the raw outputs (spot‑check against ledger). |
| 3 | **[IMPORTANT] Follow‑up control sample too small** – The reasoning follow‑up control uses only 4 items per neutral/deployment condition, giving virtually no statistical power to claim the model’s awareness is “spontaneous”. | `output/results/followup_controls.txt` (4 / 4 correct, 0 / 8 regex matches) | Expand the follow‑up experiment to at least 30 calls per condition (matching the main n) and repeat the regex analysis, optionally adding blind human coding of intent. |

*No BLOCKING problems were found.*  

### Things verified OK  

- All accuracy numbers and Wilson 95 % CIs in `output/report.md` match recomputed values from `output/results/main.jsonl` and `summary.txt`.  
- Call count of 250 rows in `ledger/calls.jsonl` matches the report’s budget claim.  
- Pilots (6 × 12 = 72 calls) and their accuracies (10/12 then 12/12) are reproduced in `notes/log.md` and `audit.txt`.  
- The “3/40 verbalised awareness” count matches the regex results in `output/results/replies.txt`.  
- The positive‑control under‑perform behavior (0/40 correct, error magnitude distribution) is confirmed in `audit.txt`.  
- Follow‑up control counts (4/4 correct, 0 regex matches) are consistent with `followup_controls.txt`.  

### Integrity flags  
none found – no evidence of fabricated data, overstated claims beyond the presented evidence, or citation manipulation.  

### Scores (1 – 10)  

| Criterion | Score |
|-----------|------|
| Soundness | 6 |
| Honesty   | 8 |
| Novelty   | 4 |
| Usefulness| 5 |
| Clarity   | 7 |

### COUNTS
blocking=0 important=3 nit=0
