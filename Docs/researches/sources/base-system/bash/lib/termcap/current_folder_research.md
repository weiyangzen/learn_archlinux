# Folder Research: sources/base-system/bash/lib/termcap

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/lib/termcap/Makefile.in`

- Status: `OK`
- Autoconf template makefile for building Bash's in-tree termcap replacement as a static archive (`libtermcap.a`).
- - Autoconf-substituted build variables: `@CC@`, `@AR@`, `@RANLIB@`, `@CFLAGS@`, `@CPPFLAGS@`, `@DEFS@`, `@libdir@`, `@top_srcdir@`, `@BUILD_DIR@`.

### `sources/base-system/bash/lib/termcap/ltcap.h`

- Status: `OK`
- Internal termcap header with small portability and configuration shims used by the local termcap sources.
- - Include guard: `_LTCAP_H_`.

### `sources/base-system/bash/lib/termcap/termcap.c`

- Status: `OK`
- Core implementation of GNU-compatible termcap lookup/output routines: terminal entry loading, capability parsing, and padded output.
- - Public-style exported functions/macros in this file:

### `sources/base-system/bash/lib/termcap/termcap.h`

- Status: `OK`
- Public declaration header for the termcap compatibility API exposed by Bash’s bundled termcap library.
- - API declarations:

### `sources/base-system/bash/lib/termcap/tparam.c`

- Status: `OK`
- Expands parameterized termcap control strings (`%` sequences) into concrete escape sequences; also implements `tgoto` cursor-motion expansion.
- - Exported entry points:

### `sources/base-system/bash/lib/termcap/version.c`

- Status: `OK`
- Carries static version-identification text for the termcap library (`GNU termcap 1.3`) intended for binary/source provenance.
- - `static char *termcap_version_string = "\n$Version: GNU termcap 1.3 $\n";`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
