# Folder Research: sources/base-system/bash/CWRU/misc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/CWRU/misc/bison`

- Status: `OK`
- Tiny compatibility wrapper script that emulates `bison` by delegating directly to system `yacc`.
- - Shebang: `#!/bin/sh`.

### `sources/base-system/bash/CWRU/misc/errlist.c`

- Status: `OK`
- Diagnostic helper program to print error-number to message mappings using `strerror(3)`.
- - `main(c, v)`: K&R-style declaration.

### `sources/base-system/bash/CWRU/misc/hpux10-dlfcn.h`

- Status: `OK`
- Compatibility shim that maps `dlopen`-style APIs to HP-UX 10 `shl_*` APIs so code written for `dlfcn.h` can build/run on older HP-UX.
- - Include guard: `__HPUX10_DLFCN_H__`.

### `sources/base-system/bash/CWRU/misc/open-files.c`

- Status: `OK`
- Simple process-introspection utility that reports which file descriptors are currently open.
- - `main()` loops from `0` to `getdtablesize()-1`.

### `sources/base-system/bash/CWRU/misc/sigs.c`

- Status: `OK`
- Signal-disposition probe that prints which signals are currently ignored or custom-caught by the running process.
- - External table: `extern const char * const sys_siglist[];` for human-readable names.

### `sources/base-system/bash/CWRU/misc/sigstat.c`

- Status: `OK`
- Detailed signal-status reporter that prints whether a signal is blocked and whether its handler is default, ignored, or custom.
- - Global map: `static char *signames[NSIG];` filled by `init_signames()`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
