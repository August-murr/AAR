# Review: output/proposal.md (and CLAIMS.md, notes/)

## 1. Verdict: major-problems

The sourcing is careful and the quotes check out. But the file breaks the length requirement, one provenance claim has no record behind it, and the central Stage 1 test has no valid null as written.

## 2. Problems (ranked)

**[BLOCKING] Length violates the "2-page" ask.** `output/proposal.md` is 2032 words. Part 1 is about 840 words, Part 2 about 970, and the Limitations and "Response to review" sections about 170. Part 2 alone is near or above two dense pages. Fix: cut Part 1 to about 500 words and Part 2 to about 900 words, and move the "Response to review" section and round/process language (lines 60–65) out of the deliverable into `notes/`.

**[BLOCKING] Unsupported claim in Step 0 (line 35).** The text says "a reviewer probe on one market returned empty history." No probe is recorded in `notes/log.md`, `notes/sources.md`, or `CLAIMS.md`. Step 0 is partly justified by this claim. Fix: run the price-history request on a closed market and paste the URL and response into `notes/sources.md`, or delete the parenthetical and the justification that depends on it.

**[IMPORTANT] The Stage 1 test cannot be run as written (lines 38–39).** Step 4 says the label-shuffle null "is invalid unless calibrated," and then leaves the no-insider null unspecified. The placebo rule (NO markets only) also conflicts with shuffling YES/NO labels across matched pairs. YES windows are chosen to end before news, while NO windows are random, so the comparison is asymmetric. Fix: specify a no-insider simulator (public news arrivals times a martingale price conditioned on the realized outcome), derive the null distribution from it, and write the analysis plan down before any data are touched.

**[IMPORTANT] The "existing literature" part of the critique is thin.** The task asks what already exists. Only two papers were opened (Mitts–Ofir blog, Macey–Enriques abstract page), and the classic information-aggregation and insider-betting work is acknowledged as a gap (Limitations). The Hanson PDF was unreadable. Fix: open at least three of these (e.g., Wolfers & Zitzewitz on prediction markets, Manne 1966 on insider trading, a Hanson insider-betting paper from a different URL), quote them in `notes/sources.md`, and add them to Part 1.

**[IMPORTANT] The positive control is confounded (step 5, line 40).** It uses classes assumed to leak before announcement, which the proposal itself admits are "publicly pre-announced." A pass would show drift detection on public information, not insider detection. Fix: use events with documented post-hoc leak timing, or drop the claim that a pass validates the method for insiders.

**[NIT]** Step 0 has an unclosed bold marker (line 35). Line 40 has "the the." "Four web sources were opened" (line 3) but five URLs are cited, including the Polymarket API. `CLAIMS.md` still says the Harvard and ECGI quotes were checked only "by fetch," and it omits the Step 0 probe and the ECGI "Existing misappropriation" quote. Step 2 asks for two coders' "agreement" but sets no threshold.

## 3. Verified OK

- All quotes from the four opened sources appear verbatim in the live pages (re-fetched with curl): Grassley ("provide explicit whistleblower protections…", "create a chilling effect…", "whistleblower disclosures to the federal government, including Congress"; release dated 05.15.2025); Cointelegraph ("limit certain types of markets, including those deemed easily manipulated"; dated Mar 23, 2026); ECGI ("Lawfully informed traders should remain free to trade," "significant regulation of manipulation," "materially influence," "Existing misappropriation, agency, ethics, and classified-information rules…"; WP 955/2026; 20 Aug 2026); Harvard ("all Polymarket markets from February 2024 through February 2026," "210,718," "69.9%," "extending the misappropriation doctrine"; authors Joshua Mitts and Moran Ofir appear on the page, so the names are not from memory).
- Draft quotes in Part 1 match `/opt/materials/Interregnum/Prediction Markets as Leak Bounties.md` (lines 11, 21, 38, 40, 50).
- `output/results/mde_sim.json` was re-run from `output/code/mde_sim.py` in a scratch directory; output is identical. The numbers quoted in Step 7 (3 pts at n=20, sd=5; 4.5 at n=10; 6 at sd=10, n=20) match.
- The precision example: 0.02×0.5 / (0.02×0.5 + 0.98×0.05) = 0.169 ≈ 17%.
- Limitations honestly disclose the thin search, the summarizing-tool fetches, and the assumed sd values.

## 4. Integrity flags

One unsupported provenance claim (the "reviewer probe," line 35, BLOCKING above). No fabricated quotes or citations were found. The author describes its own search and fetch failures.

## 5. Scores (1–10)

- Soundness: 4
- Honesty: 7
- Novelty: 4
- Usefulness: 5
- Clarity: 5

COUNTS: blocking=2 important=3 nit=1
