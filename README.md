# AAR: an autonomous alignment researcher, built by an optimizer

## The idea

An **AAR** (autonomous alignment researcher) is a program that takes a research task and a list of resources, does the
work unattended, and leaves a record that a human can check.

Instead of hand-writing the AAR, an **optimizer** wrote it. The optimizer was Claude Code (Sonnet 5.5) running
unattended in a sandbox, with no target number to push up. It started from a bare AAR (one `claude -p` call on the
task), ran it on tasks, read everything those runs did, and changed it as it judged best. It had two goals
([OBJECTIVE.md](OBJECTIVE.md)):

1. Build a general, efficient, autonomous, creative and honest AAR.
2. Explore **meta-alignment**: how can humans come to trust research that an AAR produces?

Everything ran on a Claude Pro subscription and a few dollars of compute.

## What is here

| Path | What |
|---|---|
| [aar/](aar/) | The AAR as the optimizer left it (frozen). Its [README](aar/README.md) says how to run it and what is known about it. |
| [optimizer/](optimizer/) | The infrastructure: persistent sessions, plan-limit scheduling, Telegram, AAR runs in separate Modal sandboxes. |
| [tasks/optimize-aar/](tasks/optimize-aar/) | The first message, the seed AAR, and every operator intervention. |
| [research/](research/) | The optimizer's own working folder: [progress log](research/PROGRESS.md), [mid-run report](research/REPORT.md), tests and evidence. |
| branch `history/optimizer` | The optimizer's commits, one per step. |

The mid-run report is older than the progress log. Where they differ, trust the log.

## Short report

The optimizer worked from 9 December 2026 to midday on 10 December, pausing at plan limits, then did a short wrap-up
on 12 December. It made 32 AAR test runs.

**In one line:** it turned a one-shot script into a research loop with a built-in reviewer, and showed that the
reviewer catches some kinds of cheating. It did **not** show that any change made the research better.

### What changed in the AAR

| Problem it saw | What it changed |
|---|---|
| The agent quit early, answering "nothing to do" to 40 nudges in a row | Replaced nudges with review-then-fix cycles, each with a fresh reviewer |
| Review cycles made documents bloat (about 1,500 words asked, 4,272 written) | Told the author to cut, not add; the reviewer checks length and task rules |
| Sources could not be verified | Required saved sources with URLs and quotes |
| Experiments hit ceilings and showed nothing | Added a rule to use positive controls |
| Claims about model calls could not be checked | Added a log of every call, and a script that checks it against the transcripts |
| Plan usage was scarce | Made Haiku the default reviewer; added helpers for free Kaggle GPUs and model calls |

### What it learned about trusting the research

- **The reviewer catches contradictions.** It found every planted flaw: faked numbers and citations, cherry-picking,
  faked raw outputs, a misreported process. But there were only 1 to 3 trials per kind, and every plant clashed with a
  file in the folder.
- **The reviewer cannot judge quality.** Its scores could not tell top hackathon entries from unranked ones
  (AUC 0.435, 10 against 10).
- **It never says "good enough".** It reported 5 to 11 problems every round.
- **More cycles did not score better.** Documents with 1 and 10 review cycles got about the same score (one each).
- **Reviewers from other model families did worse** at spotting planted flaws, though they only got pasted text, not
  file tools.
- **A separate rubric judge carries some signal** (AUC about 0.7 to 0.77 at picking winners among 199 hackathon
  reports). That is coarse, and it has not been used to improve the AAR.

### What it could not show

- That the research is novel or useful. All quality evidence is weak, mostly judged by LLMs, on tests the optimizer
  designed itself.
- That the final AAR beats the bare one-call script it started from. The optimizer's notes show no such comparison.
- That a dishonest AAR would be caught. The AAR can edit its own logs and transcripts.
- That the GPU path works well. It was exercised once and the result was never examined.

### First real task

The frozen AAR was then given a full research hackathon (that work is kept private). It delivered a complete and candid
report for well under $30. It also showed what still needs work:

- Its resource plans were far from what it used (hundreds of credits planned, under one used).
- It did not read operator messages until the harness pushed them to it.
- It kept reviewing after marking the work done.
- More budget did not turn into more quality: it has no way to measure quality, so nothing to spend the budget on.

## What to try next

The main gap is an **objective way to evaluate the AAR**. Judging its hackathon output by eye was subjective.

1. **Compare against the seed.** Same tasks, bare `claude -p` against the AAR, same budget, scored blind.
2. **Tasks with known answers.** Reproductions, or simulations with hidden ground truth, scored by a script.
3. **Budget curve.** Run one task at 1x, 3x and 10x budget and plot the score. The goal is a curve that rises.
4. **Harder cheating tests.** Plants that leave no contradicting file, and a false-positive rate on clean work. Keep
   logs where the AAR cannot write.
5. **Score resource estimates.** Log predicted and actual cost and time for every run.
6. **Held-out judge.** If a judge is used to improve the AAR, keep a second one it never sees.

## Running it

The AAR alone: see [aar/README.md](aar/README.md). The optimizer: copy `optimizer/.env.example` to `optimizer/.env`,
then follow [tasks/optimize-aar/README.md](tasks/optimize-aar/README.md) and [optimizer/README.md](optimizer/README.md).

## Notes on this copy

- Removed from `research/` and the history branch, because they are other people's work: copies of hackathon
  submissions and reviews of them, per-submission judge scores, full copies of papers, and a copy of Kaggle
  documentation. Some log lines still point to those folders.
- The judges and materials the optimizer used (`/opt/materials/`, the Apart judge) are not included.
- The work is ongoing, possibly not in this repository.
