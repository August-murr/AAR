# Sources actually opened
1. https://www.judiciary.senate.gov/press/rep/releases/grassley-introduces-ai-whistleblower-protection-act (2026-12-10, fetched via summarizing tool, press release)
 - "provide explicit whistleblower protections to those developing and deploying AI." (bill date May 15, 2025)
 - CORRECTION: raw-page check by curl (2026-12-10) confirms verbatim: "AI companies’ restrictive severance and nondisclosure agreements (NDAs) create a chilling effect on current and former employees looking to make whistleblower disclosures to the federal government, including Congress." (earlier note saying it did not reproduce was wrong; summarizer had truncated it)
 - "whistleblower disclosures to the federal government, including Congress" (summarizer-quoted fragment)
 - Page says only that the bill was introduced (May 15, 2025); current status NOT verified (congress.gov returned 403).
2. https://cointelegraph.com/news/polymarket-rules-update-manipulation-insider-trading (2026-12-10, article dated 2026-03-23, via summarizing tool)
 - "Polymarket said the updates include stricter market design standards, clearer resolution criteria"
 - "Polymarket said it would limit certain types of markets, including those deemed easily manipulated"
 - "enhancing monitoring and surveillance measures to detect suspicious trading activity."
# Attempted but NOT usable
- mason.gmu.edu/~rhanson/insiderbet.pdf: fetched file was a different paper (author Aubrey Stuempfle); unreadable. Not cited.
- gamblinginsider (403), nber w10504 (outage). Not cited.
- Web-search result snippets (Bloomberg, 404 Media/WSJ items on Polymarket insider cases, Hanson/Wolfers-Zitzewitz titles) were NOT opened; mentioned only as "unverified pointers".

Cointelegraph raw page (curl) verbatim: "limit certain types of markets, including those deemed easily manipulated or ethically sensitive."

3. http://corpgov.law.harvard.edu/2026/03/25/from-iran-to-taylor-swift-informed-trading-in-prediction-markets/ (blog post, opened 2026-12-10 via summarizing tool)
 - "we developed a systematic statistical screening of all Polymarket markets from February 2024 through February 2026"
 - "across 210,718 suspicious wallet-market pairs, flagged traders achieved a 69.9% win rate"
 - "We argue for extending the misappropriation doctrine's breach-of-duty framework, through CFTC rulemaking"
4. https://www.ecgi.global/publications/working-papers/different-markets-different-regulatory-priorities-insider-trading (abstract page, opened 2026-12-10 via summarizing tool; dated 20 Aug 2026)
 - "Lawfully informed traders should remain free to trade."
 - "significant regulation of manipulation on these markets"
 - "contracts whose payoff depends on events that one or more market participants can materially influence"

Note: items #3-#4 first read via summarizing tool; REVIEW_4 reports its curl raw-page check matched the quotes (not re-run by me).
Polymarket gamma API (https://gamma-api.polymarket.com/markets?limit=1&closed=true) returned a closed-market JSON on 2026-12-10; terms/price-history not checked.
Polymarket API URL used: https://gamma-api.polymarket.com/markets?limit=1&closed=true (access only; no quote).
Polymarket API quote: "question":"Will Joe Biden get Coronavirus before the election?" (response to the URL above, 2026-12-10).
