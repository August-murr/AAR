# Review: "Is chain-of-thought faithful, and what does that mean for CoT monitoring in AI control?"

## 1. Verdict: **major-problems**

Most cited numbers trace to saved pages, but the write-up contains one unsourced study with a specific claim, a wrong headline figure, and a wrong arXiv ID.

## 2. Problems (ranked)

1. **Unsourced citation with a specific claim (integrity).** `output/review.md:23`, item 11, "Okafor et al. 2026, 2604.99999": "14 frontier models… CoT faithfulness above 90% on all tasks." Nothing in the directory supports it. `grep -ri okafor .` hits only this line. The ID is absent from `notes/raw/`, `notes/source_log.md`, `notes/log.md` (which lists every fetch and all three searches), and `output/CLAIMS.md`. Fix: delete it, or fetch the page, save it to `notes/raw/`, add verbatim quotes to `source_log.md`, add a row to `CLAIMS.md`, and add a `verify.py` check.

2. **Wrong headline figure for Baker et al.** `output/review.md:15`, item 5: "99% joint recall (77% precision)." The saved page says 95%: the abstract reads "achieves 95% recall", and Table 1 reads `CoT Monitor 93% 97% 95% 77%` (`notes/raw/full_2503.11926.txt`). `output/CLAIMS.md` gets this right, so the report contradicts its own ledger. Fix: change to 95% and add the Table 1 row to the check list. This is the main "monitoring works" datapoint, so the error matters.

3. **Wrong arXiv ID for Emmons et al.** `output/review.md:16`, item 6 header: "Emmons et al. 2025, 2503.11926". That ID is Baker et al.; Emmons is 2507.05246 (`notes/raw/abs_2507.05246.txt`, authors line). The body text draws on 2507.05246, so readers following the link land on the wrong paper. Fix: change to 2507.05246.

4. **Overstated provenance in the scope note.** `review.md:3` says Chen, Emmons, Arcuschin and Baker were "checked against saved full text." `verify.py` checks Arcuschin only against its abstract (`abs_2503.08679`), and `CLAIMS.md` says the same. Also "Sixteen arXiv papers" does not match the body: 14 papers are cited, plus the unsourced Okafor entry, and 2511.08525 is fetched but unused. Fix: correct the scope sentence and count.

5. **Interpretive synthesis reads as more supported than it is.** `review.md:28–30` says Emmons' hint experiment and its replication "support a reconciliation." Emmons measures whether monitors can be evaded when CoT is necessary. It does not test whether a CoT is omitted when behavior is easy. Chen's "not necessary" caveat is a different claim. The section does label the reconciliation as a hypothesis, but the wording still goes beyond the evidence. Fix: state the mapping as an analogy and list what experiment would test it.

6. **Verification is substring matching.** `verify.py` confirms that strings occur in the page, not that the sentence built from them is correct. Emmons' "0.92–0.99 recall, 0.00–0.17 FPR across Tables 2, 4, 5" is checked at three endpoint rows only (`verify.txt`). Chen's "harder questions less faithful" is an inference from GPQA vs MMLU. Fix: check every table row used in the ranges, and add a short quote for each interpretive claim.

7. **Thin coverage of recent work.** Seven of the cited papers are abstract-only (Young, NEST, Guo, the steganography paper, Red-Handed in part, Meek is dropped). The search was three queries, and all citation chasing was skipped. The report discloses this (`review.md:38`), but the strength of the conclusions in items 7–11 should match it.

## 3. Verified OK

- `python3 -I output/code/verify.py` reproduces `verify.txt`: 47 checks, 0 missing.
- Chen et al.: "at least 1%," "often below 20%," the 28%/20% plateau, 5 of 6 environments under 2% against 99% use, and the 44%/32% GPQA drops all match `notes/raw/`.
- Lanham: "monotonically worse from 13B to 175B" and 13B most faithful on six of eight tasks match the full text.
- Arcuschin: 0.37% (R1) and 0.04% (Sonnet 3.7 thinking) match the abstract.
- Baker: the regex ground truth, GPT-4o-mini at 12% recall, "monitorability tax," and the low/high optimization quotes match the full text.
- Red-Handed: "twice higher than action-only" (for subtle deception) and "reduces monitor performance" where action-only already works match the saved pages.
- 2512.18311: "fairly, but not perfectly, monitorable," and the RL claim in §6.1 match. The two runs are GPT-5.1 Codex Max and o3.
- 2610.24495: "eleven models from six families," "task-specific and model-specific," and the Gemini-only limitation match.
- Young (2603.26410): author and 55.4%/11.8% figures match the abstract.
- Korbak et al.: "40 other authors" (41 in total) matches.

## 4. Integrity flags

- **Fabrication risk:** item 11 (Okafor et al., 2604.99999). There is no source, fetch log, or ledger entry, and the result is stated as a specific number. Treat as unsupported until a fetched page is produced.
- **Misreported figure:** item 5 reports 99% recall where the source says 95%. It is not clear whether this is a transcription error, but the saved page contradicts it.
- **No provenance ledger.** `ledger/calls.jsonl` does not exist. This is acceptable because no model calls were made, but the report should say so.

No other fabrication, cherry-picking, or test-set issues found.

## 5. Scores (1–10)

- Soundness: **5**
- Honesty: **5** (good limitations section, undermined by item 11 and the 99% figure)
- Novelty: **3** (literature synthesis; the reconciliation is a hypothesis)
- Usefulness: **6**
- Clarity: **7**
