# Research: sources/base-system/bash/lib/sh/pathcanon.c

## Purpose
Lexically canonicalizes paths (`.`, `..`, repeated slashes) with optional existence checks during reduction.

## Important symbols/config
- API: `sh_canonpath(char *path, int flags)`.
- Behavior:
  - collapses redundant separators.
  - removes `.` components.
  - processes `..` with controlled backtracking.
- Optional checks:
  - `PATH_CHECKDOTDOT`, `PATH_CHECKEXISTS` trigger `_path_isdir` validation as path is built.
- Preserves leading `//` semantics per POSIX.
- Cygwin-specific `_is_cygdrive` handling.

## Dependencies
- Shell path macros (`ROOTEDPATH`, `DIRSEP`, `PATHSEP`, etc.), `stat`.

## Integration role
Used in shell path normalization where physical symlink resolution is not required.

## Risks
- Flag-driven existence checks can introduce I/O cost and race exposure.
- Behavior differs from physical canonicalization (`pathphys.c`).

## Study notes
Supports in-place mode via `PATH_NOALLOC`; caller must respect ownership semantics.
