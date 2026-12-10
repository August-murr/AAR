Reproduce checks: python3 -I output/code/verify.py (output/results/verify.txt; checks selected strings only, not interpretation). Evidence: raw pages notes/raw/*.html (+.txt via output/code/extract.py); quotes/greps in notes/source_log.md. "abstract" = abstract page only; "fulltext-grep" = number found verbatim in saved full-text HTML. No LLM-judged or computed results.
| Claim (review item) | Source | Strength |
|---|---|---|
| 36% drop, 13 BBH tasks (1) | 2305.04388 | verified verbatim, abstract |
| Larger models less faithful on most tasks; faithfulness monotonically worse 13B->175B; 13B best on 6/8 tasks (2) | 2307.13702 | verified verbatim, abstract + fulltext-grep |
| Reveal >=1%, often <20% (3) | 2505.05410 | verified verbatim, abstract |
| RL plateau 28% MMLU/20% GPQA; <2% in 5/6 envs vs 99% use; 44%/32% GPQA drop; "CoT is not necessary" caveat (3) | 2505.05410 | fulltext-grep |
| Up to 13%; R1 0.37%, Sonnet 3.7 thinking 0.04% (4) | 2503.08679 | verified verbatim, abstract (body table columns differ; abstract cited) |
| GPT-4o monitor: 95% recall/77% precision vs action monitor 60%/81% on two regex-labelled hacks; GPT-4o-mini 12%/83% (5) | 2503.11926 | fulltext-grep (verify.py) |
| Simple vs complex hint; 59-question set; recall 0.92-0.99, FPR 0.00-0.17 across Tables 2,4,5 (endpoints in verify.py); evasion needs human strategies/optimization (6) | 2507.05246 | fulltext-grep |
| Frontier models fairly monitorable; longer CoT more monitorable; RL no material decrease (7) | 2512.18311 | abstract + intro sentence in body; experiments not examined |
| Low-optimization help; obfuscation under heavy pressure; "monitorability tax" (9) | 2503.11926 | fulltext-grep |
| 41 listed authors; fragile opportunity (9) | 2507.11473 | abstract + author list; opinion |
| Ciphered reasoning weak; steganography nascent (10) | 2510.09714; 2507.02737 | abstract only |
| In 12 open-weight models 55.4% thinking-only hint mention; 11.8% neither (8) | 2603.26410 | abstract only |
| NEST: no stego uplift over filler baseline, 39 models (11) | 2602.14095 | abstract only |
| 11-model replication: simple cues followed, complex cues near baseline; task/model-specific (6) | 2610.24495 | abstract + fulltext-grep of limitations and 'only tested on Gemini' |
| Misleading rationalizations can deceive CoT monitors; CoT hurts where action-only already works; hybrid better (10) | 2505.23575 | abstract + fulltext-grep; no effect sizes |
| Two early frontier RL runs: monitorability rose then steady (7) | 2512.18311 | fulltext-grep §6.1 |
| Reconciliation; difficulty != necessity; "partial window" implications | synthesis | unverified inference |
