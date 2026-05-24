# Research: sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-g++/qplatformdefs.h

Source group: `group-013769-042ba9f211d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-g++/qmake.conf`

**Purpose**
- Defines a Qt `qmake` device mkspec for cross-compiling Qt/apps to NVIDIA Jetson TK1 (Linux for Tegra, ARMv7).

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)`: pulls shared Linux-device baseline settings.
- `QMAKE_INCDIR_POST`: appends sysroot include paths:
  - `$$[QT_SYSROOT]/usr/include`
  - `$$[QT_SYSROOT]/usr/include/arm-linux-gnueabihf`
- `QMAKE_LIBDIR_POST`: appends sysroot library search paths:
  - `.../usr/lib`, `.../lib/arm-linux-gnueabihf`, `.../usr/lib/arm-linux-gnueabihf`
- `QMAKE_RPATHLINKDIR_POST`: linker rpath-link directories matching ARM hard-float library locations.
- `DISTRO_OPTS += hard-float`: selects hard-float ABI expectations.
- `COMPILER_FLAGS += -mtune=cortex-a15 -march=armv7-a -mfpu=neon-vfpv4`: CPU/FPU tuning for Tegra K1 class cores.
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms_egldevice`: selects EGLFS backend integration for KMS/EGLDevice.
- `include(../common/linux_arm_device_post.conf)` + `load(qt_config)`: finalize ARM device defaults and Qt config loading.

**Dependencies**
- Relative mkspec includes:
  - `../common/linux_device_pre.conf`
  - `../common/linux_arm_device_post.conf`
- Build-time variables/environment:
  - `QT_SYSROOT`
  - `CROSS_COMPILE` prefix (shown in comment example)
- Assumes Linux for Tegra sysroot layout and ARM hard-float multiarch dirs.

**Integration role**
- Acts as the board-specific policy layer in Qt’s mkspec stack: it specializes generic Linux ARM device config for Jetson TK1 path layout, ABI, CPU flags, and EGLFS integration.

**Risks / caveats**
- Comment explicitly says tested with **X11 only**; EGLFS/KMS path may be less validated in this spec context.
- Hard-coded ARMv7/Cortex-A15/NEON flags are narrow; misuse on non-TK1 or different ABI/toolchain can break builds/runtime.
- Sysroot path assumptions are strict; missing/incorrect multiarch dirs can cause link failures or accidental host contamination.

**Study notes**
- Verify where `COMPILER_FLAGS` are consumed in the included common conf files (to confirm final `CFLAGS/CXXFLAGS` composition).
- Compare with other Jetson/ARM device mkspecs to track evolution from TK1-era EGLFS and ABI defaults.
- Check how `EGLFS_DEVICE_INTEGRATION` maps to plugin availability in the targeted Qt version.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-g++/qplatformdefs.h`

**Purpose**
- Provides platform definitions for this device mkspec by reusing standard Linux g++ platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Direct dependency on shared `linux-g++` platform definitions header.

**Integration role**
- Keeps device spec lightweight: no Jetson-specific platform macro overrides here; inherits canonical Linux g++ behavior for low-level platform/compiler definitions.

**Risks / caveats**
- Any Jetson-specific platform quirks are not handled at this header layer; must be covered elsewhere (toolchain flags, mkspec vars, or Qt/platform plugins).

**Study notes**
- If investigating platform macro behavior, follow into `mkspecs/linux-g++/qplatformdefs.h` for actual definitions.

