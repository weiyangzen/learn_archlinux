# Research: sources/base-system/bash/examples/loadables/realpath.c

## Purpose
`realpath` builtin canonicalizes pathnames with optional existence checks, quiet mode, and array collection.

## Important Symbols/Config
- Options: `-a varname`, `-c`, `-q`, `-s` (dot-dot canonicalization without symlink resolution), `-v` verbose mapping.
- Uses `sh_realpath` or `sh_canonpath(make_absolute(...))` depending on mode.
- Optional indexed array assignment for each resolved path.

## Dependencies
- Bash path helpers (`sh_realpath`, `make_absolute`, `sh_canonpath`), `stat`, array APIs.

## Integration Role
In-process path normalization utility for script correctness and performance.

## Risks
- `-s` and default resolution semantics differ; misuse may cause subtle path meaning differences.
- Array assignment still occurs under quiet mode, which can surprise users.

## Study Notes
Useful for understanding Bash-internal path canonicalization APIs compared to libc `realpath`.
