# Research: sources/desktop/qtbase/mkspecs/win32-arm64-msvc/qplatformdefs.h

Source group: `group-013858-50953ab899ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/win32-arm64-msvc/qmake.conf`

**Purpose**
Defines the qmake mkspec for building Qt/Desktop targets on Windows ARM64 with MSVC.

**Important symbols / configuration**
- `include(../common/msvc-desktop.conf)`: inherits shared MSVC desktop defaults.
- `WINSDK_VER = 10.0`: pins Windows SDK major line used by this spec.
- `VCPROJ_ARCH = ARM64`: sets generated Visual Studio project architecture.
- `DEFINES += WIN64` and `QMAKE_COMPILER_DEFINES += _WIN64`: enforces 64-bit Windows compile-time macros.
- `load(qt_config)`: imports Qt feature/config resolution into this spec.

**Dependencies**
- Depends on `../common/msvc-desktop.conf` for baseline toolchain flags/settings.
- Depends on qmake’s `qt_config` feature loader.

**Integration role**
Acts as the architecture-specific layer in Qt’s mkspec stack: common MSVC desktop config + ARM64 overrides/macros so generated build files target Windows-on-ARM correctly.

**Risks / gotchas**
- `WINSDK_VER` broad value (`10.0`) may still rely on environment-installed exact SDK; mismatch can surface later in toolchain resolution.
- Reusing `WIN64/_WIN64` for ARM64 is intentional in Windows ecosystem, but code assuming x86_64 from those macros can misbehave.
- Any missing ARM64-specific flags must be supplied by inherited config; this file is intentionally thin.

**Study notes**
- For behavior changes, inspect `../common/msvc-desktop.conf` first; this file mainly declares architecture identity and macro surface.
- `VCPROJ_ARCH` is key when diagnosing wrong-platform `.vcxproj` generation.

---

## `sources/desktop/qtbase/mkspecs/win32-arm64-msvc/qplatformdefs.h`

**Purpose**
Provides platform definitions for this mkspec by delegating entirely to the existing MSVC Win32 platform-def header.

**Important symbols / configuration**
- Single include: `#include "../win32-msvc/qplatformdefs.h"`.

**Dependencies**
- Fully dependent on `win32-msvc/qplatformdefs.h` for low-level platform/compiler POSIX-compat mappings and CRT-related defs.

**Integration role**
Avoids duplication: ARM64 MSVC variant reuses the canonical MSVC Windows platform-def layer unchanged.

**Risks / gotchas**
- ARM64-specific platform-def differences cannot exist here unless added upstream in shared header or this file is expanded later.
- Any regression in `win32-msvc/qplatformdefs.h` directly impacts ARM64 spec.

**Study notes**
- Treat this as an alias shim; real semantics live in the referenced shared header.
- If ARM64 runtime/ABI edge cases appear, verify whether shared win32-msvc defs are architecture-neutral enough.

