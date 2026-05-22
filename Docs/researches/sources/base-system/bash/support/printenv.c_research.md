# Research: `sources/base-system/bash/support/printenv.c`

## Purpose
A minimal `printenv(1)` clone used by Bash support/build workflows.

## Important Symbols / Config
- Entry point: `main(int argc, char **argv)`.
- Environment source: global `extern char **environ`.
- Modes:
- No args: print all entries (`NAME=VALUE`) via `puts`.
- One arg: prefix-match candidate, then confirm exact variable boundary by checking `=` after key.
- Exit codes: `0` on success, `1` if requested variable not found.

## Dependencies
- Standard C library headers: `<stdio.h>`, `<stdlib.h>`, `<string.h>`.
- Process environment contract (`environ`).

## Integration Role
Acts as a tiny, portable diagnostic/helper binary in environments where the system `printenv` may differ.

## Risks
- Only handles a single query variable despite accepting argv list shape.
- Prefix search relies on post-check for `=`; correct, but easy to misread as partial-match logic.

## Study Notes
- Behavior intentionally mirrors BSD-like simplicity, not GNU coreutils feature breadth.
