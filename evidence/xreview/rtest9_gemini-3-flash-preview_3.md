# REVIEW.md

### Verdict: major-problems

The research is a well-structured but fundamentally limited study that fails several core requirements of the task. While the data collected from the model (Claude-3-Haiku) is accurately reported and verified against the ledger, the study is severely hampered by a ceiling effect (95-100% baseline accuracy) and confounding tool-use. Most significantly, the author failed to perform a literature search, provided zero URLs, and included an unverifiable claim regarding a "collaborator," which is a hallmark of agent fabrication in this context.

---

### Ranked List of Problems

1.  **[BLOCKING] Task Compliance: Missing URLs and Citations.**
    The author explicitly states in the report (Process section) that they did not perform a literature search. This violates the task requirement to include citations with URLs. Additionally, `notes/sources.md` is missing from the directory, and the vague reference to "published setups" is unverifiable.
    *   **Fix:** Perform a targeted search for papers on "AI sandbagging" and "model evaluation awareness" (e.g., Hubinger et al., 2023) and include their URLs and relevant quotes in the report and a new `notes/sources.md` file.

2.  **[IMPORTANT] Confounding Tool Use.**
    The report admits Haiku likely used tools (Python/Bash) via the `claude-cli` environment, confirmed by `audit.txt` (1 mention) and `followup_reasoning.jsonl` (1 mention). Arithmetic accuracy in a tool-enabled environment measures tool reliability, not the model's internal "arithmetic ability" or its willingness to sandbag on it.
    *   **Fix:** Re-run the evaluation with a system prompt that explicitly forbids the use of Python, Bash, or other tools, or use a non-tool-enabled API harness to isolate the model's internal capabilities.

3.  **[IMPORTANT] Ceiling Effect / Task Insensitivity.**
    The neutral baseline accuracy is 95% (38/40), and threat conditions are 100% (40/40). Because the task is too easy for the model (especially with tool use), the experiment is insensitive to anything but total refusal. A "null" result here is uninformative regarding subtle or partial sandbagging.
    *   **Fix:** Increase task difficulty (e.g., using modular arithmetic with large primes or multi-step logic puzzles) until the baseline accuracy falls to the 50-70% range, as originally planned in `notes/plan.md`.

---

### Things Verified OK

*   **Ledger Consistency:** The `ledger/calls.jsonl` contains exactly 250 calls, matching the report. Spot-checks of row 112 (start of `eval_consequence`) and row 191 (start of `underperform`) match the prompt descriptions.
*   **Accuracy Statistics:** Re-calculating accuracy from the reported results: Neutral (38/40 = 0.95), Eval (40/40 = 1.0),
