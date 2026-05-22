# Research: sources/base-system/bash/examples/functions/seq2
- Purpose: Enhanced `seq` supporting reverse output (`-r`) and dynamic loop initialization logic.
- Important symbols/config: Runtime expressions in `INIT`, `COMPARE`, `STEP` evaluated via `eval`; supports `seq -r [low] high`.
- Dependencies: Bash arithmetic plus `eval` for pseudo-C-style loop emulation.
- Integration role: More flexible fallback sequence generator than `seq`.
- Risks: `eval`-driven control strings are harder to audit and maintain; still integer-only.
- Study notes: Demonstrates metaprogramming approach before robust `for ((...))` portability assumptions.
