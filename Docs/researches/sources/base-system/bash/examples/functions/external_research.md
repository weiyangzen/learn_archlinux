# Research: sources/base-system/bash/examples/functions/external
- Purpose: Ensures command execution uses an external binary, not a Bash builtin, by temporarily disabling builtins.
- Important symbols/config: `external cmd ...`; helper `builtin_p` queries `type -all -type`; uses `enable -n` and `enable` to restore state.
- Dependencies: Bash `enable`, `command`, `builtin type` parsing.
- Integration role: Niche utility for scripts requiring exact external implementation behavior.
- Risks: Race/side effects if shell state changes mid-call; parsing `type` output is format-dependent.
- Study notes: Practical workaround for builtin-vs-external ambiguity in Bash command resolution.
