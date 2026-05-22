# Research: `sources/base-system/bash/tests/posixexp2.tests`

## Purpose
Primary Bash test driver script; orchestrates assertions and often invokes companion .sub fixtures or compares with .right expectations.

## Important Symbols / Config
- `basename`: `posixexp2.tests`
- `extension`: `.tests`
- `encoding`: `utf-8`
- `shebang`: `(none)`
- `referenced test assets`: (none explicit)
- `declared variables (sample)`: `u=x; (echo -n '15 '; printf '<%s> ' "foo ${IFS+a"b$u{ {"{{\}b} c ${IFS+d{}} bar" ${IFS-e{}} baz; echo .) 2>&- || echo failed in 15`, `l=t; (echo 16 ${IFS+h`echo -n i ${IFS+$l}h`ere}) 2>&- || echo failed in 16`, `l=t; (echo 17 ${IFS+h$(echo -n i ${IFS+$l}h)ere}) 2>&- || echo failed in 17`, `l=t; (echo 18 "${IFS+h`echo -n i ${IFS+$l}h`ere}") 2>&- || echo failed in 18`, `l=t; (echo 19 "${IFS+h$(echo -n i ${IFS+$l}h)ere}") 2>&- || echo failed in 19`, `l=t; (echo 20 ${IFS+h`echo -n i "${IFS+$l}"h`ere}) 2>&- || echo failed in 20`
- `declared functions (sample)`: (none obvious)

## Dependencies
- Bash/POSIX built-in `printf` semantics

## Integration Role
- Top-level suite entry executed by Bash test runner during parser/expansion conformance checks.

## Risks
- Encoding-sensitive content; locale/charset drift can cause false negatives.

## Study Notes
- File stats: `3692` bytes, `60` lines, detected type `Unicode text, UTF-8 text`.
- Decode path: `utf-8`; non-ASCII character count: `2`.
- Key shell option lines: `set -o posix ; shopt -u xpg_echo`
- Representative variable assignments: `u=x; (echo -n '15 '; printf '<%s> ' "foo ${IFS+a"b$u{ {"{{\}b} c ${IFS+d{}} bar" ${IFS-e{}} baz; echo .) 2>&- || echo failed in 15` | `l=t; (echo 16 ${IFS+h`echo -n i ${IFS+$l}h`ere}) 2>&- || echo failed in 16` | `l=t; (echo 17 ${IFS+h$(echo -n i ${IFS+$l}h)ere}) 2>&- || echo failed in 17` | `l=t; (echo 18 "${IFS+h`echo -n i ${IFS+$l}h`ere}") 2>&- || echo failed in 18` ...
- Keyword density hints: printf:17, shopt:1, set:1, for:1
