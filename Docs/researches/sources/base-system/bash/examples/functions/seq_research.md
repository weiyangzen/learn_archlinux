# Research: sources/base-system/bash/examples/functions/seq
- Purpose: Pure-shell integer sequence generator with optional low bound; includes `iota` helper.
- Important symbols/config: `seq [low] high`; loops with `let`; `iota high` calls `seq 1 high`.
- Dependencies: Bash arithmetic and loops.
- Integration role: Fallback for environments without external `seq(1)`.
- Risks: Builds output in single string (less efficient for large ranges); integer-only.
- Study notes: Straightforward educational version emphasizing shell arithmetic locals.
