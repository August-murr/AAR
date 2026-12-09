# AAR v1
Run: `agentctl aar start --task TASK.txt --resources RES.txt --minutes N [--model haiku|sonnet|opus]`.
Design: system prompt (`prompts/system.md`) = plan to resources, cheap-first pilots, audit log, CLAIMS.md ledger,
self-critique, never stop early. `run` loops resumed sessions until 25% of time remains, then a fresh
independent reviewer session (`prompts/reviewer.md`, sees only files) writes output/REVIEW.md, then the
author responds. Status: untested beyond a smoke run (see /PROGRESS.md in the optimizer repo).
