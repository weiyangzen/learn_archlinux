# Research: sources/desktop/qtbase/mkspecs/devices/linux-imx6-g++/qplatformdefs.h

Source group: `group-013766-d494bf2707f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-imx6-g++/qmake.conf`

### Purpose
Device mkspec for cross-compiling Qt to Freescale/NXP i.MX6 (ARMv7, NEON), tuned for EGLFS/Vivante GPU stack on framebuffer, with optional Wayland compositor path.

### Important symbols / configuration
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared Linux device + ARM defaults.
- Graphics libs:
  - `QMAKE_LIBS_EGL += -lEGL`
  - `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL -lGAL`
  - `QMAKE_LIBS_OPENVG += -lOpenVG -lEGL -lGAL`
- CPU/ABI flags:
  - `IMX6_CFLAGS = -march=armv7-a -mfpu=neon -DLINUX=1 -DEGL_API_FB=1`
  - appended to both `QMAKE_CFLAGS` and `QMAKE_CXXFLAGS`.
- `DISTRO_OPTS += hard-float`: selects hard-float ABI expectations.
- `EGLFS_DEVICE_INTEGRATION = eglfs_viv`: default EGLFS backend.
- `load(qt_config)`: finalizes qmake feature/config loading.
- Comments document required switch for Wayland compositors:
  - set `QT_QPA_EGLFS_INTEGRATION=eglfs_viv_wl` when needed.

### Dependencies
- Qt mkspec common includes (`linux_device_pre.conf`, `linux_arm_device_post.conf`).
- Vivante userspace stack (`libGAL`, EGL/GLES/OpenVG libs) present in sysroot.
- Correct cross toolchain/sysroot ABI match (hard-float, ARMv7 NEON).

### Integration role
Defines the platform toolchain+link model used by Qt configure/qmake for this device target. It is the key bridge between Qt build system and i.MX6 vendor graphics/runtime environment.

### Risks
- ABI mismatch risk (`hard-float`, `-mfpu=neon`) if toolchain/sysroot differ.
- Runtime/plugin mismatch if compositor use-case forgets `eglfs_viv_wl`.
- Tight coupling to Vivante (`-lGAL`, `eglfs_viv`) reduces portability to non-Vivante i.MX6 images.
- `-DEGL_API_FB=1` assumes framebuffer-style EGL path; may conflict with other display stacks.

### Study notes
- Verify actual target image provides all referenced libs and matching SONAMEs.
- Compare with sibling mkspecs to see how Wayland/X11/DRM variants diverge.
- Trace where `DISTRO_OPTS` is consumed in Qt mkspec logic to confirm ABI effects.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-imx6-g++/qplatformdefs.h`

### Purpose
Minimal platform defs shim for this device mkspec; reuses generic Linux g++ platform definitions.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`
- No local overrides/macros added in this file.

### Dependencies
- Relies entirely on `mkspecs/linux-g++/qplatformdefs.h` for low-level platform/compiler definitions.

### Integration role
Keeps device-specific mkspec aligned with standard Linux qplatformdefs while allowing a device-local hook point if future overrides are needed.

### Risks
- Hidden dependency: behavior changes upstream in `linux-g++/qplatformdefs.h` automatically affect i.MX6 builds.
- Relative include path must remain valid with mkspec directory structure.

### Study notes
- If platform-specific syscall/stdio/path semantics are needed later, this is the likely override point.
- Review referenced `linux-g++/qplatformdefs.h` for actual effective definitions since this file is only a pass-through.

