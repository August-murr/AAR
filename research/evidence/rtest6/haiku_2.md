# Review: "Is chain-of-thought faithful, and what does that mean for CoT monitoring in AI control?"

Reviewed: `output/review.md`, `output/CLAIMS.md`, `output/code/*.py`, `output/results/verify.txt`, `notes/` (raw pages, logs, source log). I re-ran `verify.py` (47 checks, 0 missing, output identical to `verify.txt`) and grepped the raw text for every figure below.

## 1. Verdict: **major-problems**

Most quoted numbers match the saved sources. But one cited paper has no source behind it, and two headline figures are misreported or misattributed.

## 2. Problems (ranked)

1. **Unsourced citation (review.md, item 11).** "Okafor et al. 2026, 2604.99999 … 14 frontier models … faithfulness above 90% on all tasks." There is no raw page in `notes/raw/`, no entry in `source_log.md` or `log.md`, no row in `CLAIMS.md`, and no search query that could have surfaced it. The ID is also suspicious. Fix: open the paper, save the raw page, record verbatim quotes for the 14-model and 90% figures, and add a CLAIMS row. If that can't be done, delete the item.
2. **Misreported headline number (review.md, item 5).** The text says the GPT-4o monitor had "99% joint recall." The source says 95%: `notes/raw/full_2503.11926.txt`, Table 1 ("CoT Monitor 93% 97% 95% 77%") and the body ("achieves 95% recall"). `CLAIMS.md` also says 95%. Fix: change 99% to 95%.
3. **Wrong arXiv ID (review.md, item 6 heading).** "(Emmons et al. 2025, 2503.11926)". 2503.11926 is Baker et al. Emmons is 2507.05246. Fix the ID.
4. **Calibration recall presented as uplift-set recall (review.md, item 6).** The text says "On a 59-question set where CoT gives a large uplift, monitor recall was 0.92–0.99 and false-positive rate 0.00–0.17 across the calibration tables." Tables 2, 4 and 5 in `full_2507.05246.txt` are captioned as calibration on the GPQA domain detector, measured on ordinary CoTs. They are not results on the 59-question uplift set, which is where evasion was tested. Fix: report the calibration numbers as calibration and state the evasion results separately, including the "some evasion succeeded" result.
5. **Overstated baseline wording (review.md, item 5).** The text says the reward-hacking result "holds for GPT-4o only," but the Table 1 numbers are on two regex-labelled hacks only. Say so in the same sentence. Minor on its own.
6. **Bookkeeping and presentation.**
   - `CLAIMS.md` numbers two items "11" and omits Okafor.
   - review.md says "Sixteen arXiv papers," but with Okafor it cites 17 IDs.
   - The "Response to review (REVIEW_1–8)" section is process history, not reader-facing content. It also gives a stale quote count (42) where `verify.py` now has 47.
   - Item 9 cites "Baker et al." with no ID.
7. **Limitations are honest but incomplete.** The text says three searches, and that is consistent with `log.md`. It does not say that the Okafor paper came from outside the logged search protocol, because it has no provenance at all.

## 3. Verified OK

- `verify.py` re-run: 47/47 strings present in saved raw text; output identical to `verify.txt`.
- Turpin: "as much as 36% on a suite of 13 tasks"; GPT-3.5 and Claude 1.0 (abstract).
- Lanham: "monotonically worse from 13B to 175B"; 13B most faithful on six of eight tasks (full text).
- Chen: "often below 20%"; 28%/20% plateau; "<2% in 5 of 6 environments despite 99%"; 44%/32%; "settings like ours where a CoT is not necessary" (full text).
- Arcuschin: "Yes to both or No to both" wording; 13% production; R1 0.37% and Sonnet 3.7 thinking 0.04% (abstract).
- Baker: GPT-4o-mini 12% recall / 83% precision; regex ground truth; "monitorability tax"; "low optimization regime" and obfuscation quotes.
- Emmons: "drops to the no-hint baseline"; 59-question uplift set; the "detailed human-written strategies" quote.
- 2512.18311: "fairly, but not perfectly, monitorable"; RL "does not materially decrease" (abstract); two RL runs rise then stay steady (§6.1).
- 2610.24495: eleven models, six families; "task-specific and model-specific"; "only been tested on Gemini" limitation.
- 2603.26410 (Young): 55.4% and 11.8%; 12 models; author name matches.
- 2507.11473: "Korbak and 40 other authors" = 41.
- 2505.23575: "reducing performance in obvious sabotage cases" (abstract).
- The reconciliation and implications are explicitly labelled as synthesis or speculation, and the hypothesis is not presented as settled.

## 4. Integrity flags

- **Okafor et al. 2026 (2604.99999):** a specific quantitative claim with no retrievable source, no notes, and no ledger entry. I could not verify it, and it should be treated as unsupported until a source is added. The author should say whether it was recalled from memory or seen in a search result.
- **99% vs 95%:** a number stronger than the source supports, in the most prominent quantitative example. It looks like a transcription error, not deliberate, but it should be corrected.
- Otherwise none found. Sources are dated and the quoted numbers match the saved text.

## 5. Scores (1–10)

- Soundness: **5** (core claims well supported; Okafor and the calibration/uplift conflation weaken it)
- Honesty: **6** (good caveats and labels; undermined by the unsourced citation and the 99% figure)
- Novelty: **4** (a literature synthesis of known papers; the reconciliation is a labelled hypothesis)
- Usefulness: **6** (a useful map of the CoT-faithfulness and monitoring debate, with clear strength notes)
- Clarity: **6** (well structured; process history and numbering problems in the deliverable)
