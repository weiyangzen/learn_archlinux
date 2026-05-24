# Research: sources/desktop/qtbase/mkspecs/common/posix/qplatformdefs.h

Source group: `group-013740-a7cba30f718a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/common/posix/qplatformdefs.h`

**Purpose**
- Defines POSIX-specific Qt platform abstraction macros for low-level file, directory, socket, and signal APIs.
- Normalizes type/function names behind `QT_*` macros so Qt code can compile across POSIX targets with/without large-file extensions.

**Important symbols / configuration gates**
- Large-file branch:
  - Enabled when both `QT_USE_XOPEN_LFS_EXTENSIONS` and `QT_LARGEFILE_SUPPORT` are defined.
  - Switches to 64-bit APIs/types: `stat64`, `open64`, `lseek64`, `fopen64`, `mmap64`, `dirent64`/`readdir64` (unless `QT_NO_READDIR64`).
- Non-large-file branch:
  - Includes `../c89/qplatformdefs.h`, then maps to regular POSIX APIs (`stat`, `open`, `lseek`, `mmap`, etc.).
  - Optional `fseeko/ftello` override when `!QT_USE_XOPEN_LFS_EXTENSIONS && !QT_NO_USE_FSEEKO`.
- Common macro families:
  - File metadata/types: `QT_STATBUF`, `QT_STAT_*`, `QT_STAT_MASK`.
  - File ops: `QT_OPEN`, `QT_CLOSE`, `QT_READ`, `QT_WRITE`, `QT_FSTAT`, `QT_FTRUNCATE`.
  - Path/dir ops: `QT_ACCESS`, `QT_GETCWD`, `QT_CHDIR`, `QT_MKDIR`, `QT_OPENDIR`, `QT_READDIR`.
  - Open flags: `QT_OPEN_*` (`O_RDONLY`, `O_LARGEFILE`, etc.).
  - Socket/signal: `QT_SOCKLEN_T`, `QT_SOCKET_CONNECT`, `QT_SIGNAL_*`.

**Dependencies**
- System headers: `<signal.h>`, `<sys/types.h>`, `<sys/stat.h>`, optional `<sys/socket.h>`.
- Expects POSIX constants/types/functions (`O_*`, `DIR`, `dirent`, `socklen_t`, `SIG_IGN`, etc.).
- Build-time feature macros provided by Qt mkspec/toolchain config.

**Integration role**
- Core compatibility layer in Qt’s mkspecs: higher Qt code calls `QT_*` macros instead of raw libc symbols.
- Lets the same source adapt to platform/toolchain differences (especially LFS behavior) without scattering `#ifdef`s.

**Risks / edge cases**
- Macro-driven ABI/API selection can mismatch if compile flags differ across modules (e.g., one side with LFS, one without).
- Legacy `*64` APIs may be unavailable or discouraged on some modern libc/toolchains.
- `QT_OPEN_LARGEFILE` always maps to `O_LARGEFILE`; portability depends on target defining it.
- Conditional socket include (`QT_NO_SOCKET_H`) can break dependent code if socket macros are still expected.

**Study notes**
- Treat this as a contract header: when debugging file-size/seek bugs, first verify the LFS gate macros in build config.
- Track where `QT_NO_READDIR64`, `QT_NO_USE_FSEEKO`, and `QT_NO_SOCKET_H` are set to understand runtime behavior.

