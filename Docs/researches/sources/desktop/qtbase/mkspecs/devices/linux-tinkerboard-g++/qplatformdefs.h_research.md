# Research: sources/desktop/qtbase/mkspecs/devices/linux-tinkerboard-g++/qplatformdefs.h

Source group: `group-013788-8e7a0aa29d3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/mkspecs/devices/linux-tinkerboard-g++/qmake.conf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/devices/linux-tinkerboard-g++/qmake.conf)

- **Purpose**: Defines a Qt `mkspec` device profile for Asus Tinkerboard (RK3288) builds, especially graphics stack selection and ARM tuning.
- **Important symbols/config**:
  - `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared Linux device defaults before/after local overrides.
  - `QMAKE_LIBS_EGL += -lEGL`
  - `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`
  - `QMAKE_LIBS_OPENVG += -lOpenVG -lEGL`
  - `DISTRO_OPTS += hard-float`
  - `COMPILER_FLAGS += -mtune=cortex-a17 -march=armv7-a -mfpu=neon-vfpv4`
  - `EGLFS_DEVICE_INTEGRATION = eglfs_kms` (selects KMS/DRM eglfs backend)
  - `load(qt_config)` finalizes feature/config loading.
- **Dependencies**:
  - Qt `mkspecs/common` include fragments.
  - Toolchain support for ARMv7 + NEON VFPv4 flags.
  - Runtime libs: `libEGL`, `libGLESv2`, `libOpenVG`.
  - Availability of `eglfs_kms` integration in Qt build.
- **Integration role**: Acts as the board-specific bridge between generic Qt device config and the target graphics/runtime ABI expected on Tinkerboard Linux deployments.
- **Risks**:
  - Hardcoded CPU/FPU flags can break portability to non-RK3288 ARM targets.
  - `hard-float` ABI mismatch can cause link/runtime failures if userspace/toolchain differs.
  - `eglfs_kms` assumption may fail on systems using different display stack or missing DRM/KMS support.
  - OpenVG linkage may be unnecessary or unavailable on some distros.
- **Study notes**:
  - Compare with sibling device `qmake.conf` files to see which settings are board-unique vs baseline.
  - Verify where `COMPILER_FLAGS` is consumed in Qt’s mkspec flow and whether modern Qt versions prefer different knobs.

## FILE: [sources/desktop/qtbase/mkspecs/devices/linux-tinkerboard-g++/qplatformdefs.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/devices/linux-tinkerboard-g++/qplatformdefs.h)

- **Purpose**: Thin platform defs shim; reuses standard Linux g++ platform definitions for this device spec.
- **Important symbols/config**:
  - Single include: `#include "../../linux-g++/qplatformdefs.h"`.
- **Dependencies**:
  - Upstream/common `linux-g++` `qplatformdefs.h`.
- **Integration role**: Avoids duplication by inheriting generic Linux compiler/platform macro behavior while device-specific tuning stays in `qmake.conf`.
- **Risks**:
  - Any behavior mismatch must be solved upstream in `linux-g++` defs, since this file has no local overrides.
- **Study notes**:
  - If device-specific POSIX/platform macro changes are ever needed, this is the insertion point; currently it is intentionally minimal.

