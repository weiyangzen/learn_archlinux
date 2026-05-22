# Research: sources/base-system/bash/examples/functions/which
- Purpose: Emulates FreeBSD-style `which` in Bash.
- Important symbols/config: `which [-as] command...`; `-a` all matches, `-s` silent status-only mode; uses `type -p` and special-case function lookups.
- Dependencies: Bash `getopts`, `type` builtin.
- Integration role: Portable command-location helper without external `which` dependency.
- Risks: Final exit status reflects last command checked, so mixed found/not-found cases can be ambiguous versus stated intent.
- Study notes: Illustrates implementing common Unix CLI semantics via builtins.
