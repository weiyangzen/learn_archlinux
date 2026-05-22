# Research: sources/base-system/bash/support/bashbug.sh.in

## Purpose
Autoconf template for generating `bashbug.sh` with host/build/version metadata and release-specific bug-routing behavior.

## Important symbols/config
- Substitution tokens: `@host_cpu@`, `@host_os@`, `@CC@`, `@CFLAGS@`, `@BASHVERS@`, `@RELSTATUS@`, `@host@`.
- Non-autoconf placeholder: `!PATCHLEVEL!` (patched later in build process).
- Bug routing logic:
  - prerelease statuses -> `chet.ramey@case.edu` (+ optional testers list)
  - stable -> `bug-bash@gnu.org`
- Editor fallback order includes `vim`/`gvim` additions versus generated script variant.

## Dependencies
- Same runtime tooling as generated script (`sendmail`/`rmail`, shell utilities, editor).
- Generation pipeline (configure + make-time patchlevel replacement).

## Integration role
Source-of-truth template for bug-report tool; build artifacts in release tarballs derive from this file.

## Risks
- Dual placeholder systems (`@...@` and `!PATCHLEVEL!`) increase generation complexity.
- User prompts and interactive flow make non-interactive automation difficult.

## Study notes
- Prefer editing this template, not generated `bashbug.sh`.
- Delta between `.in` and generated script can reveal packaging/version drift.
