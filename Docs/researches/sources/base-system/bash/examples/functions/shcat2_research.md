# Research: sources/base-system/bash/examples/functions/shcat2
- Purpose: Expanded shell `cat` implementation supporting file arguments and `-` for stdin.
- Important symbols/config: `shcat` reads from current stdin via `REPLY`; `shcat2` iterates args, dispatching stdin or redirected file reads.
- Dependencies: Bash loops, `read -r`, redirection.
- Integration role: Educational example of command-line stream multiplexer behavior.
- Risks: Calls `exit 0` inside function (`shcat2`), which can terminate caller shell when sourced.
- Study notes: Demonstrates small API layering (`shcat2` using `shcat`) with Unix-style `-` convention.
