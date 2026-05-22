# Research: sources/base-system/bash/lib/termcap/Makefile.in

## Purpose
Autoconf template makefile for building Bash's in-tree termcap replacement as a static archive (`libtermcap.a`).

## Important Symbols / Config
- Autoconf-substituted build variables: `@CC@`, `@AR@`, `@RANLIB@`, `@CFLAGS@`, `@CPPFLAGS@`, `@DEFS@`, `@libdir@`, `@top_srcdir@`, `@BUILD_DIR@`.
- Source/object sets:
  - `SOURCES = termcap.c tparam.c`
  - `OBJECTS = termcap.o tparam.o`
- Include path aggregation via `INCLUDES` and `CCFLAGS`.
- Install artifact rule: `$(DESTDIR)$(libdir)/libtermcap.a`.
- Cleanup rules remove generated objects/libs and regenerated `Makefile` on `distclean`.

## Dependencies
- Depends on `$(BUILD_DIR)/config.h` for `termcap.o`, `tparam.o`, and `version.o` dependency tracking.
- Uses standard toolchain utilities: compiler, archiver, ranlib, install tools.

## Integration Role
Acts as the local build unit for a fallback termcap implementation consumed by Bash when a compatible system termcap is unavailable or not selected.

## Risks
- `version.o` is dependency-tracked but not part of `OBJECTS`; version marker may not be archived.
- Produces only a static archive; no shared object or PIC handling here.
- `install:` target is empty; install path relies on explicit artifact rule invocation by higher-level build logic.

## Study Notes
- Conditional ranlib invocation (`-test -n "$(RANLIB)"`) keeps build portable across platforms where ranlib is unnecessary.
- `.c.o` rule intentionally avoids machine-specific flags hardcoding.
