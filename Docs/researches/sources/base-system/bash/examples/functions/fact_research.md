# Research: sources/base-system/bash/examples/functions/fact
- Purpose: Demonstrates recursion in shell functions using factorial computation.
- Important symbols/config: `fact n` returns `1` at base case and otherwise multiplies by recursive `fact(n-1)` via arithmetic expansion.
- Dependencies: Bash recursion, command substitution, arithmetic expansion.
- Integration role: Educational sample proving recursive function feasibility in shell.
- Risks: No input validation; deep recursion can hit performance/stack limits; non-integer input undefined.
- Study notes: Useful for teaching flow control, not for large-number numeric work.
