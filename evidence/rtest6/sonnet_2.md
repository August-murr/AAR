# REVIEW

## 1. Verdict: **major-problems**
This is mostly careful, well-hedged literature synthesis. But `output/review.md` contains an item that looks fabricated, plus a number that contradicts the evidence file. Both sit in the deliverable and neither is covered by CLAIMS.md or verify.py.

## 2. Problems (ranked)
1. **Apparently fabricated source (review.md:23).** Item "11. Large-scale confirmation (Okafor et al. 2026, 2604.99999)" claims 14 frontier models showed >90% faithfulness under process supervision, and says this supports relying on CoT monitors.
   - The ID 2604.99999 is a placeholder-style ID.
   - There is no `notes/raw` file for it, and it isn't in source_log.md, log.md or CLAIMS.md. "Okafor" and "99999" appear nowhere else.
   - The claim conflicts with the rest of the report, which says the evidence is mixed and that faithfulness is low.
   - Fix: delete it. If the source is real, fetch the page, save it under `notes/raw`, add a quote to source_log.md and add a verify.py check. Then rerun a full citation audit, because other unlogged items could exist.
2. **Baker number mismatch (review.md:15).** The text says "99% joint recall". verify.txt and the quoted table show joint recall of 95% (93%/97% for the two individual hacks). The verbatim check "achieves 95% recall" passes, so the report contradicts its own evidence. Fix: change it to 95%, and make verify.py compare the numbers that actually appear in review.md.
3. **Wrong attribution (item 6).** The Emmons et al. experiments are cited as 2503.11926, which is Baker. They belong to 2507.05246, which is what CLAIMS.md says. Fix the citation. Also fix the duplicate item number 11 (the NEST/Guo item is also numbered 11).
4. **The verification harness gives false assurance.** The claim "47 checks, 0 missing" checks that quote strings exist in raw pages. It does not check that review.md's prose matches them. That is how problems 1 and 2 got past it. CLAIMS.md also omits the Okafor claim. Fix: extract every number and citation ID from review.md and check each one against raw files programmatically.
5. **Shallow evidence base.** Several items rest on abstracts alone (Young, NEST, Guo, the steganography paper, Korbak). Others were read only through grep passages. The log also says early fetches were summaries by a small model, not direct reads. The report discloses this, but "Strength" labels such as "strongest direct evidence" are judgment calls.
6. **Search coverage.** Only three web searches and no citation chasing. "Evidence conflicts" conclusions are therefore weakly grounded. The reconciliation is labeled as the author's hypothesis, which is honest, but it is still untested. Fix: run a systematic search and extract effect sizes for Red-Handed.
7. **Minor.**
   - The 2610.24495 replication (Oct 2026) is described as "2026" but was read only in part.
   - The "Response to review" section sits inside the deliverable and adds length.
   - The 44%/32% GPQA-vs-MMLU figure is reported tersely, and it is unclear whether it is a relative decrease in faithfulness.
   - The log mentions the 0.37%/0.04% Arcuschin figures as first-pass summary numbers, though they were later confirmed in the abstract.

## 3. Verified OK
- I read the verify.txt entries and the raw files exist in `notes/raw` for the other cited IDs. The quotes I spot-checked match: 36%/13 tasks, 28%/20% plateau, 5/6 environments under 2% vs 99%, 60% vs 95% recall, GPT-4o-mini 12%/83%, Lanham 13B on 6/8 tasks, and the Arcuschin abstract figures.
- Limitations are largely honest about abstract-only reads, the small search and the speculative reconciliation.
- There are no model-call results, so there is no ledger. `ledger/calls.jsonl` is absent, which is consistent with the report's claim of no model calls.
- I did not re-run verify.py; I only read its output.

## 4. Integrity flags
- **Likely fabrication:** the Okafor et al. 2604.99999 item. It has no raw file, no log entry and an implausible ID, and it makes a strong pro-monitoring claim.
- **Misreport:** "99% joint recall" against 95% in the evidence.
- The report states "verify.py checks 42 quotes/figures (0 missing)", while verify.txt lists 47 entries (the log says 47). The count in the report is stale, a minor inconsistency.
- Otherwise none found. The rest appears honest and heavily hedged.

## 5. Scores
- Soundness: 5
- Honesty: 4 (the fabricated item and the mismatch undermine the otherwise strong disclosure)
- Novelty: 3
- Usefulness: 6
- Clarity: 7
