# Research: sources/base-system/bash/examples/functions/substr2
- Purpose: Alternative `substr` implementation using `getopts` for cleaner option parsing.
- Important symbols/config: `getopts "l:L:r:R:"`; same trim operations as `substr`; supports `substr string pat` fallback.
- Dependencies: Bash `getopts`, parameter expansion, controlled `set -f` toggling.
- Integration role: Refined compatibility version prioritizing parser structure over ad-hoc flag handling.
- Risks: Shares same pattern-vs-literal ambiguity and glob-state concerns as `substr`.
- Study notes: Useful side-by-side comparison with `substr` for shell parser style evolution.
