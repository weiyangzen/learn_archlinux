# Research: sources/base-system/bash/tests/misc/run-r2.sh

## Purpose
Wrapper runner for `redir-t2.sh` using a specific Bash binary and redirected stdin fixture.

## Important symbols and config
- `../../bash ./redir-t2.sh < /etc/passwd`
- Ensures script runs with in-tree Bash executable, not system shell.
- Supplies deterministic initial stdin content from `/etc/passwd`.

## Dependencies
- Relative path `../../bash` must exist/executable from `tests/misc`.
- `redir-t2.sh` in current directory.
- Readable `/etc/passwd` on host.

## Integration role
Provides reproducible harness for fd redirection test by controlling interpreter and initial input stream.

## Risks
- Relative path coupling can break if invoked from unexpected cwd.
- Still requires tty interaction due to nested `/dev/tty` read in target script.

## Study notes
This file is intentionally tiny; behavior is primarily defined by `redir-t2.sh`.
