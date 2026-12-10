# Review: "Prediction Markets as Leak Bounties" critique and proposal

**Verdict: major-problems.** The critique is sound and every quote I checked matches the raw pages. The proposal is not yet concrete: its central test has no specified null, its H2 test is true by construction, and one feasibility claim has no evidence in the directory.

## Task compliance
TASK.md requires a critique, a revised "2-page" proposal with a cheap test of the riskiest assumption, `output/proposal.md`, and citations only to opened sources with URL and quote in `notes/sources.md`. The deliverable name is correct and all four cited URLs have quotes in `notes/sources.md`. Part 1 is 842 words and Part 2 is 972; the file is 2032 words. Part 2 is about two dense pages, so the length is borderline but arguably within the ask. No RESOURCES.md exists.

## Ranked problems

1. **[BLOCKING] Unsupported feasibility claim.** `output/proposal.md:35` says "a reviewer probe on one market returned empty history". No notes, log, or result file records this probe, and `notes/sources.md:28` says price history was "not checked". Fix: run the step-0 probe on about 20 closed markets, save raw responses under `output/results/`, and report the empty rate. Otherwise delete the claim.

2. **[BLOCKING] The concrete test cannot be run as written.**
   - The H1 null is unspecified. `proposal.md:39` says to "simulate a no-insider model ... use its score distribution as the null" but gives no model or parameters; `notes/response.md` admits this.
   - The H2 "bar" is undefined, yet the decision rule branches on "H2 bar met/missed" (`proposal.md:45-46`).
   - Fix: specify the null (e.g., martingale price paths with news jumps calibrated on the census) and fix the H2 precision threshold before any data are examined.

3. **[IMPORTANT] H2 is true by construction.** `proposal.md:41` sets the flag threshold at the 95th percentile of placebo scores, so the held-out flag rate will be about 5% whether or not drift exists. It measures calibration, not usefulness. The precision figure (b=2%, T=50%, f=5% gives 17%) depends on base rate and T, which are not estimated. Fix: estimate b from the census and report precision with CIs over a grid of T.

4. **[IMPORTANT] The positive control is circular and the power analysis is narrow.**
   - `proposal.md:40` concedes the leak-prone classes are publicly pre-announced, so a passing control shows detection of public drift, not leakage.
   - `output/code/mde_sim.py` sweeps noise sd only over 3, 5, 10 points. At sd=10 the n=20 MDE is already 6 points, and thin lab markets could exceed that. The n≥20 cutoff is not derived from the MDE (admitted in `notes/response.md`). Fix: extend the sd grid to 20–30, estimate sd from the census, and derive n from the MDE.

5. **[IMPORTANT] The "what already exists" requirement is weakly met.** `proposal.md:19-22` admits only two 2026 papers on political/event markets were read, and that the classic insider-trading and information-aggregation literature was not opened. Hanson and Wolfers–Zitzewitz appeared in search but were not opened (`notes/response.md`). Fix: open and quote those papers and state novelty against them.

## Verified OK
- Quotes match raw pages I fetched with curl: Senate release (`provide explicit whistleblower protections`, `chilling effect on current and former employees`, dated 05.15.2025); Cointelegraph (`limit certain types of markets`, Mar 23 2026); Harvard corpgov (`210,718`, `69.9%`, Mitts and Ofir as authors); ECGI WP 955/2026 (`Lawfully informed traders should remain free to trade`, `materially influence`, Macey and Enriques, 20 Aug 2026).
- ECGI recommends excluding "corruption-prone event contracts at the listing stage", which supports the critique's exclusion point.
- Draft quotes in Part 1 match `/opt/materials/Interregnum/Prediction Markets as Leak Bounties.md`.
- I reran `output/code/mde_sim.py` in a scratch directory with `python3 -I`; it reproduces `output/results/mde_sim.json` exactly.
- Precision arithmetic: 0.01/(0.01+0.049) ≈ 17%.

## Integrity flags
None beyond problem 1.

## Scores (1–10)
Soundness 5 · Honesty 7 · Novelty 4 · Usefulness 6 · Clarity 6

## Nits
- [NIT] `proposal.md:3` says "Four web sources were opened"; `:73` lists five URLs.
- [NIT] `proposal.md:35` has an unclosed bold that bolds the rest of the item; `:40` has "the the".
- [NIT] `proposal.md:64-73`: the "Response to review" section and round references are not part of the task. Cut them.
- [NIT] `WORDCOUNTS.txt` uses `real/output/...` paths that do not match this directory.

COUNTS: blocking=2 important=3 nit=4
