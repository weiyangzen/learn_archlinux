# Research: sources/base-system/bash/examples/functions/basename
- Purpose: Shell-function replacement for `basename(1)` with optional suffix stripping.
- Important symbols/config: `basename path [extension]`; trims trailing `/` before `${path##*/}` then `${path%${suffix}}`.
- Dependencies: Bash parameter expansion and loop control only.
- Integration role: Portability fallback for systems lacking external `basename`.
- Risks: Unquoted expansion in final `echo` may split glob-like output; suffix treated as pattern, not literal.
- Study notes: Compact demonstration of pathname trimming via pure shell expansion.
