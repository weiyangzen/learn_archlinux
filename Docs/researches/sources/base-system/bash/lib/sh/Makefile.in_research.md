# Research: sources/base-system/bash/lib/sh/Makefile.in

## Purpose
Autoconf-templated build script for Bash `lib/sh` static library (`libsh.a`). It defines compile flags, source/object membership, archive rules, and a dense dependency map for portability modules.

## Important symbols/config
- Library target: `LIBRARY_NAME = libsh.a`.
- Major lists:
  - `CSOURCES`: full source roster for `lib/sh` portability/runtime helpers.
  - `OBJECTS`: compiled object set included in archive.
- Build wiring variables: `CC`, `AR`, `RANLIB`, `CFLAGS`, `CPPFLAGS`, `LOCAL_CFLAGS`, `DEFS`, include paths (`INCLUDES`), and `CCFLAGS` aggregation.
- Generated dependency hooks:
  - all objects depend on `${BUILD_DIR}/config.h`.
  - selected modules depend on `${BUILD_DIR}/pathnames.h` and many top-level headers.
- Object aliasing by shared implementations:
  - `fmtullong.o` and `fmtumax.o` derive from `fmtulong.c` include pattern.
  - `strtoll.o`, `strtoul.o`, `strtoull.o` derive from `strtol.c` include pattern.

## Dependencies
- Build-time generated files: `${BUILD_DIR}/config.h`, `${BUILD_DIR}/pathnames.h`.
- Shared include trees: top-level Bash headers (`shell.h`, `externs.h`, etc.) and `include/` portability headers (`posixstat.h`, `shmbchar.h`, `typemax.h`, etc.).

## Integration role
This file is the canonical compilation contract for `lib/sh` inside Bash source builds: it controls what compatibility shims are included and guarantees deterministic archive content for downstream link steps.

## Risks
- Manual duplication of dependency lines is high-maintenance and drift-prone.
- Source/object list divergence can silently omit modules from archive.
- Portability behavior changes can occur if autoconf substitutions differ between build hosts.

## Study notes
- `lib/sh` is intentionally broad: string, path, locale, network, time, tty, and random helpers.
- Reading `OBJECTS` vs `CSOURCES` quickly shows which modules are conditional (`@LIBOBJS@`) versus always included.
