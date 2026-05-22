# Research: sources/base-system/bash/lib/sh/pathphys.c

## Purpose
Resolves paths to physical absolute forms by expanding symlinks component-by-component.

## Important symbols/config
- `sh_physpath(char *path, int flags)`:
  - normalizes path elements and follows symlinks up to `MAXSYMLINKS` (default 32).
  - detects loop/overflow (`ELOOP`, `ENAMETOOLONG`).
- `sh_realpath(const char *pathname, char *resolved)`:
  - absolute conversion using cwd + `sh_makepath` for relative input.
  - then delegates to `sh_physpath`.
- Cygwin special-case: delegates directly to `realpath(path, NULL)`.

## Dependencies
- `readlink`, path/cwd helpers, shell path macros.

## Integration role
Physical-resolution backend for shell operations requiring symlink-expansion semantics.

## Risks
- Fixed `PATH_MAX` buffers and concatenation logic can still reject long-but-valid paths.
- Filesystem races possible during iterative resolution.

## Study notes
Distinguish from `pathcanon.c`: this module resolves symlink targets, not just lexical cleanup.
