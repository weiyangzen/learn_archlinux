# Research: sources/arch-packaging/packages/glibc/0001-include-isolate-__O_CLOEXEC-flag-for-sys-mount.h-and.patch

## Purpose
First patch of a two-patch series to decouple `<sys/mount.h>` from `<fcntl.h>` by isolating `__O_CLOEXEC` into dedicated `bits/cloexec.h` headers.

## Important symbols/config
- Adds `bits/cloexec.h` for generic Linux and arch variants (`alpha`, `hppa`, `sparc`).
- Replaces inline `__O_CLOEXEC` definition in `bits/fcntl-linux.h` with `#include <bits/cloexec.h>`.
- In `sys/mount.h`, removes `#include <fcntl.h>`, conditionally injects `O_CLOEXEC` from `__O_CLOEXEC`.
- Adds compile-time check in `io/fcntl.c`:
  - `#ifndef __O_CLOEXEC` -> `#error`.
- Extends `sysdep_headers` list in Linux `Makefile`.

## Dependencies
- glibc Linux sysdeps hierarchy and per-arch constant values.
- build/test side effects in `tst-mount.c` now explicitly including `<fcntl.h>` for `AT_*` constants.

## Integration role
- Reduces namespace pollution and kernel-header conflicts from indirect `fcntl` inclusion.
- Creates cleaner layering between mount and file-control interfaces.

## Risks
- Incorrect per-arch `__O_CLOEXEC` constants would cause runtime/ABI issues.
- Header inclusion order assumptions in downstream code may surface latent bugs.

## Study notes
- Marked as `[PATCH 1/2]`, with review/test sign-offs from core glibc maintainers.
