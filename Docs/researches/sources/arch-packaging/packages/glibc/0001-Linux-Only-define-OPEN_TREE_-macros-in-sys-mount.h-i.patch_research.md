# Research: sources/arch-packaging/packages/glibc/0001-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch

## Purpose
Backport/fix for glibc `sys/mount.h` to avoid unconditional redefinition of `OPEN_TREE_*` macros (bug 33921) when kernel headers already define them.

## Important symbols/config
- Targets `sysdeps/unix/sysv/linux/sys/mount.h`.
- Wraps `OPEN_TREE_CLONE` and `OPEN_TREE_CLOEXEC` with `#ifndef` guards.
- Adds conditional inclusion of `<bits/cloexec.h>` and `O_CLOEXEC` aliasing to `__O_CLOEXEC` if needed.

## Dependencies
- Depends on glibc Linux sysdeps header layout.
- Interacts with UAPI `<linux/mount.h>` definitions and token forms across kernel versions.

## Integration role
- Prevents compile failures due to macro token differences across Linux versions.
- Complements related cloexec isolation patch.

## Risks
- Patch ordering with other `sys/mount.h` edits matters.
- If upstream diverges, hunk application can fail or silently alter expected macro semantics.

## Study notes
- Commit metadata: Florian Weimer, reviewed by Adhemerval Zanella, dated 2026-03-04.
