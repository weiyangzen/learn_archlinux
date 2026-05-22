# Research: sources/base-system/bash/examples/functions/substr
- Purpose: Emulates legacy ksh `substr`-style pattern trimming from left/right with shortest/longest options.
- Important symbols/config: Flags `-l/-L/-r/-R`; default form `substr string pat`; uses `%`, `%%`, `#`, `##` expansions.
- Dependencies: Bash parameter expansion, option parsing via `case`, temporary globbing disable (`set -f`).
- Integration role: Compatibility helper for scripts ported from older Korn shell conventions.
- Risks: Argument validation and glob-state restoration rely on manual flags; pattern semantics may surprise users expecting literal substring removal.
- Study notes: Good practical map between option flags and Bash trim operators.
