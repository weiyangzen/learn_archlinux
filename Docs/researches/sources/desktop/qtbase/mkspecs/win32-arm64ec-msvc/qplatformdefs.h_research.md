# Research: sources/desktop/qtbase/mkspecs/win32-arm64ec-msvc/qplatformdefs.h

Source group: `group-013859-e1b8dbc4accf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/win32-arm64ec-msvc/qmake.conf`

**Purpose**
- Defines the Qt `qmake` mkspec for building on Windows with MSVC targeting **ARM64EC** (hybrid ARM64/x64-compatible ABI scenario).

**Important symbols / configuration**
- `include(../common/msvc-desktop.conf)`: inherits baseline desktop MSVC toolchain behavior.
- `WINSDK_VER = 10.0`: pins Windows SDK major version family.
- `VCPROJ_ARCH = ARM64EC`: sets Visual Studio project architecture target.
- `DEFINES += WIN64` and `QMAKE_COMPILER_DEFINES += _WIN64`: forces 64-bit Windows compile-time macros.
- `QMAKE_CFLAGS += /arm64EC`: enables ARM64EC code generation for C.
- `QMAKE_CXXFLAGS += /arm64EC /d2arm64ECMarkAllFuncsPatchable`: same for C++, plus MSVC internal/advanced patchability marking flag.
- `load(qt_config)`: pulls Qt feature/config resolution after toolchain flags are set.

**Dependencies**
- Depends directly on shared spec: `../common/msvc-desktop.conf`.
- Depends on qmake feature loading via `qt_config`.
- Implicit dependency on MSVC compiler support for `/arm64EC` and `/d2arm64ECMarkAllFuncsPatchable`.

**Integration role**
- Acts as the architecture-specific override layer in Qt’s mkspec system.
- Ensures generated projects and compile invocations consistently target ARM64EC while retaining standard MSVC desktop defaults.

**Risks / caveats**
- `/d2...` options are typically less stable/internal; compatibility may vary by MSVC version.
- Hardcoded SDK version family (`10.0`) may hide finer-grained SDK/toolset mismatches.
- Defining `_WIN64`/`WIN64` universally is correct for 64-bit targets, but cross-spec reuse must avoid accidental carryover.

**Study notes**
- Compare against neighboring specs (e.g., `win32-arm64-msvc`, `win32-msvc`) to isolate ARM64EC-only deltas.
- Verify where `VCPROJ_ARCH` is consumed in qmake generators for `.vcxproj` output.


## `sources/desktop/qtbase/mkspecs/win32-arm64ec-msvc/qplatformdefs.h`

**Purpose**
- Reuses platform-level macro/type/file-operation definitions from the standard MSVC Windows spec for the ARM64EC variant.

**Important symbols / configuration**
- Single include: `#include "../win32-msvc/qplatformdefs.h"`.

**Dependencies**
- Fully depends on `win32-msvc/qplatformdefs.h` for actual definitions.
- No ARM64EC-specific overrides in this file itself.

**Integration role**
- Keeps ARM64EC mkspec aligned with mainstream Windows/MSVC platform definitions, minimizing duplication.
- Signals that platform ABI differences are handled primarily in build flags (`qmake.conf`), not in low-level Qt platform defs here.

**Risks / caveats**
- If ARM64EC eventually needs distinct platform macros/behavior, this passthrough file could become insufficient.
- Changes in upstream `win32-msvc/qplatformdefs.h` automatically affect ARM64EC builds.

**Study notes**
- Trace `win32-msvc/qplatformdefs.h` to understand effective CRT/POSIX mapping and file API behavior.
- Watch for future divergence points where ARM64EC may require conditional definitions.

