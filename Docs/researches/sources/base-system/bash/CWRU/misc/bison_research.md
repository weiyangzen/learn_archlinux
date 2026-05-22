# Research: sources/base-system/bash/CWRU/misc/bison

## Purpose
Tiny compatibility wrapper script that emulates `bison` by delegating directly to system `yacc`.

## Important symbols/config
- Shebang: `#!/bin/sh`.
- Special arg handling: strips leading `-y` (`if [ "$1" = '-y' ]; then shift; fi`).
- Core execution: `exec /usr/bin/yacc ${1+"$@"}` (legacy POSIX-safe argv forwarding).

## Dependencies
- Runtime dependency on `/bin/sh` and `/usr/bin/yacc` existing at fixed paths.
- No internal bash source-tree includes; standalone utility script.

## Integration role
Used in legacy build/tooling flows where scripts expect a `bison` command but environment only guarantees `yacc`. This keeps parser-generation steps functional without changing callers.

## Risks
- Hard-coded `/usr/bin/yacc` path reduces portability.
- Minimal option logic: only strips `-y`; other GNU Bison-specific options are not translated and may fail.
- Uses historical `${1+"$@"}` expansion style; valid but less clear to modern readers.

## Study notes
- This is intentional compatibility glue, not a full parser generator frontend.
- Behavior is effectively: normalize one flag, then replace process with `yacc`.
