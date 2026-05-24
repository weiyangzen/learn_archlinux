# Research: sources/desktop/qtbase/mkspecs/devices/linux-drive-cx-g++/qplatformdefs.h

Source group: `group-013762-3ffa7bb7df67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-drive-cx-g++/qmake.conf`

**Purpose**
- Device mkspec configuration for cross-compiling Qt to 64-bit NVIDIA Tegra X1 DRIVE CX boards on Vibrante Linux.

**Important symbols/configuration**
- Includes shared device baselines:
  - `include(../common/linux_device_pre.conf)`
  - `include(../common/linux_arm_device_post.conf)`
- SDK/sysroot search paths:
  - `QMAKE_INCDIR_POST` adds `VIBRANTE_SDK_TOPDIR/include` and `QT_SYSROOT/usr/include`
  - `QMAKE_LIBDIR_POST` and `QMAKE_RPATHLINKDIR_POST` add SDK `lib-target` plus multiple sysroot lib dirs (`usr/lib`, `lib/aarch64-linux-gnu`, `usr/lib/aarch64-linux-gnu`)
- Architecture/CPU tuning:
  - `DISTRO_OPTS += aarch64`
  - `COMPILER_FLAGS += -mtune=cortex-a57.cortex-a53 -march=armv8-a`
- Graphics backend:
  - `EGLFS_DEVICE_INTEGRATION = eglfs_kms_egldevice`
- Sanity override:
  - `defineTest(qtConfSanitizeMkspec)` requires `VIBRANTE_SDK_TOPDIR` and runs `deviceSanityCheckCompiler()`
- Final config load:
  - `load(qt_config)`

**Dependencies**
- External SDK/toolchain variables: `VIBRANTE_SDK_TOPDIR`, `CROSS_COMPILE`, `QT_SYSROOT`
- Common mkspec fragments under `mkspecs/devices/common`
- Qt configure/qmake test functions (`deviceSanityCheckCompiler`)

**Integration role**
- Activated via `configure -device drive-cx ...`; injects include/lib/rpath/compiler flags and selects EGLFS KMS/EGLDevice integration for this target.

**Risks**
- Hard dependency on correct SDK/sysroot layout; wrong `VIBRANTE_SDK_TOPDIR` breaks build discovery.
- Library path ordering can cause subtle link/ABI mismatches if sysroot content differs from expected.
- X11/xcb is intentionally not enabled here; comments indicate extra manual work (QTBUG-55140) if needed.
- Comment warns not to set `WIN_INTERFACE_CUSTOM` here due to X11 incompatibility.

**Study notes**
- Key file to compare with other Tegra/ARM mkspecs for differences in EGLFS integration and sanitize checks.
- The sanitize override is important: it tightens required device option validation beyond default ARM post config.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-drive-cx-g++/qplatformdefs.h`

**Purpose**
- Reuses standard Linux g++ platform definitions for this device mkspec with no local customization.

**Important symbols/configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Depends entirely on `mkspecs/linux-g++/qplatformdefs.h` for platform/compiler/POSIX definitions.

**Integration role**
- Keeps DRIVE CX device spec aligned with generic Linux g++ platform behavior while `qmake.conf` handles target-specific build/link settings.

**Risks**
- Relative include path is layout-sensitive (breaks if mkspec directory structure changes).
- No device-specific platformdef overrides are available here; any required low-level divergence must be added elsewhere.

**Study notes**
- This file is intentionally minimal; most target behavior is driven by `qmake.conf` and inherited common device configs, not platformdefs.

