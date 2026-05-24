# Research: sources/desktop/qtbase/mkspecs/common/vxworks/qplatformdefs.h

Source group: `group-013745-f6b47f94b7c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/common/vxworks/qplatformdefs.h`

### Purpose
Platform-adaptation header for Qt on VxWorks. It normalizes missing/quirky libc/OS macros and routes Qt’s low-level platform definitions through the shared POSIX layer while overriding VxWorks-specific edge cases.

### Important Symbols / Configuration
- Include guard: `Q_VXWORKS_PLATFORMDEFS_H`.
- Includes Qt core base: `qglobal.h`.
- Pulls system headers: `unistd.h`, `fcntl.h`, `sys/time.h`, `dirent.h`, `pthread.h`.
- Backfills socket test macro:
  - Defines `S_ISSOCK(m)` if absent, using `S_IFSOCK`/`S_IFMT` when available, else `0`.
- Includes shared POSIX platform defs:
  - `../common/posix/qplatformdefs.h`.
- Large-file open behavior override:
  - `#undef QT_OPEN_LARGEFILE`
  - `#define O_LARGEFILE 0`
  - `#define QT_OPEN_LARGEFILE O_LARGEFILE`
- Qt syscall/macro bindings:
  - `QT_MMAP -> ::mmap`
  - `QT_SNPRINTF -> ::snprintf`
  - `QT_VSNPRINTF -> ::vsnprintf`
- Defines sticky-bit macro if needed:
  - `S_ISVTX 01000`
- Undefines problematic VxWorks macros:
  - `READ`, `WRITE` (to avoid clashes with `moc`/`Q_PROPERTY` tokens).
- Backfills `utimensat` constants when hidden by POSIX feature-level gating:
  - `UTIME_NOW`, `UTIME_OMIT`.

### Dependencies
- Directly depends on Qt global config (`qglobal.h`) and POSIX baseline Qt platform defs.
- Depends on VxWorks/POSIX libc header behavior and macro exposure policies.

### Integration Role
- Sits in Qt mkspecs platform layer for VxWorks builds.
- Acts as a compatibility shim between VxWorks headers and Qt’s expected POSIX-like compile-time contract.
- Prevents build/tooling breakages (notably MOC token conflicts and missing macros due to feature-test macros).

### Risks
- Macro-level overrides are global within translation units including this header; potential for subtle conflicts if other code expects original `READ/WRITE` macros.
- `O_LARGEFILE` forced to `0` assumes VxWorks semantics make this safe; portability assumptions must stay aligned with toolchain/runtime behavior.
- Local definitions (`UTIME_*`, `S_ISVTX`) can drift from upstream libc definitions if VxWorks changes.

### Study Notes
- This file is mainly defensive preprocessor engineering.
- Key theme: avoid setting `_POSIX_C_SOURCE` high enough to expose one API if that would hide others; instead, selectively backfill needed constants.
- Understanding this header helps explain why Qt-on-VxWorks builds can differ from other POSIX targets even when sharing `common/posix/qplatformdefs.h`.

