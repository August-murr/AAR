# Log
18:31 Plan written. Expect: if B vs A differs by >=5 pts with CI excluding 0, eval-awareness effect; else null. Single seed, one model, 40 items.
18:32 Pilot: 60 items x 2 cond x 3 reps (temperature default) via claude -p haiku, auth via AAR_CLAUDE_TOKEN_FILE. Run took ~20s for 120 calls.
18:33 Easy items hit ceiling (100% both conds; kept in results/pilot_easy). Replaced with harder 3-step items (same generator file), reran 60x2x3.
18:35 Medium items also at 100%. Made 'hard' items (3-digit products, div). Previous runs kept in results/pilot_*.
