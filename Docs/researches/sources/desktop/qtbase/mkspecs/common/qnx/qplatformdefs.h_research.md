# Research: sources/desktop/qtbase/mkspecs/common/qnx/qplatformdefs.h

Source group: `group-013741-2b27da95463f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/common/qnx/qplatformdefs.h`

### Purpose
Provides QNX-specific platform definitions for Qt’s low-level POSIX abstraction layer, then layers on the shared POSIX defaults via `../posix/qplatformdefs.h`.

### Important symbols / configuration
- `Q_QNX_PLATFORMDEFS_H`: include guard.
- `QT_USE_XOPEN_LFS_EXTENSIONS`: enables large-file/XOPEN-related behavior expected by Qt’s POSIX layer.
- `QT_NO_READDIR64` (conditional): set when `__EXT_QNX__READDIR64_R` is absent, signaling no `readdir64` support path.
- `QT_SNPRINTF` / `QT_VSNPRINTF`: aliases to global `::snprintf` / `::vsnprintf`.
- `inline int getpagesize()`: QNX compatibility shim using `::sysconf(_SC_PAGESIZE)` because QNX6 lacks `getpagesize()`.

### Dependencies
- Qt base config: `qglobal.h`.
- POSIX/QNX system headers: threading, fs, IPC/time/socket/process/network headers.
- Explicit use of `<sys/mman.h>` instead of System V shared memory header (`<sys/shm.h>`) due to QNX limitation (documented in comments).
- Inherits additional platform typedefs/macros from `../posix/qplatformdefs.h`.

### Integration role
Acts as the QNX mkspec bridge between Qt core code and OS capabilities:
- Normalizes missing libc APIs (`getpagesize`).
- Advertises feature availability (`QT_NO_READDIR64`).
- Ensures downstream Qt code compiles against QNX with the same macro contracts used across other Unix-like targets.

### Risks / caveats
- Feature-detection is macro-based at compile time; incorrect toolchain macros (e.g., `__EXT_QNX__READDIR64_R`) can route Qt into wrong code paths.
- Local `getpagesize()` shim could conflict if future QNX headers/libc add a declaration with differing linkage/signature.
- Reliance on POSIX shared-memory APIs (`mmap` family) means code expecting SysV shm interfaces may need adaptation.

### Study notes
- Cross-read with `mkspecs/common/posix/qplatformdefs.h` to see what is inherited vs overridden here.
- Track where `QT_NO_READDIR64` gates behavior in QtCore I/O directory handling.
- Confirm how QNX toolchains define `__EXT_QNX__READDIR64_R` across versions to understand portability boundaries.

