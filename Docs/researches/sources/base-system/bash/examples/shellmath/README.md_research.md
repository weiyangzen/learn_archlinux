# Research: sources/base-system/bash/examples/shellmath/README.md

## Purpose
Project overview and usage guide for a Bash decimal arithmetic library (`shellmath`) plus demos and performance discussion.

## Important symbols/config
- Basic API: `_shellmath_add`, `_shellmath_subtract`, `_shellmath_multiply`, `_shellmath_divide`.
- Extended API: `_shellmath_getReturnValue`.
- Optimization switch: `__shellmath_isOptimized=1` to avoid subshell capture overhead.
- Demo entrypoints: `slower_e_demo.sh`, `faster_e_demo.sh`.

## Dependencies
- Requires sourcing `shellmath.sh` in scripts.
- References external tools for comparison/timing context: `awk`, `bc`.
- Mentions links to wiki/discussion resources (documentation only).

## Integration role
- Primary onboarding and behavioral contract for public API usage.
- Explains design intent (decimal math via integer/fraction split) and expected performance characteristics.

## Risks
- Performance claims are environment-specific and may not generalize.
- README statements about precision/behavior are descriptive and can drift from implementation over time.

## Study notes
- The optimized return-value path is central to practical runtime performance in Bash.
- README frames arithmetic semantics but real edge-case guarantees should be validated from `shellmath.sh` and `testCases.in`.
