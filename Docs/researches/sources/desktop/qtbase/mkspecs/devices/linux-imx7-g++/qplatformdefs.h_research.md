# Research: sources/desktop/qtbase/mkspecs/devices/linux-imx7-g++/qplatformdefs.h

Source group: `group-013767-6a240558352d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-imx7-g++/qmake.conf`

**Purpose**
- Defines the Qt mkspec build configuration for NXP i.MX7 boards (`single, dual, quad`) using `g++`.
- Specializes compiler flags and default platform behavior for this device family.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)`: pulls common Linux device pre-settings first.
- `IMX7_CFLAGS = -march=armv7-a -mfpu=neon -DLINUX=1`
  - Targets ARMv7-A ISA.
  - Enables NEON FPU usage.
  - Forces `LINUX` preprocessor define.
- `QMAKE_CFLAGS += $$IMX7_CFLAGS`
- `QMAKE_CXXFLAGS += $$IMX7_CFLAGS`
  - Applies same device flags to both C and C++ compilation.
- `DISTRO_OPTS += hard-float`
  - Marks/assumes hard-float ABI characteristics in distro options.
- `QT_QPA_DEFAULT_PLATFORM = linuxfb`
  - Sets Qt Platform Abstraction default backend to Linux framebuffer.
- `include(../common/linux_arm_device_post.conf)`: applies ARM/Linux post-configuration.
- `load(qt_config)`: loads Qt config feature logic at end.

**Dependencies**
- Relies on shared mkspec fragments:
  - `../common/linux_device_pre.conf`
  - `../common/linux_arm_device_post.conf`
- Depends on qmake variable expansion and `qt_config` loader behavior.

**Integration role**
- Acts as the central device mkspec entry used by qmake for this target.
- Bridges generic Linux ARM device settings with i.MX7-specific CPU/FPU/platform defaults.

**Risks / constraints**
- Hardcoded `-mfpu=neon` assumes NEON availability across intended targets.
- `hard-float` must match toolchain/sysroot ABI; mismatch can cause link/runtime failures.
- Defaulting to `linuxfb` may be unsuitable if project expects `eglfs`/Wayland/X11.

**Study notes**
- Verify where this mkspec is selected in build invocations (`-spec devices/linux-imx7-g++` patterns).
- Compare with nearby i.MX mkspecs to identify deltas in ABI/platform defaults.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-imx7-g++/qplatformdefs.h`

**Purpose**
- Provides platform definitions header for this mkspec by delegating to existing Linux `g++` definitions.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Fully depends on `mkspecs/linux-g++/qplatformdefs.h` for actual platform macro/type definitions.

**Integration role**
- Keeps device mkspec aligned with standard Linux `g++` platform defs without duplication.
- Serves as an indirection point so device spec has its own expected file layout.

**Risks / constraints**
- Any changes in upstream `linux-g++/qplatformdefs.h` propagate here automatically.
- No device-specific overrides exist in this file; required i.MX7-specific platform defs must be handled elsewhere.

**Study notes**
- If platform-level behavior differences appear on i.MX7, check whether they should be addressed in this file or in common/device config layers instead.

