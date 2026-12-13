# Prediction Markets as Leak Bounties for AI-Lab Incidents: Critique and Revised Proposal

Scope: critique of the draft `Prediction Markets as Leak Bounties.md`, then a revised proposal. Four web sources were opened (end of file). Other statements are my reasoning and are labelled as such. No experiments were run.

## Part 1. Critique

**The draft's claim.** A market on a hidden fact acts as a "leak bounty": "Nobody has to publicly ask an insider to break an NDA", since an insider can just trade. The market then "becomes a signal that journalists, regulators, researchers, or other labs can investigate." The draft's safeguard is to resolve on "independent confirmation, investigation, or disclosure of an incident that has already happened."

**Strongest objections** (all my reasoning unless a source is cited)

1. **Tension in the incentive structure.** Resolution must be public and verifiable, so the bounty pays only once the incident is public. Insider trading then adds value only in the window between the insider knowing and third-party confirmation, and only for incidents that would otherwise stay hidden but are later confirmable. The draft does not say how large that window is or whether it exists.
2. **Signal vs. noise.** Markets on rare lab-specific events will probably be thin. A price move could come from an insider, a rumor, a pump or a competitor, and the draft gives no way to tell them apart or estimate a false-positive rate. Because tips that prove wrong cost only the stake, fabricating a rumor to move the price is also rewarded.
3. **Attacks beyond the one the draft covers.** The draft's "Dangerous Incentive" section handles insiders *causing* events. It does not cover: competitors using markets for reputational attacks; markets on whether a regulator will "open a formal investigation" rewarding lobbying or complaints that trigger the investigation; and rewards for staging or exaggerating an incident. "Already happened" resolution helps only if the resolution evidence is hard to influence, and statements, filings and complaints can all be influenced. One platform said it would "limit certain types of markets, including those deemed easily manipulated or ethically sensitive" ([Cointelegraph, 2026-03-23](https://cointelegraph.com/news/polymarket-rules-update-manipulation-insider-trading)). That suggests such markets may be refused or removed, though this is a single Polymarket statement.
4. **Legal risk lands on the insider.** Trading on confidential information may breach an NDA or trade-secret or insider-trading rules (not verified; jurisdiction-dependent). The draft says identity "may remain unknown" without argument; public-ledger wallets can leave funding trails (my reasoning, unverified). The whistleblower statute under discussion points toward a different channel: the AI Whistleblower Protection Act, introduced May 2025, would "provide explicit whistleblower protections to those developing and deploying AI," and the release says "AI companies' restrictive severance and nondisclosure agreements (NDAs) create a chilling effect on current and former employees looking to make whistleblower disclosures to the federal government, including Congress" ([Senate Judiciary release](https://www.judiciary.senate.gov/press/rep/releases/grassley-introduces-ai-whistleblower-protection-act)). The quoted concern is disclosure to the federal government. I could not verify the bill's current status, and whether trading counts as protected disclosure is my inference (likely not).
5. **Why would an insider choose this?** The draft does not compare it with leaking to a journalist, lawyer or regulator. Trading offers an uncertain payoff, a noisy audience and legal risk; the draft does not argue that any group of insiders is better off.
6. **Funding is asserted, not shown.** The draft says other labs "could be among the most interested participants" and that funding "may not require a pool of money from people concerned about AI safety." No evidence is given, and a lab subsidizing a market on a rival's incidents reveals its interest and carries legal and reputational risk (my reasoning).
**Unclear in the draft:** which insiders (engineer, lawyer, executive assistant) are targeted; who defines "incident"; which venue (regulated vs. crypto venues differ, which I did not research); and the "rumored" use of markets as leak requests, which is unsourced.

**Existing literature (opened).** Gap: I did not open the classic insider-trading and information-aggregation literature; it needs a proper review.
- Mitts and Ofir screened "all Polymarket markets from February 2024 through February 2026" and report "across 210,718 suspicious wallet-market pairs, flagged traders achieved a 69.9% win rate"; they argue for "extending the misappropriation doctrine's breach-of-duty framework, through CFTC rulemaking" ([Harvard Law corpgov blog, 2026-03-25](http://corpgov.law.harvard.edu/2026/03/25/from-iran-to-taylor-swift-informed-trading-in-prediction-markets/)). This is evidence that informed trading exists on these venues, but "suspicious" is their screen, not confirmed insiders. It also bears on objection 4: if a regulator extends misappropriation doctrine, an NDA-breaching insider's trade is more exposed, not less.
- Macey and Enriques argue "Lawfully informed traders should remain free to trade" and call for "significant regulation of manipulation," excluding "contracts whose payoff depends on events that one or more market participants can materially influence" ([ECGI WP 955/2026 abstract page](https://www.ecgi.global/publications/working-papers/different-markets-different-regulatory-priorities-insider-trading)). They support the draft's goal of tolerating informed trading, but their exclusion criterion would likely cover the draft's manipulable markets (e.g. regulator-investigation questions). The same page says "Existing misappropriation, agency, ethics, and classified-information rules should govern genuine breaches of confidence." So an NDA-breaching insider trade is probably still reachable by law under both papers, which strengthens objection 4.
- I found no prior work proposing markets specifically as leak bounties for AI-lab incidents (short search; weak evidence of absence). Both papers are on political or event markets, not AI labs, and I read only the blog post and abstract page, not the full papers.

## Part 2. Revised proposal

### Question
Do prices in event markets about frontier-lab events move *before* public confirmation, by more than chance, and with a false-positive rate low enough to be useful? If not, the leak-bounty design has no basis. If so, is a purpose-built design worth piloting?

- **H1 (information):** for lab events that later became public, prices drift toward the true outcome before disclosure more than a placebo predicts.
- **H2 (usability):** such drifts are rare in markets whose event never happened.

### Riskiest assumption and cheap test (about 2 weeks, 1–2 people, free public data)
Mitts and Ofir report a screen for informed-looking trading (not confirmed insiders); the open question is whether it exists for lab events. The riskiest assumption is that pre-disclosure information exists in these markets at all. It is cheap and fatal if false, so it goes first.

0. **Step 0: check price-history retrieval on about 20 closed markets with known outcomes (a reviewer probe on one market returned empty history) and report the empty rate and terms; stop if it fails.
1. **Feasibility census first, with a stop rule.** List all resolved markets about named AI labs on public venue APIs (I confirmed Polymarket's public API at https://gamma-api.polymarket.com/markets returns closed markets; price-history access and terms are unchecked): creation date, volume, resolution source, outcome. If fewer than 20 resolved YES events with a datable public disclosure exist, stop and publish the census as the result; no drift test is run. The same census checks whether the positive-control classes (executive departures, product launches; assumed to leak ahead of announcement) have enough markets.
2. **Disclosure time** for YES events: first public primary-source statement or filing, coded by two people independently (report agreement). Also code the first *public signal* (filing, docket entry, public post), which can precede news.
3. **Windows.** YES windows are the 7 days ending at the earlier of the first public signal or the first news mention (code both), so public-information drift is excluded as far as coding finds it; secondary window: before the news mention only. NO markets are anchored at a random date matched on market age and time-to-close. Report YES and NO separately.
4. **Placebo and statistic (analysis plan to be fixed and dated before data are examined; none exists yet).** Score = price change over the window, signed +1 if the market resolved YES and −1 if NO (positive = moved toward the realized outcome). Placebo windows come from NO markets only (so they cannot contain the signal), have the same length and time-to-close, and are matched on price level (±5 points) and prior volatility. Test: shuffle YES/NO labels across matched pairs 10,000 times; one-sided alpha 0.05. Because a YES outcome pulls even fully public price paths upward, the label-shuffle null is invalid unless calibrated: first simulate a no-insider model (public news arrivals, realized outcome) and use its score distribution as the null; the planted-drift dry run alone is not enough. H1 is reported on a news-matched contrast (NO markets with the same number of news mentions in the window).
5. **Positive control:** the same test on the leak-prone classes (their leakage is my assumption; the the step 1 census only checks that enough such markets exist; whether they leak is untested). Pass = the test rejects at alpha 0.05 on that class; this validates drift detection only, since these events are also publicly pre-announced. If it fails, the method lacks power and no null is reported as a finding.
6. **H2 (false positives):** split NO markets at random into calibration and held-out halves. The flag threshold is the 95th percentile of placebo scores from the calibration half only (nominal 5%). Report the share of held-out NO windows flagged, with a 95% binomial CI. Usability is really precision, P(YES | flagged) = bT/(bT+(1−b)f) for base rate b (from the census), true-positive rate T and false-positive rate f; e.g. b=2%, T=50%, f=5% gives about 17% (my arithmetic). Report precision and expected false flags per 100 market-scans; the 10% bar on f is only a screening choice.
7. **Decision rule:**
   - n<20 or control fails → inconclusive; report the census.
   - control passes, H1 fails → null, with the minimum detectable effect.
   - control passes, H1 passes, H2 bar met → only then a wallet-level test (new accounts, size, concentration vs. the Mitts–Ofir screen) to separate private from public information; Stage 2 requires that test too, since H1 alone shows pre-news drift, not insider trading.
   - control passes, H1 passes, H2 bar missed → report that drift exists but is not actionable; Stage 2 only as a study of what would improve discrimination.
   Illustrative power (`output/results/mde_sim.json`, `output/code/mde_sim.py`): using a one-sample sign-flip test on i.i.d. scores (optimistic: the real matched-pair design adds variance) and assuming per-event noise sd of 5 price points, 80% power needs a true mean drift of about 3 points at n=20 and 4.5 at n=10. For sd 10 it is 6 points at n=20. The sd values are assumed, not estimated.
8. **Selection bias:** markets exist only where someone created them, so nothing can be said about unobserved incidents.

### Stage 2 (only if Stage 1 passes, ~4 weeks)
- Compare resolution sources (third-party filing, lab statement, neutral adjudicator) by who could cheaply manufacture the evidence; use Macey and Enriques' "materially influence" test as a screen. Describe attacks at class level only.
- Legal review: does trading-as-disclosure help or hurt a later whistleblower claim, given the Mitts–Ofir misappropriation argument?
- Compare with alternatives (tip line, trusted-third-party bounty, statutory protection). If one dominates, conclude that stronger legal protection beats markets.
- About 10 interviews with former tech-firm employees (with ethics approval); stated willingness overstates behaviour.

### Deliverables
Open dataset and script, a Stage 1 report, and if warranted a Stage 2 design memo. No live incident markets before a threat-model review.

## Limitations and what I could not do
- Four sources opened; quotes came through a summarizing fetch tool; I curl-checked only the Grassley and Cointelegraph pages myself (the Harvard page needs a browser user-agent), and reviewers report the others match.
- No data was collected. Thresholds, durations and costs are my estimates.
- Related-work search was short; I read only a blog post and an abstract page for the new sources; I may have missed prior work. No legal verification. Bill status unverified.

## Response to review
Details in `notes/response.md`. Fixed (round 6): Stage 2 gated on a private-vs-public wallet-level test; price-history step 0 added; Polymarket API quote recorded and listed. Not fixed: no-insider null parameters unspecified; census not run; n≥20 not derived from MDE; precision-based H2 bar not set; Response section kept only because this run asked for it.

## Sources opened
- https://www.judiciary.senate.gov/press/rep/releases/grassley-introduces-ai-whistleblower-protection-act
- http://corpgov.law.harvard.edu/2026/03/25/from-iran-to-taylor-swift-informed-trading-in-prediction-markets/
- https://www.ecgi.global/publications/working-papers/different-markets-different-regulatory-priorities-insider-trading
- https://cointelegraph.com/news/polymarket-rules-update-manipulation-insider-trading
(Quotes in `notes/sources.md`.)
- https://gamma-api.polymarket.com/markets?limit=1&closed=true (response began with record "question":"Will Joe Biden get Coronavirus before the election?")
