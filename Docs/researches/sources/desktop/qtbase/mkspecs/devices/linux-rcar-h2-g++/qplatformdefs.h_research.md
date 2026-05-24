# Research: sources/desktop/qtbase/mkspecs/devices/linux-rcar-h2-g++/qplatformdefs.h

Source group: `group-013782-a03d2ab5a842`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rcar-h2-g++/qmake.conf`

### Purpose
Device mkspec for cross-compiling Qt (qtbase) to Renesas R-Car H2 (Lager), with graphics stack targeting EGL/OpenGL ES and eglfs/Wayland over DRM/KMS.

### Important symbols / configuration
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`:
  pulls shared Linux-device and ARM defaults around local overrides.
- Graphics link flags:
  - `QMAKE_LIBS_EGL += -lEGL`
  - `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`
  - `QMAKE_LIBS_OPENVG += -lOpenVG -lEGL`
- ABI/CPU tuning:
  - `DISTRO_OPTS += hard-float`
  - `COMPILER_FLAGS += -mtune=cortex-a15 -march=armv7-a -mfpu=neon-vfpv4`
- Platform integration choice:
  - `EGLFS_DEVICE_INTEGRATION = eglfs_kms` (prefers KMS backend for eglfs)
- `load(qt_config)` finalizes qmake feature/config loading.
- Header comments include a concrete `./configure` example using `-device rcar-h2`, `-device-option CROSS_COMPILE=...`, and `-sysroot ...`.

### Dependencies
- Qt mkspec common files in `mkspecs/devices/common/`.
- Toolchain/sysroot providing ARM hard-float libs and GLES/EGL/OpenVG.
- Runtime graphics stack compatible with DRM/KMS and selected eglfs integration.

### Integration role
Acts as the central device profile used by Qt configure/qmake for this board class: it determines compiler flags, link libraries, and EGLFS backend so generated build rules match target hardware/software assumptions.

### Risks
- Hard-coded CPU/FPU flags can miscompile or break portability if target differs from Cortex-A15/NEON-VFPv4.
- `hard-float` must match toolchain ABI; mismatch causes link/runtime failures.
- Requires presence of `-lOpenVG`, `-lGLESv2`, `-lEGL`; missing vendor libs will fail link.
- `eglfs_kms` assumption may fail on images lacking proper DRM/KMS drivers/userspace.

### Study notes
- Compare this mkspec with sibling device specs to see minimal per-board deltas.
- Validate whether OpenVG is still required in your build profile; it may be optional in modern deployments.
- Trace how `COMPILER_FLAGS` merges with common includes to avoid duplicated/conflicting flags.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rcar-h2-g++/qplatformdefs.h`

### Purpose
Device-specific platform-definitions shim that reuses generic Linux g++ platform defs.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Depends entirely on `mkspecs/linux-g++/qplatformdefs.h` for actual macro/type/platform definitions.

### Integration role
Keeps the device mkspec aligned with standard Linux g++ platform behavior while allowing device-level override point if needed later.

### Risks
- No local overrides: any needed R-Car-specific platform define changes are absent here and must come from elsewhere.
- Upstream changes in `linux-g++/qplatformdefs.h` propagate directly to this device spec.

### Study notes
- Treat this file as an inheritance marker, not a customization file.
- If platform-level behavior diverges for R-Car, this is one canonical place to introduce targeted overrides.

