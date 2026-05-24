# Research: sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7108-g++/qplatformdefs.h

Source group: `group-013784-c2f30253f4a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7108-g++/qmake.conf`

### Purpose
Device mkspec for cross-building Qt (and qmake projects) targeting STMicro ST7108 (SH4) Linux with a `sh4-linux-*` GCC toolchain.

### Important symbols/configuration
- `MAKEFILE_GENERATOR = UNIX`: uses Unix makefile generation path.
- `CONFIG += incremental` and `QMAKE_INCREMENTAL_STYLE = sublib`: enables incremental/sub-library style builds.
- Includes common base specs:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- `load(device_config)` + `qtConfSanitizeMkspec` calling `deviceSanityCheckCompiler()`: enforces compiler sanity checks during configure/spec sanitation.
- Toolchain commands are all derived from `CROSS_COMPILE` prefix:
  - `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP`
- Graphics/platform defaults:
  - `QMAKE_LIBS_EGL += -lMali` (links Mali EGL stack)
  - `QT_QPA_DEFAULT_PLATFORM = eglfs` (defaults Qt QPA backend to fullscreen EGLFS)
- `load(qt_config)` finalizes config loading.

### Dependencies
- Requires valid `CROSS_COMPILE` environment/prefix.
- Depends on Qt mkspec shared config files and qmake feature loaders (`device_config`, `qt_config`).
- Runtime/build linkage expectation for Mali EGL library (`-lMali`).

### Integration role
Acts as the device-specific override layer on top of shared Linux/GCC mkspec defaults, selecting compiler tools and platform behavior for ST7108 hardware deployments.

### Risks
- Missing/incorrect `CROSS_COMPILE` causes tool resolution failures.
- Hardcoded `-lMali` may fail on non-Mali or differently packaged targets.
- `eglfs` default can be wrong for windowed/X11/Wayland setups.
- `nm -P` output format assumptions may affect tooling that parses symbol output.

### Study notes
Trace how this mkspec is selected during Qt configure/qmake invocation; confirm where `CROSS_COMPILE` is exported in build scripts/toolchain files and whether alternate QPA backends are expected in downstream products.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-sh4-stmicro-ST7108-g++/qplatformdefs.h`

### Purpose
Device mkspec platform-definitions header that reuses generic Linux g++ platform defs.

### Important symbols/configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Direct dependency on shared `linux-g++` `qplatformdefs.h` for low-level platform/compiler macros and POSIX mappings.

### Integration role
Keeps this device spec lightweight by inheriting standard Linux/G++ platform definitions rather than redefining them locally.

### Risks
- Any behavioral mismatch must be handled elsewhere (since no local overrides exist).
- Upstream changes in shared `linux-g++/qplatformdefs.h` propagate directly to this device spec.

### Study notes
If platform-specific syscall/type quirks appear for ST7108, this file is an expected extension point for local overrides (currently unused).

