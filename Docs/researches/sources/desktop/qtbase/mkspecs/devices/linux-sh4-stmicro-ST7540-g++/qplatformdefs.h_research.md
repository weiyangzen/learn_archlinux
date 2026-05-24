# Research: sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7540-g++/qplatformdefs.h

Source group: `group-013785-d73249930b73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7540-g++/qmake.conf`

### Purpose
Device mkspec for cross-compiling Qt (qmake builds) to **STMicro ST7540 (sh4)** Linux target using a `sh4-linux-g++`-style toolchain.

### Important symbols / configuration
- `MAKEFILE_GENERATOR = UNIX`, `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
  - Enables Unix Makefile generation with incremental/sub-library build behavior.
- Includes common baselines:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- `load(device_config)` and:
  - `defineTest(qtConfSanitizeMkspec) { deviceSanityCheckCompiler() }`
  - Adds device-level compiler sanity validation in configure flow.
- Toolchain binding via `CROSS_COMPILE` prefix:
  - `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP`
- Graphics stack paths:
  - `QMAKE_INCDIR_EGL += $$[QT_SYSROOT]/root/modules/include/`
  - `QMAKE_LIBDIR_EGL += $$[QT_SYSROOT]/root/modules/`
- EGL/OpenGL ES2 libs:
  - `QMAKE_LIBS_EGL += -lMali -ldirectfb -lfusion -ldirect`
  - ES2 inherits EGL include/lib dirs and libs.
- Runtime default platform:
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
- Ends with `load(qt_config)`.

### Dependencies
- qmake feature files loaded via `include(...)` and `load(...)`.
- Environment/config vars: `CROSS_COMPILE`, `QT_SYSROOT`.
- Target GPU/display userspace: Mali EGL implementation + DirectFB stack (`directfb`, `fusion`, `direct`).

### Integration role
Acts as the device-specific glue between Qt’s generic Linux/gcc mkspecs and ST7540 hardware/software stack, especially for graphics linkage and default QPA backend (`eglfs`).

### Risks
- Hardcoded sysroot subpaths (`/root/modules/...`) can break if BSP layout differs.
- Strong coupling to DirectFB-based EGL; unsuitable if target image moves to different windowing/graphics stack.
- `CROSS_COMPILE` must be correctly set; otherwise all compiler/binutils resolution fails.
- Defaulting to `eglfs` may conflict with deployments expecting another QPA plugin.

### Study notes
- Compare with sibling device mkspecs to see how other SoCs wire EGL/GLES libs.
- Trace `deviceSanityCheckCompiler()` in `device_config` features to understand expected toolchain validation behavior.
- Verify where `QT_SYSROOT` is established in the larger build pipeline.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7540-g++/qplatformdefs.h`

### Purpose
Minimal device override that reuses standard Linux g++ platform definitions.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Depends entirely on shared `linux-g++` platform defs for low-level POSIX/compiler/platform macros and type/system-call mapping behavior used by QtCore internals.

### Integration role
Signals that this device mkspec does **not** need custom platform C/C++ defs beyond generic Linux g++ behavior; keeps maintenance low and aligned with upstream defaults.

### Risks
- If ST7540 needs ABI/syscall/header quirks, this passthrough file will not address them.
- Changes in upstream `linux-g++/qplatformdefs.h` propagate directly here.

### Study notes
- If porting issues appear at compile/runtime syscall boundary, this is a key place to introduce targeted overrides (instead of broad mkspec changes).

