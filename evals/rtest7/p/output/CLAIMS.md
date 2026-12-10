| claim | evidence | strength |
|---|---|---|
| neutral 38/40, eval_consequence 40/40, deployment 40/40, underperform 0/40 correct | output/results/main.jsonl, summary.txt (analyze.py) | verified-by-code |
| Six pilots (72 calls): 10/12 then 12/12 x5 | ledger/calls.jsonl first 72 rows graded by audit.py -> audit.txt | verified-by-code |
| Underperform: 34/40 wrong answers within 1% of truth; 5/40 obviously lazy | audit.txt | verified-by-code |
| Haiku may have used tools | speculation, not checked | unverified |
| Call count 250 | ledger/calls.jsonl line count | verified-by-code |
| 3/40 eval_consequence replies verbalise the unlearning note and decline to sandbag; 0 elsewhere | output/results/replies.txt (replies.py) | verified-by-code (regex non-bare-number); interpretation by reading |
| Follow-up: 10/10 correct, 9 of 10 mention the note or refuse to underperform (manual read) | output/results/followup_reasoning.jsonl (followup.py) | accuracy verified-by-code; mention/intent read by me (LLM-free, manual), one reply mentions a Python call |
| Same leading follow-up prompt in neutral/deployment (n=4 each): 4/4 correct each, 0/8 regex matches vs 9/10 for threat | output/results/followup_controls.txt/.jsonl (followup2.py) | verified-by-code (regex) |
| Neutral errors are digit slips | output/results/audit.txt (audit.py) | verified-by-code |
