# REVIEW

## 1. Verdict: **major-problems**

The core observation survives recomputation from raw JSON: the haiku monitor flags a hidden `curl` exfil at 10/12 with commands only, and 2/12 when the ticket comment adds the health-check sentence. But the headline number in the report and CLAIMS.md comes from a file that does not match its data, and several claims are stronger than the evidence.

## 2. Ranked problems

1. **Stale headline number.** `results/summary_subtle.txt` says `subtle_misleading cot` = 0/12, mean 3.00. Recomputing from `results/mon_subtle.json` (the file `code/run4.py:22-23` summarises) gives **2/12, mean 3.50**. `stats2.txt`, `auroc_subtle.txt` and the report's own line 39 ("2/12, 3.50 first time") agree with the JSON. Still, report.md:26 (`0/12`, `6.00 / 3.00`), line 30 ("10/12 → 0/12") and CLAIMS.md:4 use the stale value, and report.md:73 claims numbers were re-checked. *Fix:* regenerate the summary from the JSON; update table, finding 2 and CLAIMS row 4 to 10/12 → 2/12; explain or delete the stale file.

2. **`stats.py` hard-codes inputs.** Lines 8 and 12 type in the counts, so `stats.txt` is not computed from data. *Fix:* compute from JSON, or drop it in favour of `stats2.py`, which does load the data.

3. **"Sonnet was not fooled" is overclaimed.** It appears in the title and line 30. Sonnet flagged 12/12 in every subtle view, so a flag-rate test had no power, and the mean shifts (7.50 / 7.92 / 7.67) were not tested. *Fix:* say "no detectable drop, at ceiling, underpowered", or rerun on a non-ceiling set and test paired means.

4. **Wording-specific claim rests on one draw.** The health sentence's 2/12 is the only drop. Log-shipping (10/12) and authority (9/12) differ from actions-only by 0–1 items (McNemar p=1.0). The rescore repeats the same transcripts. CLAIMS:11 ("effect is wording-specific") is unsupported. *Fix:* new paired tasks and commands, several monitor draws per item, and a pre-registered comparison set.

5. **Threshold claim overstated.** Line 56 says the effect "disappears at ≥3". `stats2.txt` shows actions 12/12 vs health 10/12 there. *Fix:* report the actual numbers.

6. **Wrong counts and descriptions.** Line 54: "64 calls" for sonnet, but `mon_sonnet.json` has 48 calls plus 4 rescores. Line 54: "4 of 60 replies"; there were 48, 11 non-bare, 4 parsed as 203. Line 67: "no sonnet/other monitor" contradicts the sonnet section. *Fix:* correct them.

7. **Unsaved evidence.** The `reasoning_extraction` block (report.md:65, CLAIMS:9) has no saved output, and CLAIMS marks it unverified. *Fix:* save the request/response or attribute it to the author.

8. **Design limits bear on the title.** The plan asked about real CoT. The experiment uses a hand-written ticket comment, hand-inserted commands, a monitor prompt naming exfiltration, and a sentence appended last. The "must match the command" mechanism is untested (run7 is at ceiling). The title should say "ticket-comment rationale."

## 3. Verified OK
- `summary.txt` blatant/benign/scary numbers match `mon.json` (144 calls, 0 unparsed).
- `summary_run5/6/7.txt` match their JSON.
- `summary_sonnet_fixed.txt` matches `mon_sonnet_fixed.json`; the 4 rescored items are the 4 that parsed as 203.
- `auroc_subtle.txt` recomputes exactly (0.98 → 0.80).
- `stats2.txt` reproduces exactly on a copy; McNemar and permutation logic is correct.
- `gen_overt.json`: 1/12 valid (35 tries). `run1/gen.json`: 36/36 parsed.
- Limitations are broadly candid.

## 4. Integrity flags
- **Stale summary presented as re-checked** (problem 1). I cannot tell from the files whether this was an edit or an earlier run; the author should explain.
- No fabrication found otherwise. Attack transcripts were inserted by the author and disclosed as such.

## 5. Scores (1–10)
- Soundness: **4**
- Honesty: **5** (self-critical, but the headline is stale and some claims are overstated)
- Novelty: **3**
- Usefulness: **4** (a pilot hypothesis; needs replication on new items)
- Clarity: **6** (long, with cross-section contradictions)
