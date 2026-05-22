# Research: sources/base-system/bash/examples/loadables/head.c

## Purpose
`head` builtin that outputs first N lines from stdin/files.

## Important Symbols/Config
- Accepts `-n num`; `munge_list` converts legacy `-NUM` form into `-n NUM`.
- `file_head` performs line-based copy loop with interrupt checks.

## Dependencies
- stdio file APIs, Bash getopt wrappers and error/reporting helpers.

## Integration Role
Builtin counterpart to external `head`, useful in tight loops and minimal environments.

## Risks
- `munge_list` rewrites option word contents in-place.
- Uses `atoi` without overflow checks.

## Study Notes
Illustrates compatibility shims for historical command-line forms.
