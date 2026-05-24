# Research: sources/desktop/qtbase/mkspecs/common/aix/qplatformdefs.h

Source group: `group-013734-faa52b0f9a6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/common/aix/qplatformdefs.h`

### Purpose
Platform adaptation header for Qt on AIX. It normalizes low-level POSIX/system API types and function macros so higher Qt code can use consistent `QT_*` abstractions across AIX versions (4.1/4.2/4.3+) and large-file modes.

### Important symbols and configuration
- Includes `qglobal.h` first, then AIX/POSIX headers, then `../posix/qplatformdefs.h` for shared POSIX baseline.
- `QT_USE_XOPEN_LFS_EXTENSIONS` is defined before POSIX platform defs to enable large-file/XOPEN-related interfaces.
- `QT_SOCKLEN_T` is redefined by AIX version:
  - `_AIX43`: `socklen_t`
  - `_AIX42` / older: `size_t`
  - Oldest branch also overrides `QT_SOCKOPTLEN_T` to `int`
- If `QT_LARGEFILE_SUPPORT`:
  - remaps directory APIs to 64-bit variants:
  - `QT_DIR -> DIR64`, `QT_OPENDIR -> ::opendir64`, `QT_CLOSEDIR -> ::closedir64`
- If `_XOPEN_SOURCE >= 500`, maps:
  - `QT_SNPRINTF -> ::snprintf`
  - `QT_VSNPRINTF -> ::vsnprintf`
- Explicit `#undef QT_SOCKLEN_T` and conditional redefinitions indicate intentional override of defaults from shared POSIX header.

### Dependencies
- System headers: threading, files, sockets, IPC, shared memory, signals, dynamic loading, networking.
- AIX-specific compile-time macros: `_AIX43`, `_AIX42`, `_XOPEN_SOURCE`.
- Qt config macro: `QT_LARGEFILE_SUPPORT`.
- Depends on shared Qt POSIX platform definitions (`../posix/qplatformdefs.h`).

### Integration role
This file is part of Qt mkspecs platform layer. It bridges AIX ABI/API differences into Qt’s cross-platform macro contract, so core/file/network code can compile with predictable types and function names without scattering AIX conditionals.

### Risks / compatibility concerns
- Version-macro branch accuracy is critical; wrong `_AIX*` detection can produce ABI/type mismatches (notably socket length parameters).
- Large-file remapping assumes availability of `DIR64`/`opendir64`/`closedir64`; toolchain or libc variation could break builds.
- `_XOPEN_SOURCE` gating for `snprintf` may leave fallback behavior elsewhere if not defined high enough.
- Commented typedef workaround for `<sys/proc.h>` hints historical compiler/OS mismatch issues.

### Study notes
- Compare with neighboring platform headers (other Unix targets) to understand which `QT_*` macros are expected baseline vs AIX-specific overrides.
- Trace where `QT_SOCKLEN_T`, `QT_SOCKOPTLEN_T`, and `QT_DIR` are consumed in QtCore/QtNetwork to assess impact of incorrect mappings.
- Verify build-system path that defines `_AIX43`, `_XOPEN_SOURCE`, and `QT_LARGEFILE_SUPPORT` for this mkspec.

