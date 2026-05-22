# Research: sources/arch-packaging/packages/glibc/0002-Linux-Only-define-OPEN_TREE_-macros-in-sys-mount.h-i.patch

## Purpose
Second patch in the mount/cloexec series to finalize conditional `OPEN_TREE_*` definitions after prior header refactoring.

## Important symbols/config
- Edits `sysdeps/unix/sysv/linux/sys/mount.h`.
- Adds `#ifndef OPEN_TREE_CLONE` and `#ifndef OPEN_TREE_CLOEXEC` guards.
- Removes explicit `#undef OPEN_TREE_CLOEXEC` from previous state.
- Keeps fallback `O_CLOEXEC` definition via `<bits/cloexec.h>`.

## Dependencies
- Depends on prior application of cloexec isolation patch (`[PATCH 1/2]`) due changed base index.
- Kernel UAPI headers may predefine these macros.

## Integration role
- Ensures glibc headers remain compatible across Linux header versions without macro redefinition conflicts.

## Risks
- Applying without patch 1/2 may fail or produce inconsistent macro setup.

## Study notes
- Commit message and rationale match bug 33921; this patch is explicitly `[PATCH 2/2]`.
