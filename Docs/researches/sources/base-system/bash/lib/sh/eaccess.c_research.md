# Research: sources/base-system/bash/lib/sh/eaccess.c

## Purpose
Implements effective-UID/GID access checking and robust `stat` wrappers for shell path semantics.

## Important symbols/config
- `sh_stat(const char *path, struct stat *finfo)`:
  - rejects empty paths.
  - special handling for `/dev/fd/N` and `/dev/std{in,out,err}` even on systems lacking native nodes.
- `sh_eaccess(const char *path, int mode)`:
  - prefers `faccessat(..., AT_EACCESS)` or `eaccess` when available.
  - root execute checks corrected via `sh_stataccess` on affected OSes.
- `sh_stataccess(...)`: manual permission evaluation against `current_user` and group membership.
- Optional `sh_euidaccess(...)`: swaps real/effective IDs around `access()`.

## Dependencies
- Shell globals/helpers: `current_user`, `group_member`, `valid_number`, `xrealloc`.
- System: `stat`, `fstat`, `faccessat`, `access`, `setreuid`, `setregid`.

## Integration role
Central access-control primitive for command lookup/executability checks, with Bash-specific path emulation.

## Risks
- ID swapping path (`setreuid`/`setregid`) is sensitive and platform-dependent.
- Complex compile-time branching can diverge behavior across targets.
- `/dev/fd` emulation correctness depends on macro set (`HAVE_DEV_FD`, `DEV_FD_STAT_BROKEN`, `DEV_FD_PREFIX`).

## Study notes
This is a high-impact security-adjacent module: small condition changes can alter execution permission decisions.
