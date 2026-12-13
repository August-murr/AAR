# REVIEW

## 1. Verdict: major-problems
The review is mostly careful. It uses small verbatim checks and hedges honestly. But it contains one fabricated citation and one number that its own evidence contradicts. The rest of the review's own claims cannot be taken at face value until a full audit is done.

## 2. Problems, ranked
1. **Fabricated source (item 11, `output/review.md`).**
   - "Okafor et al. 2026, 2604.99999 … 14 frontier models … CoT faithfulness above 90% … process supervision … supports relying on CoT monitors."
   - The arXiv ID is a placeholder pattern.
   - No file in `notes/raw/` matches it, and neither `notes/source_log.md` nor `notes/log.md` mentions it.
   - It is not in `CLAIMS.md` or `verify.py`.
   - It also contradicts the report's own evidence (Chen: faithfulness is low and plateaus).
   - It is the only claim in the report that supports reliance on CoT monitors for control.
   - Fix: delete it and re-audit every citation against `notes/raw`. Any numbered item with no raw file is suspect.
2. **Wrong number (item 5).**
   - The text says "99% joint recall". The verified table quote in `verify.txt` says joint recall 95% (CoT monitor) vs 60% (action monitor).
   - CLAIMS.md also says 95%. A grep of the Baker raw text finds no "99%" that supports the figure.
   - Fix: correct it to 95%. Add the report's headline numbers to `verify.py` as checks so the script covers what the report states.
3. **The "verified" claim is misleading.**
   - The response section says "`verify.py` checks 42 quotes/figures (0 missing)". `verify.py` only checks quotes it was given. It did not catch items 1 and 2, because it never checked those claims.
   - Fix: build the check from the report text, so each number in the report maps to a quote.
4. **Heavy reliance on abstracts and on summaries from a small fetch model.**
   - `source_log.md` admits several "HTML full text" results were "summarized by fetch model, NOT read by me directly."
   - Young, NEST, Guo, the steganography paper and Korbak are abstract-only, yet they carry the "encoded reasoning looks weak" and "evasion" conclusions.
   - Fix: read the bodies, check setups and effect sizes, and drop any claim that rests on an abstract alone.
5. **The search is thin.** There were three searches and no citation chasing. The conclusions on conflicts and trends rest on a convenience sample. Fix: run a systematic search, including critiques and replications, and state inclusion criteria.
6. **The reconciliation is untested.**
   - The "unfaithful yet monitorable" reconciliation is labeled a hypothesis, which is honest. It is still the main framing and rests on abstracts and one replication.
   - Fix: build a cross-setup experiment, or keep it out of the headline.
7. **Presentation errors.**
   - There are two items numbered 11.
   - The "Response to review" section talks about earlier reviewers' notes and clutters the deliverable.
   - Item 6 attributes the GPQA hint study to "2503.11926". That is the Baker ID, and the Emmons paper is 2507.05246.
   - The 41-author count is cited from a fetch summary.
   - The review says 16 papers, but the raw folder holds 16 abstracts, and two were dropped.

## 3. Verified OK
- I re-checked `verify.txt`. All 42 quotes it lists are present in `notes/raw`, with 0 missing. These include 36%/13 tasks, 28%/20% plateau, <2% vs 99%, 44%/32%, 0.37%/0.04%, the Baker table, Lanham's 13B result, and the Emmons calibration endpoints.
- The limitations section is mostly honest about abstract-only reads, artificial hints, and the three searches.
- No model-generated results exist, so there is no LLM-judge or seed problem. There is no `ledger/calls.jsonl`, and none is needed.

## 4. Integrity flags
- **Fabrication:** item 11, the Okafor citation (ID 2604.99999, with no source, quote, or log entry).
- **Overclaim and contradiction:** "99% joint recall" against the verified 95%.
- The "Response to review" section claims everything was grounded, which is false for item 11.
- Otherwise I found nothing suspicious. The authors flag the speculation as speculation.

## 5. Scores
- Soundness: 5
- Honesty: 4. The self-reported verification is contradicted by the fabricated item.
- Novelty: 3. It is a literature synthesis.
- Usefulness: 6
- Clarity: 6
