# Research: sources/desktop/qtbase/mkspecs/devices/linux-tegra2-g++/qplatformdefs.h

Source group: `group-013787-9d91cb24e5cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-tegra2-g++/qmake.conf`

- **Purpose**
  - Defines a Qt `mkspec` for cross-compiling Qt/Qt apps to Linux Tegra2 ARM boards (comment references TrimSlice + Ubuntu Natty/L4T r15.01 baseline).

- **Important symbols / configuration**
  - `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: inherit shared Linux device + ARM device toolchain behavior.
  - `QMAKE_INCDIR_POST += $$[QT_SYSROOT]/usr/include`: appends sysroot include path late in include resolution.
  - `QMAKE_LIBDIR_POST += ...`: appends sysroot library search paths, including multiarch ARM GNU EABI dirs.
  - `QMAKE_RPATHLINKDIR_POST += ...`: linker runtime dependency resolution hints for cross-link stage.
  - `TEGRA2_CFLAGS = -mtune=cortex-a9 -march=armv7-a -mhard-float -mfloat-abi=softfp -mfpu=vfpv3-d16`
    - Applied to both `QMAKE_CFLAGS` and `QMAKE_CXXFLAGS`.
  - `load(qt_config)`: loads Qt’s configured feature set for qmake processing.

- **Dependencies**
  - Relies on qmake variables such as `QT_SYSROOT` and typically `CROSS_COMPILE` (mentioned in comments, passed via `-device-option` at configure time).
  - Depends on shared mkspec fragments in `mkspecs/devices/common/`.

- **Integration role**
  - Acts as the device-specific override layer in Qt build system: combines common Linux ARM defaults with Tegra2-specific compiler tuning and sysroot path wiring.

- **Risks / gotchas**
  - Hard-float/softfp combo is ABI-sensitive; mismatch with rootfs/toolchain ABI can cause link/runtime failures.
  - Paths assume Debian-style ARM multiarch directories; other rootfs layouts may break linkage.
  - Baseline comments indicate older tested stack; modern toolchains/boards may require flag/path updates.

- **Study notes**
  - Compare with nearby ARM device mkspecs to see which flags are board-specific vs shared.
  - Verify how `*_POST` variables affect ordering versus base include/lib dirs during qmake generation.

## `sources/desktop/qtbase/mkspecs/devices/linux-tegra2-g++/qplatformdefs.h`

- **Purpose**
  - Device mkspec platform-defs header shim; reuses standard Linux g++ platform definitions.

- **Important symbols / configuration**
  - Single include: `#include "../../linux-g++/qplatformdefs.h"`.

- **Dependencies**
  - Fully depends on generic Linux g++ `qplatformdefs.h` for low-level platform/compiler macro behavior.

- **Integration role**
  - Confirms Tegra2 spec does not redefine platform POSIX/compiler defs; it inherits canonical Linux GNU behavior while toolchain specifics stay in `qmake.conf`.

- **Risks / gotchas**
  - Any Tegra2-specific libc/kernel quirks are not handled here; would need overrides elsewhere if required.

- **Study notes**
  - This file is intentionally minimal; meaningful behavior is in inherited header and qmake spec config.

