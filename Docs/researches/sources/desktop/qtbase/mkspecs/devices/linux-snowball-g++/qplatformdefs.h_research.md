# Research: sources/desktop/qtbase/mkspecs/devices/linux-snowball-g++/qplatformdefs.h

Source group: `group-013786-149b771e18ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-snowball-g++/qmake.conf`

**Purpose**
- Defines the Qt `qmake` mkspec for building Qt/Qt apps targeting ST-Ericsson Snowball (ARM) using a cross toolchain.

**Important symbols / configuration**
- Build generator/style:
  - `MAKEFILE_GENERATOR = UNIX`
  - `CONFIG += incremental`
  - `QMAKE_INCREMENTAL_STYLE = sublib`
- Base spec layering:
  - `include(../../common/linux.conf)`
  - `include(../../common/gcc-base-unix.conf)`
  - `include(../../common/g++-unix.conf)`
- Device sanity hook:
  - `load(device_config)`
  - `defineTest(qtConfSanitizeMkspec) { deviceSanityCheckCompiler() }`
- Cross-compiler tool overrides (via `CROSS_COMPILE` prefix):
  - `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP`
- Sysroot link-search augmentation:
  - `QMAKE_RPATHLINKDIR_POST += $$[QT_SYSROOT]/usr/lib/arm-linux-gnueabihf`
  - `... += $$[QT_SYSROOT]/lib/arm-linux-gnueabihf`
- Ends with `load(qt_config)` to import broader Qt config state.

**Dependencies**
- Relies on shared mkspec fragments in `mkspecs/common`.
- Relies on `device_config` feature providing `deviceSanityCheckCompiler()`.
- Expects environment/config values for `CROSS_COMPILE` and `QT_SYSROOT`.
- Assumes ARM hard-float Debian-style multiarch lib dirs exist in sysroot.

**Integration role**
- Acts as the device-specific customization layer on top of generic Linux/GCC/G++ behavior.
- Ensures all compile/link/binutils calls are redirected to target-prefixed tools.
- Helps linker resolve dependent shared libs from target sysroot during cross-linking.

**Risks**
- If `CROSS_COMPILE` is unset/wrong, host compiler/tools may be used silently.
- Hardcoded `arm-linux-gnueabihf` paths may mismatch non-Debian sysroots/toolchains.
- `QMAKE_AR = ... ar cqs` bundles flags inline; toolchain variants with different `ar` behavior may break.
- Depends on `device_config` feature availability; missing feature breaks sanitize test flow.

**Study notes**
- This is an old qmake mkspec path; compare with CMake/device toolchain flows in modern Qt.
- Key behavior is inherited; to understand full flags, inspect the three included common `.conf` files and `device_config` feature implementation.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-snowball-g++/qplatformdefs.h`

**Purpose**
- Provides platform definitions for this device mkspec by delegating entirely to the generic Linux G++ platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Fully dependent on `mkspecs/linux-g++/qplatformdefs.h` for actual macro/type/platform behavior.

**Integration role**
- Keeps device mkspec aligned with standard Linux/G++ platform ABI/header conventions without duplicating definitions.

**Risks**
- Any device-specific platform quirks are not handled here; they must be addressed elsewhere (compiler flags, config, or source conditionals).
- Changes in upstream `linux-g++/qplatformdefs.h` directly impact this device spec.

**Study notes**
- Treat this file as an alias/shim; real investigation target is the referenced `linux-g++/qplatformdefs.h`.

