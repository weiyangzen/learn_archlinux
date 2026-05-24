# Research: sources/desktop/qtbase/mkspecs/linux-icc-k1om/qplatformdefs.h

Source group: `group-013822-4f0ea10b24a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/linux-icc-k1om/qmake.conf`

### Purpose
Defines a Qt `mkspec` variant for building with Intel compilers targeting Intel MIC/x100 (`k1om`) by extending the existing `linux-icc` spec.

### Important symbols / configuration
- `include(../linux-icc/qmake.conf)`
  - Inherits baseline Linux+ICC toolchain behavior.
- `QMAKE_CC = icc -mmic`
- `QMAKE_CXX = icpc -mmic`
  - Forces C/C++ compilation for MIC target via `-mmic`.
- `QMAKE_CFLAGS_WARN_ON += -wd10364,1786`
  - Adds Intel warning disables (numeric warning IDs).
- `QMAKE_CXXFLAGS_WARN_ON = $$QMAKE_CFLAGS_WARN_ON`
  - Aligns C++ warning-on flags with C flags.
- `QMAKE_LFLAGS += -mmic`
  - Ensures link stage targets MIC too.
- `QMAKE_LFLAGS_APP =`
  - Clears app-specific extra linker flags from inherited defaults.
- `QMAKE_AR = xiar crs`
  - Uses Intel archiver for static libraries.

### Dependencies
- Direct dependency on `../linux-icc/qmake.conf`.
- Requires Intel toolchain binaries (`icc`, `icpc`, `xiar`) in build environment.
- Assumes toolchain supports `-mmic`.

### Integration role
Acts as a specialization layer in Qt’s mkspec system: reuse generic Intel Linux behavior, then override compiler/linker/archive commands for MIC coprocessor builds.

### Risks
- Strongly hardware/toolchain-specific (`-mmic`); likely unusable on non-MIC setups.
- Warning suppression may hide actionable diagnostics.
- Emptying `QMAKE_LFLAGS_APP` could drop needed inherited app link options if assumptions change upstream.

### Study notes
- Compare with `mkspecs/linux-icc/qmake.conf` to see exactly what is inherited vs overridden.
- Verify whether `-mmic` and `xiar` remain supported in the target Intel compiler version used by the repo/toolchain.

---

## FILE: `sources/desktop/qtbase/mkspecs/linux-icc-k1om/qplatformdefs.h`

### Purpose
Provides platform definitions for this mkspec by reusing the `linux-icc` platform defs unchanged.

### Important symbols / configuration
- Single include:
  - `#include "../linux-icc/qplatformdefs.h"`

### Dependencies
- Fully depends on `../linux-icc/qplatformdefs.h` for platform macro/types behavior.

### Integration role
Keeps `linux-icc-k1om` aligned with `linux-icc` low-level platform definitions while `qmake.conf` handles toolchain-target specialization.

### Risks
- Any upstream change in `linux-icc/qplatformdefs.h` automatically propagates here (good for consistency, but may introduce unintended behavior changes for MIC variant).

### Study notes
- No local platform overrides exist; all behavioral differences for this mkspec are driven by `qmake.conf` toolchain flags.

