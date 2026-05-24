# Research: sources/desktop/qtbase/mkspecs/common/integrity/qplatformdefs.h

Source group: `group-013738-aff4e6f6ed46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/common/integrity/qplatformdefs.h`

**Purpose**
- INTEGRITY OS-specific Qt platform definitions layer for `qtbase` mkspecs.
- Bridges missing/non-portable POSIX APIs so shared Qt POSIX code can compile on INTEGRITY.

**Important symbols / configuration**
- Includes core Qt config via `#include "qglobal.h"`.
- Sets formatting macros:
  - `QT_SNPRINTF -> ::snprintf`
  - `QT_VSNPRINTF -> ::vsnprintf`
- Provides compatibility shims:
  - `inline int getpagesize()` via `sysconf(_SC_PAGESIZE)` (INTEGRITY lacks `getpagesize()`).
  - `inline uid_t geteuid()` and `inline uid_t getuid()` both return `0` (avoids relying on multi-process POSIX user APIs).
- Includes base POSIX platform defs then overrides:
  - `#undef QT_OPEN_LARGEFILE` + `#define QT_OPEN_LARGEFILE 0`
  - `#define PATH_MAX 1024`
- Explicitly avoids System V shared memory headers; relies on POSIX `mmap` path (`<sys/mman.h>`).

**Dependencies**
- System headers: pthread, dirent, fcntl, signal, select, ioctl, time, mman, socket, stat, wait, inet.
- Network byte-order support via `<arpa/inet.h>`.
- Inherits behavior from `../posix/qplatformdefs.h` and then patches INTEGRITY-specific deltas.

**Integration role**
- Acts as a platform adapter in Qt’s build/runtime portability layer.
- Ensures Qt code expecting common Unix-like APIs compiles against INTEGRITY’s subset/specific semantics.
- The post-include overrides indicate “start from POSIX defaults, then constrain for INTEGRITY”.

**Risks / caveats**
- `getuid()/geteuid()` hardcoded to `0` can mask privilege/identity assumptions in higher-level code.
- Fixed `PATH_MAX 1024` may diverge from real limits or runtime behavior.
- Disabling `QT_OPEN_LARGEFILE` may affect handling of large files on this target.
- Inline function shims may conflict if libc later provides differing signatures/behavior.

**Study notes**
- Compare with neighboring mkspec platformdefs to isolate INTEGRITY-only portability decisions.
- Trace usages of `getuid/geteuid`, `QT_OPEN_LARGEFILE`, and `PATH_MAX` in qtbase to assess practical impact.
- Verify whether modern INTEGRITY toolchains now provide any APIs currently shimmed here.

