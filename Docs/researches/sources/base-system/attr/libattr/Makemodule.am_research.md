# Research: sources/base-system/attr/libattr/Makemodule.am

## Purpose
Automake fragment that defines how `libattr.la` is built, versioned, and linked in the broader attr project.

## Important symbols/config
- `lib_LTLIBRARIES += libattr.la`: exports `libattr` as an installed libtool library.
- Libtool version triplet:
  - `LT_CURRENT = 2`
  - `LT_AGE = 1`
  - `LTVERSION = $(LT_CURRENT):$(LT_REVISION):$(LT_AGE)`
- `libattr_la_LIBADD = $(LTLIBINTL)`: links gettext runtime for translated diagnostics.
- `libattr_la_DEPENDENCIES = exports` and linker script usage:
  - `-Wl,--version-script,$(top_srcdir)/exports`
- `libattr_la_CFLAGS = -include libattr/libattr.h`: forcibly includes feature macro header for all compilation units.
- Source set includes:
  - always: `attr_copy_*`, `libattr.c`, `libattr.h`
  - Linux-only (`if OS_LINUX`): `syscalls.c`

## Dependencies
- GNU autotools/libtool conventions (`.am` variables, `-version-info`).
- Project `exports` symbol version script.
- gettext/libintl via `$(LTLIBINTL)`.

## Integration role
This file is the build-time integration point that ensures:
- consistent ABI/version metadata for package managers and runtime linkers,
- symbol visibility/versioning policy via linker script,
- conditional inclusion of backward-compat syscall shims on Linux.

## Risks
- Mismanaged `LT_*` values can break ABI compatibility expectations.
- Missing/incorrect `exports` script can expose unintended symbols.
- Forced include (`-include libattr/libattr.h`) creates hidden coupling: removing required macro definitions there can silently alter compiled behavior.

## Study notes
- If upgrading ABI, inspect `exports` and this version triplet together.
- Linux portability concerns are split: runtime xattr API in `libattr.c`, compat wrappers in `syscalls.c`.
