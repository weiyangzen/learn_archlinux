# Research: sources/base-system/bash/tests/vredir.tests

## Purpose
Top-level test driver for varname-based redirection (`exec {var}...`) semantics, including success paths and error paths, then delegates to subtests.

## Important symbols/config
- Uses `${TMPDIR:=/var/tmp}`, temp file `TMPFILE`.
- `bar` opens append fd via `exec {v}>>$TMPFILE`, prints allocated fd.
- Writes via `>&$v`, verifies content with `cat`.
- Error injection: `readonly v=42`, re-run `bar`, test bad-fd writes through `grep` probes.
- Executes `${THIS_SH} ./vredir1.sub` through `./vredir8.sub`.

## Dependencies
- `${THIS_SH}` harness variable, external tools `cat`, `rm`, `grep`, Bash dynamic FD allocation.

## Integration role
Primary orchestrator for the whole `vredir` regression cluster.

## Risks
- Temp file path assumptions (`/var/tmp`) and writable permissions.
- Error-message pattern checks depend on exact stderr text containing `'$v: Bad'`.

## Study notes
- This script validates both fd allocation lifecycle and failure diagnostics before fan-out to specialized subcases.
