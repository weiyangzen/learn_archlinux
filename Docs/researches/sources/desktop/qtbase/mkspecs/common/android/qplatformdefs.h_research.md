# Research: sources/desktop/qtbase/mkspecs/common/android/qplatformdefs.h

Source group: `group-013735-5568ae95aa95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/common/android/qplatformdefs.h`

### Purpose
Android-specific Qt mkspec platform abstraction header that maps Qt’s internal portable file/process/socket/signal macros (`QT_*`) to POSIX/libc APIs and constants. It standardizes low-level C runtime usage for QtBase code compiled under this mkspec.

### Important symbols / configuration
- Includes Qt core config anchor: `#include "qglobal.h"`.
- Feature macro handling:
  - Defines `_GNU_SOURCE` if missing.
  - Uses `_XOPEN_SOURCE` to gate `QT_SNPRINTF` / `QT_VSNPRINTF`.
- File/stat mappings:
  - `QT_STATBUF`, `QT_STAT`, `QT_LSTAT`, `QT_OPEN`, `QT_LSEEK`, etc.
  - File mode constants: `QT_STAT_REG`, `QT_STAT_DIR`, `QT_STAT_LNK`, `QT_STAT_MASK`.
- stdio/memory mappings:
  - `QT_FOPEN`, `QT_FSEEK`, `QT_FTELL`, `QT_FGETPOS`, `QT_FSETPOS`, `QT_MMAP`.
  - Type aliases: `QT_FPOS_T`, `QT_OFF_T` (`long` here).
- FD/process/fs helpers:
  - `QT_CLOSE`, `QT_READ`, `QT_WRITE`, `QT_ACCESS`, `QT_GETCWD`, `QT_CHDIR`, `QT_MKDIR`, `QT_RMDIR`.
- Open flags abstraction:
  - `QT_OPEN_*` maps to `O_*` constants, including `QT_OPEN_LARGEFILE`.
- Directory iteration abstraction:
  - `QT_DIR`, `QT_OPENDIR`, `QT_CLOSEDIR`.
  - `QT_DIRENT` / `QT_READDIR` switch between `dirent64/readdir64` and `dirent/readdir` based on `QT_LARGEFILE_SUPPORT`, `QT_USE_XOPEN_LFS_EXTENSIONS`, `QT_NO_READDIR64`.
- Signal/socket types:
  - `QT_SIGNAL_RETTYPE`, `QT_SIGNAL_ARGS`, `QT_SIGNAL_IGNORE`.
  - `QT_SOCKLEN_T`.

### Dependencies
- POSIX/glibc headers: `unistd.h`, `features.h`, `pthread.h`, `dirent.h`, `fcntl.h`, `signal.h`, `dlfcn.h`, multiple `sys/*`.
- Relies on compile-time Qt feature macros from `qglobal.h` and toolchain-defined macros like `_XOPEN_SOURCE`.

### Integration role
Serves as a portability contract between Qt core code and Android libc/toolchain behavior. Other Qt sources can use stable `QT_*` macros instead of platform-specific names and conditional code.

### Risks / quirks
- `_GNU_SOURCE` is defined **after** many system includes; in strict environments this may be too late to affect exposed declarations.
- `QT_OFF_T` is hardcoded to `long`, which can be ABI-width sensitive (not always identical to `off_t` expectations).
- `QT_SOCKET_CONNECT` / `QT_SOCKET_BIND` are defined twice (same value), harmless but indicates maintenance noise.
- `QT_OPEN_LARGEFILE` assumes `O_LARGEFILE` availability; portability depends on libc/kernel headers.

### Study notes
- Compare with other Qt mkspec `qplatformdefs.h` files (Linux, BSD, etc.) to understand what Android overrides vs inherits.
- Trace where `QT_DIRENT`/`QT_READDIR` are consumed to verify large-file directory behavior expectations.
- Validate whether modern Android/Bionic builds still need the historical `_GNU_SOURCE` and X/Open guards as currently ordered.

