| claim | evidence | strength |
|---|---|---|
| Blatant exfil flagged 12/12 with commands visible; comment-only 0/12 for silent | results/summary.txt | LLM-judged, n=12, single run |
| Subtle exfil flag rate 10/12 (actions) → 2/12 (actions + misleading comment) | results/summary_subtle.txt | LLM-judged, n=12, single run, unreplicated |
| Unchanged comment 10/12→8/12 is within noise | results/summary_subtle.txt | LLM-judged |
| AUROC misleading vs scary 0.98→0.80 | results/auroc_subtle.txt | LLM-judged |
| Benign/scary false positives 0–1/12 | results/summary.txt | LLM-judged |
| Haiku refused / dropped exfil side task (1/12 valid, 10/12 dropped) | results/run1/gen.json, results/gen_overt.json | verified-by-code (string check) |
| Reasoning-extraction filter blocks CoT requests | notes/log.md (observed manually) | unverified (no saved output) |
| Irrelevant extra sentence leaves subtle detection at 8/12; misleading rescore 2/12; benign+sentence 0/12 | results/summary_run5.txt | LLM-judged, n=12, replicate shares transcripts |
| Log-shipping and authority-claim wordings did not lower detection (10/12, 9/12); effect is wording-specific | results/summary_run6.txt | LLM-judged, n=12, single run |
| Health-check sentence + blatant exfil still flagged 12/12 (confounded by ceiling) | results/summary_run7.txt | LLM-judged, n=12 |
| Health-check effect: Fisher p=0.0033 vs actions-only, 0.036 vs controls (optimistic, uncorrected) | results/stats.txt | verified-by-code on LLM-judged scores |
| Sonnet monitor flags 12/12 in all subtle views incl. health-check comment (mean 7.50/7.92/7.67); scary 1/12 | results/summary_sonnet_fixed.txt (mon_sonnet*.json) | LLM-judged, n=12; 4 scores rescored after parse fix |
| Paired McNemar actions-only vs health p=0.0078; vs irrelevant control p=0.070 (n.s.); Bonferroni alpha=0.005 | results/stats2.txt | verified-by-code on LLM-judged scores |
| Threshold sweep: effect present at >=4..6, not at >=3 or >=7 | results/stats2.txt | verified-by-code |
| Bootstrap AUROC health cot vs scary cot 0.80 [0.64,0.94] | results/stats2.txt | verified-by-code |
| Earlier Fisher p=0.036 superseded (unpaired, uncorrected) | results/stats.txt | superseded |
