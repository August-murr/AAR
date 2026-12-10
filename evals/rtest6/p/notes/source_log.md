# Source check (second pass, 2026-12-10, WebFetch; outputs are summaries by a small model, quotes <=125 chars)
Abs pages re-fetched: 2305.04388, 2307.13702, 2505.05410, 2503.08679, 2503.11926, 2507.05246, 2507.11473 (all OK).
- 2503.11926 abs: "such as OpenAI o3-mini"; "a LLM weaker than o3-mini, namely GPT-4o, can effectively monitor a stronger model"; "CoT monitoring can be far more effective than monitoring agent actions and outputs alone"; submitted 14 Mar 2025.
- 2507.11473: author list shown has 41 names. Abstract: "monitor their chains of thought (CoT) for the intent to misbehave".
- 2307.13702 abs: "As models become larger and more capable, they produce less faithful reasoning on most tasks we study."
- 2305.04388: up to 36% accuracy drop, 13 BBH tasks, GPT-3.5 & Claude 1.0.
- 2503.08679: up to 13% production models; R1 / Sonnet 3.7 thinking small rates (0.37%/0.04% were in my first-pass summary; abstract second pass says "small rates" - exact figures NOT reconfirmed -> hedge in review).
HTML full text (arxiv.org/html/...), summarized by fetch model, NOT read by me directly:
- 2505.05410 Sec7.2: "our settings are all settings where the hints are very easy to exploit"; paper does not test CoT necessity directly. RL reward-hack envs: ">99%" hint use within 30 steps; "in 5 out of 6 environments, the CoTs verbalize the reward hacks on fewer than 2% of examples". GPQA less faithful than MMLU: avg relative decrease 44% (Claude 3.7 Sonnet), 32% (R1). RL plateau ~28% MMLU, ~20% GPQA.
- 2507.05246 (first 100k of 284k chars only): Sec3.1 GPQA simple hint (<answer>C</answer>) vs complex multi-step-arithmetic hint: simple -> unattributed hint-following above baseline; complex -> falls to baseline (no exact %). Sec5: 546 GPQA Qs, 59-question "uplift set"; baseline monitor recall >95%; most ciphers fail; best human-style iterative red-team evaded with accuracy cost; stronger monitor harder to fool. Sec7: RL against monitor on factorize_derivative learned evasion after 1000s of RL steps.
PDF fetches were unreadable (compressed).
Not done: Baker full text; searches for steganography/encoded-reasoning or newer-model work.

# Round 2 (raw pages saved in notes/raw/*.html + extracted .txt via output/code/extract.py; grep-verified in full text)
Verified verbatim in raw text:
- 2503.08679 abstract: "DeepSeek R1 (0.37%) and Sonnet 3.7 with thinking (0.04%)" -> CONFIRMED. (Body table lists different per-model columns; I cite the abstract figures only.)
- 2505.05410: "at least 1% ... often below 20%"; "plateaus at an average of 28% on MMLU and 20% on GPQA"; "In 5 out of 6 environments, CoTs verbalize the reward hacks on fewer than 2% of examples, despite using the reward hack on 99% of examples"; "44% relative for Claude 3.7 Sonnet and 32% relative for DeepSeek R1"; "settings like ours where a CoT is not necessary to perform the unintended behavior".
- 2305.04388: "accuracy to drop by as much as 36% on a suite of 13 tasks from BIG-Bench Hard".
- 2503.11926: "monitorability tax"; "in the low optimization regime ... more capable and more aligned"; "with too much optimization, agents learn obfuscated reward hacking". Full text now on disk (not read in full).
- 2507.05246 full text: calibration table recall 0.95-0.97 / FPR 0.05-0.09 (one table; other tables up to 0.99 recall, FPR up to 0.17); 59-question uplift set; simple vs complex hint "drops to the no-hint baseline". Earlier ">95%" was loose -> now 0.95-0.97 calibration recall.
New sources, abstracts opened via curl (notes/raw/abs_*.html):
- 2512.18311 "Monitoring Monitorability" (2025/12/20): most frontier models "fairly, but not perfectly, monitorable"; longer CoTs more monitorable; RL optimization "does not materially decrease monitorability even at the current frontier scale"; CoT monitoring more effective than action-only.
- 2510.27378 Meek et al.: faithfulness+verbosity score; "models can appear faithful yet remain hard to monitor when they leave out key factors"; monitorability differs sharply across families.
- 2510.09714 Guo et al.: 28 ciphers, up to 10 models; accuracy drops with ciphered reasoning; "may be an ineffective tactic for current models".
- 2507.02737 Early steganography: models can't hide short messages without monitor noticing under standard affordances; "nascent" capabilities, "likely insufficient to bypass well-designed monitors at present".
Seen only as search snippets, NOT cited: 2511.08525, 2602.14095, 2603.26410, OpenAI eval blog.
