# Research: sources/base-system/bash/examples/loadables/pathchk.c

## Purpose
`pathchk` builtin validates pathname portability/validity and optional strict POSIX portability checks.

## Important Symbols/Config
- Option `-p` enables portable-char and POSIX minimum limit checks.
- `validate_path` checks component length (`NAME_MAX`), total path length (`PATH_MAX`), and searchable existing leading directories.
- Embedded portable character table and robust `safe_stat` loop on EINTR.

## Dependencies
- `stat/access/pathconf` APIs, Bash diagnostics and option parsing.

## Integration Role
Pre-flight validator for scripts generating filesystem paths across environments.

## Risks
- Uses mutable path slicing during validation.
- Relies on pathconf behavior that may be weak on remote/non-POSIX filesystems.

## Study Notes
Ported from historical GNU sh-utils implementation; comments document original provenance.
