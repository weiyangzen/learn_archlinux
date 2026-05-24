# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi-g++/qplatformdefs.h

Source group: `group-013776-bde962147508`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi-g++/qmake.conf`

**Purpose**
- Device-specific `qmake` mkspec for Raspberry Pi / Pi Zero cross-builds in Qt.
- Defines include/lib paths, linker flags, CPU ABI flags, distro conditionals, and EGLFS backend selection.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)` wrap shared pre/post device logic.
- Sysroot-driven VideoCore paths:
  - `QMAKE_LIBDIR_OPENGL_ES2`, `QMAKE_LIBDIR_EGL`, `QMAKE_LIBDIR_OPENVG` -> `$$[QT_SYSROOT]/opt/vc/lib`
  - `QMAKE_INCDIR_EGL` and mirrors -> `$$[QT_SYSROOT]/opt/vc/include` plus VCOS/VMCS host subdirs
- Graphics libs:
  - `QMAKE_LIBS_EGL = -lEGL -lGLESv2`
  - `QMAKE_LIBS_OPENVG = -lEGL -lOpenVG -lGLESv2`
- Broadcom host access:
  - `QMAKE_INCDIR_BCM_HOST`, `QMAKE_LIBDIR_BCM_HOST`, `QMAKE_LIBS_BCM_HOST = -lbcm_host`
- Distro handling:
  - `DISTRO=squeeze` adjusts `QMAKE_LIBS_OPENGL_ES2` ordering.
  - `DISTRO=arch` intentionally no extra distro opts.
  - Else adds `DISTRO_OPTS += deb-multi-arch hard-float`.
- ARM tuning flags:
  - `-marm -mfpu=vfp -mtune=arm1176jzf-s -march=armv6zk -mabi=aapcs-linux`
  - `QMAKE_CXXFLAGS = $$QMAKE_CFLAGS`
- Runtime/Qt integration:
  - `QMAKE_RPATHLINKDIR_POST += $$[QT_SYSROOT]/opt/vc/lib`
  - `EGLFS_DEVICE_INTEGRATION = eglfs_brcm`
  - `load(qt_config)`

**Dependencies**
- Relies on Qt’s qmake variable expansion and feature loading (`load(qt_config)`).
- Assumes Broadcom userland stack in sysroot under `/opt/vc` (legacy Raspberry Pi GPU stack).
- Depends on distro metadata via `DISTRO` and behavior in shared `linux_*_device_*.conf` files.

**Integration role**
- Selected when building Qt/apps for the `linux-rasp-pi-g++` device mkspec.
- Controls compile/link behavior for GLES/EGL/OpenVG and eglfs backend on old Pi targets.
- Bridges toolchain settings with Qt platform plugin selection (`eglfs_brcm`).

**Risks / caveats**
- Hardcoded `/opt/vc` paths may break on newer Pi OS stacks (Mesa/DRM/KMS layouts).
- ARMv6 + `arm1176jzf-s` tuning is Pi 1/Zero-specific; wrong for newer Pi CPUs.
- Distro branching is narrow (`squeeze`, `arch`, generic fallback), so modern distro variants may need overrides.
- `QMAKE_CXXFLAGS` assignment from `QMAKE_CFLAGS` can unintentionally flatten C++-specific defaults.

**Study notes**
- Compare with newer Qt device specs that target KMS/GBM or Mesa-based EGL.
- Trace where `DISTRO` is set and how `DISTRO_OPTS` is consumed in included common configs.
- Verify whether `eglfs_brcm` is still available/enabled in the Qt version used by this repo.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi-g++/qplatformdefs.h`

**Purpose**
- Minimal platform-definitions shim for this device mkspec.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Fully delegates platform macro/type/system-call definitions to the generic `linux-g++` qplatformdefs header.

**Integration role**
- Satisfies mkspec structure requirements while reusing base Linux/GCC platform defs.
- Avoids device-specific duplication of POSIX/platform adaptation macros.

**Risks / caveats**
- Any behavioral mismatch must be solved in the upstream `linux-g++` header or build flags, since this file has no local overrides.

**Study notes**
- If platform-level compile/runtime quirks appear, inspect `mkspecs/linux-g++/qplatformdefs.h` first; this file is not the source of policy.

