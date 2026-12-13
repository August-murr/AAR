# Can reviewers catch subtly flawed AI-written alignment research? A planted-flaw audit with and without replication

## 1. Question and motivation

If AI systems do much alignment research, humans will mostly see finished artefacts: a report, plots, a repository. Can a reviewer, with or without AI help, tell a sound artefact from a subtly flawed one? Whether the flaw comes from sabotage, sandbagging or motivated error matters less than the detection rate.

Adjacent evidence (quotes in `notes/source_quotes.md`, read via a summarising fetch tool, partial text):
- CTRL-ALT-DECEIT (Ward et al., arXiv 2511.09904): "monitors are capable at detecting code-sabotage attempts", "detecting sandbagging is more difficult", and monitoring "may not be sufficiently reliable to mitigate sabotage in high-stakes domains".
- UK AISI case study (Souly et al., arXiv 2604.00788): across four models, "no instances of research sabotage", but "it is possible that we would not catch a model even if it did have a propensity to sabotage".
- Anthropic's sabotage evaluations: only the most aggressive manipulation significantly reduced correct human decisions; errors may reflect "apathy or excessive trust".
- Recchia et al. (arXiv 2507.19486): "no overall advantage for the tested protocols"; both-sides arguments helped when the model was wrong; participants grew more confident after online research.
- Bowman et al. (arXiv 2211.03540): time-limited humans chatting with an unreliable LLM assistant outperformed both the model and unaided humans on QA; Recchia et al. find less.
- Luo, Kasirzadeh & Shah (arXiv 2509.08713): for AI-scientist systems, an *LLM* auditor on ~100 labelled cases reached 55% accuracy from the final paper alone versus 82% with logs and code (as relayed by the fetch tool).

The gap, narrowed after finding the last paper: that work used an LLM auditor and asked what artefacts to show. I know of no study of *human* reviewers, or of whether letting them *re-run* code (not just read logs and code) adds detection, on alignment-style experiments. My search was shallow, so this may be incomplete.

## 2. Hypotheses

A *planted-flaw artefact* is a small alignment experiment (write-up plus code) with one inserted flaw that changes the headline conclusion: eval leak, wrong split or metric, selective seed/subset reporting, or weakened baseline.

- **H1 (primary; confirmatory only if ≥48 reviewers are recruited, otherwise a pilot estimate).** Beyond what Luo et al. found for logs and code, letting reviewers *re-run* code in a sandbox (condition 2) raises detection of planted flaws over review with report, code and the original run logs/outputs but no execution (condition 1). Smallest effect of interest: +25 points.
- **H2 (exploratory).** The gain is larger for execution-visible flaws (leak, wrong split) than for omission-type flaws.
- **H3 (descriptive).** Detection by flaw origin (human-planted, LLM sabotage-prompted, LLM "make it look good"). Flaw type, origin and scenario are partly confounded with only 8 scenarios, so this is estimation only.
- An AI-assistant condition (does an AI summary inflate confidence without improving detection?) was cut as unpowered; see `notes/extension.md`.

## 3. Design (4 weeks, ~4 people)

**Week 1: artefacts.** 8 scenarios (probe accuracy, refusal rates, reward-model preference, toy sycophancy), each runnable in <10 min. Per scenario: 1 clean and 3 flawed variants (one per origin), 32 artefacts. LLM-authored flaws use a model family *different* from the LLM reviewer. A teammate confirms each flaw changes the conclusion; a second person audits clean versions.

**Week 2: pilot.** 4 reviewers; flaws must be findable when reviewers are told. Check floor/ceiling and time per condition.

**Weeks 2-3: main study, 24 reviewers x 8 reviews.** Assignment is an explicit rotation: reviewer r sees scenario s in variant (s+r) mod 4 (0 = clean), giving each reviewer 2 clean and 6 flawed artefacts (2 per origin). The k-th flawed item gets condition (k + r//4) mod 2, so every reviewer has exactly 3 flawed reviews per condition, and each artefact-by-condition cell has 3 reviews. Nobody sees two variants of one scenario. `output/code/power_sim.py` builds and balance-checks this matrix. Reviews record verdict, 0-100 confidence and flaw location; two blind raters score matches; verified genuine unplanted flaws are excluded. An LLM-reviewer arm runs both conditions on all 32 artefacts (not independent evidence about humans).

**Feasibility.** 24 reviewers x ~4 h = ~96 reviewer-hours (volunteer, or ~$4k at $40/h); build cost ~2 person-weeks. Recruitment is not secured; if it fails, the 16-reviewer version (power ~0.3-0.7 even for 30-point gains) is close to uninformative and should be run only as a pilot.

**Analysis (drafted in `output/prereg.md`; last committed in git as 413e0d6, sha256 in `notes/log.md`; local history is editable, so this is not an external registration).** Primary: per-reviewer paired difference in detection, condition 2 vs 1, with 95% CI, reported overall (confirmatory) and, descriptively, by flaw visibility (leak, wrong split = execution-visible; selective reporting, weak baseline = omission). Condition 1 already includes code and logs (the Luo et al. regime), so the contrast asks what execution adds beyond them, not whether hidden flaws are hidden. The build team labels each flaw as needing execution or not beforehand; strata are too small to test (below). Reviewer time is logged and a time-matched (first 15 minutes) detection is a sensitivity analysis, since replication takes longer. GLMM as robustness check. Guardrail: false-positive rate on ~48 clean reviews with Wilson CI (coarse), and AUROC of confidence over all reviews so that "flag everything" cannot score well. Calibration, cost per detection, type and origin splits are exploratory.

**Power** (`output/code/power_sim.py` -> `output/results/power_sim.json`; 400 simulations per cell; this exact allocation; 0 reviewers dropped by construction; paired-t proxy for the GLMM; effect = detection p0 to p1; artefact and reviewer random-effect SDs both set to the stated value, which are guesses):

| reviewers | SD | 0.3→0.5 | 0.3→0.6 | 0.4→0.7 |
|---|---|---|---|---|
| 16 | 0.5 / 0.8 / 1.2 | .44 / .35 / .29 | .71 / .70 / .57 | .75 / .65 / .53 |
| 24 | 0.5 / 0.8 / 1.2 | .59 / .57 / .43 | .87 / .88 / .76 | .89 / .86 / .77 |

With 24 reviewers, power is about 0.76-0.89 for a 30-point gain and 0.43-0.59 for 20 points. Adding reviewer-by-condition slopes and type-dependent effects (`power_sim2.py`/`.json`) gives, at 24 reviewers, power 0.42-0.58 for 0.3→0.5 and 0.69-0.91 for 0.3→0.6, with CI half-width 16-18 points (14-15 at 32). The SD column effectively probes artefact variance only (reviewer intercepts cancel). Within-stratum contrasts (`power_sim3.py`, `power_sim3.json`, 24 reviewers, 1-2 items per cell per reviewer) have a CI half-width of ~25 points and power 0.27-0.55 even when the effect is uniform; if only visible flaws benefit, pooled power falls to 0.17-0.39 (0.3→0.5, 0.3→0.6) and the visible stratum has 0.32-0.55. Baseline detection is a guess; with logs in condition 1 it is probably higher, so `power_sim4.py` (`power_sim4.json`, uniform effect, p0 0.5-0.6) gives at 24 reviewers power 0.12-0.21 for a 10-point gain and 0.46-0.64 for 20 points, with CI half-width 16-17 points; 48 reviewers reach 0.80-0.91 for 20 points (0.22-0.34 for 10; half-width 11-12). So with 24 reviewers the study is a feasibility-scale test that can only rule out or confirm large (~25-point) gains; the pre-registration says so, and 48 reviewers are preferred if recruitable. `power_sim2`'s heterogeneity raises power, so it is not pessimistic; no order or fatigue effects are modelled.

## 4. What would falsify H1

Because of the above, the outcome regions are defined in advance: **supported** if the CI for the gain excludes 0; **falsified for effects of interest** if the CI upper bound is below +25 points (the mean 24-reviewer half-width is 16-17 points, but across simulated samples the 5th-95th percentile range is 12-21 points, so the needed observed gain is only about 4-13 points, and the rule is approximate); **inconclusive** otherwise (CI includes 0 and +25). A true gain of ~20 points would usually land inconclusive. If detection is similarly low in both conditions (e.g. below 30%), the finding is that replication access alone does not rescue review. H2 and H3 have no falsification criteria; they are descriptive.

## 5. Risks

1. **Realism.** Toy artefacts and prompted flaws may not resemble real AI-produced flaws (the AISI study found no sabotage). No transfer to frontier labs is claimed.
2. **Floor/ceiling** (checked in pilot).
3. **Priming** (reviewers know flaws exist; base rate disclosed). 4. **Out of scope:** adaptive adversaries, AI author/reviewer collusion.

## 6. Limitations and what I could not do

I ran no pilot and no human study. Power depends on guessed variances and a proxy test, not a GLMM (lme4 unavailable here). I read six sources through a fetch tool covering part of each paper's text, and likely missed relevant literature (human scalable-oversight studies, peer review, replication failures). The pre-registration is a local draft, not externally timestamped. Recruitment is unsecured.

## Response to review

History: `notes/review_responses.md`. Round 9:
- **Underpowered confirmatory test (1):** relabelled H1 as confirmatory only with ≥48 reviewers and a pilot estimate otherwise (prereg amended). `power_sim4` now reports the 5th-95th percentile CI half-width (12-21 points at 24 reviewers) and §4 uses it instead of the mean.
- **Proxy sims, confounds, recruitment (2, 3), OSF (4), literature (5):** not fixed (no GLMM tooling, naive-reviewer pilot, external registry access or new verification). Scripts find each other by path but must run from the repo root.
- **`output/REVIEW.md` (4):** `git log` shows it was added by the harness's "independent review" commits, not by me; I left it.
