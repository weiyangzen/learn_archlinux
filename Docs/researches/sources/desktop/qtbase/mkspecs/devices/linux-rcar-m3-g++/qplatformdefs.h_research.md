# Research: sources/desktop/qtbase/mkspecs/devices/linux-rcar-m3-g++/qplatformdefs.h

Source group: `group-013783-870f5ba18f34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-rcar-m3-g++/qmake.conf`

**Purpose**
Defines a Qt mkspec for building Qt on Renesas R-Car M3 Linux targets using `g++`, specializing toolchain/ABI flags and graphics linkage.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)`: pulls shared Linux-device baseline settings before local overrides.
- `QMAKE_LIBS_EGL += -lEGL`
- `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`  
  Ensures EGL/GLESv2 link flags are present for builds using those Qt graphics stacks.
- `DISTRO_OPTS += aarch64`: marks target distro/arch option as 64-bit ARM.
- `COMPILER_FLAGS += -march=armv8-a -mtune=cortex-a57.cortex-a53`: targets ARMv8-A ISA and tunes for big.LITTLE A57/A53 mix.
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms`: selects KMS-backed EGLFS backend.
- `include(../common/linux_arm_device_post.conf)`: applies common ARM device post-settings.
- `load(qt_config)`: loads Qt feature/config resolution for qmake.

**Dependencies**
- Relative includes:
  - `../common/linux_device_pre.conf`
  - `../common/linux_arm_device_post.conf`
- System/libs:
  - `libEGL`
  - `libGLESv2`
- Qt build system component:
  - `qt_config` feature loader

**Integration role**
Acts as the device-specific glue layer between shared Linux/ARM mkspec defaults and R-Car M3-specific CPU + graphics runtime assumptions; it influences compile flags, linker flags, and EGLFS backend selection for all qmake-driven builds under this device spec.

**Risks / gotchas**
- Hardcoded CPU tuning (`cortex-a57.cortex-a53`) may be suboptimal or incorrect for variant silicon/toolchains.
- Forced `eglfs_kms` assumes KMS availability and matching driver stack; mismatches can break runtime display initialization.
- Explicit `-lEGL/-lGLESv2` assumes library naming/location compatible with target sysroot.

**Study notes**
- Verify how `linux_device_pre.conf` and `linux_arm_device_post.conf` define/merge `COMPILER_FLAGS` and other qmake vars (order-sensitive).
- Check where `DISTRO_OPTS` is consumed in qtbase to understand downstream conditional behavior.
- Trace EGLFS plugin/backend selection path to confirm `eglfs_kms` expectations on this target BSP.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-rcar-m3-g++/qplatformdefs.h`

**Purpose**
Provides platform definitions for this device mkspec by delegating directly to Qt’s generic Linux `g++` platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

No local macro overrides are added in this file.

**Dependencies**
- `../../linux-g++/qplatformdefs.h` (shared Linux/g++ platform abstraction header).

**Integration role**
Keeps the R-Car M3 device spec aligned with standard Linux/g++ low-level platform definitions (filesystem/process/socket/compiler-related portability macros) without introducing device-specific divergence.

**Risks / gotchas**
- Any needed R-Car-specific platform macro customization is absent here; if required, it must be handled elsewhere.
- Changes in upstream `linux-g++/qplatformdefs.h` propagate directly to this device spec.

**Study notes**
- If platform-behavior issues appear on R-Car M3, inspect inherited `linux-g++/qplatformdefs.h` first, then check whether this device spec should add local overrides.

