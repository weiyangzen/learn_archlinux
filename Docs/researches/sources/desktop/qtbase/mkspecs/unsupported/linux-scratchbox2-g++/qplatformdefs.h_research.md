# Research: sources/desktop/qtbase/mkspecs/unsupported/linux-scratchbox2-g++/qplatformdefs.h

Source group: `group-013847-2d6f60b86589`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/linux-scratchbox2-g++/qmake.conf`

### Purpose
Defines a Qt `mkspec` for building with Scratchbox 2 (`sb2`) on Linux, derived from `linux-g++`, so qmake-generated builds route tool invocations through the SB2 wrapper.

### Important symbols / configuration
- `MAKEFILE_GENERATOR = UNIX`
- `CONFIG += incremental`
- `QMAKE_INCREMENTAL_STYLE = sublib`
- Base includes:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- Toolchain overrides to force SB2:
  - `QMAKE_CC = sb2 gcc`
  - `QMAKE_CXX = sb2 g++`
  - `QMAKE_LINK = sb2 g++`
  - `QMAKE_LINK_SHLIB = sb2 g++`
  - `QMAKE_AR = sb2 ar cqs`
  - `QMAKE_OBJCOPY = sb2 objcopy`
  - `QMAKE_NM = sb2 nm -P`
  - `QMAKE_STRIP = sb2 strip`
- `load(qt_config)` to import Qt-wide configure results.

### Dependencies
- Inherits behavior from common Linux/GCC/G++ spec fragments.
- Requires SB2 runtime and correctly selected/default SB2 target.
- Optional pkg-config pathing depends on host `pkg-config` plus target `.pc` files (via `PKG_CONFIG_PATH`) if `-force-pkg-config` is used at configure time.

### Integration role
Acts as an unsupported platform spec under QtBase mkspecs, enabling cross/targeted builds inside SB2 by wrapping compile/link/binutils commands while reusing standard Linux/GCC defaults.

### Risks
- Misconfigured SB2 target can silently build against wrong sysroot/ABI.
- Host `pkg-config` may resolve incorrect metadata unless `PKG_CONFIG_PATH` points at target staging `.pc` files.
- Being in `unsupported/` implies weaker maintenance/validation guarantees.

### Study notes
- Compare with `linux-g++` and included common `.conf` files to isolate only SB2-specific deltas.
- Verify how `-force-pkg-config` affects configure feature detection in this toolchain path.

---

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/linux-scratchbox2-g++/qplatformdefs.h`

### Purpose
Reuses Linux G++ platform definitions for this SB2 spec by direct include.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Fully depends on `linux-g++/qplatformdefs.h` for platform macros/types/OS-level definitions.

### Integration role
Keeps the SB2 mkspec aligned with standard Linux G++ platform ABI/config surface, avoiding duplication and drift.

### Risks
- Any incompatibility specific to SB2 targets is not handled here; it assumes Linux G++ platform defs are sufficient.
- Changes in upstream `linux-g++/qplatformdefs.h` propagate directly.

### Study notes
- If SB2-specific platform behavior is ever required, this file is the likely extension point.
- For behavior tracing, inspect the referenced Linux G++ header rather than this wrapper.

