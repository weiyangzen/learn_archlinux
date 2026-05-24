# Research: sources/desktop/qtbase/mkspecs/devices/linux-nuc-g++/qplatformdefs.h

Source group: `group-013774-079c50b28ac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-nuc-g++/qmake.conf`

**Purpose**
- Device mkspec for building Qt on Intel NUC DE3815TYKE, targeting EGL/GLES2 graphics, with intended runtime paths via `eglfs` (KMS) or Wayland.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_device_post.conf)`: pulls shared Linux-device defaults before/after device-specific overrides.
- `QMAKE_LIBS_EGL += -lEGL`
- `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`
- `NUC_CFLAGS = -m64`, then appended to both:
  - `QMAKE_CFLAGS += $$NUC_CFLAGS`
  - `QMAKE_CXXFLAGS += $$NUC_CFLAGS`
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms`: selects KMS backend for eglfs.
- `load(qt_config)`: finalizes config loading for qmake feature resolution.

**Dependencies**
- Qt mkspec common includes under `mkspecs/devices/common/`.
- System/toolchain libraries providing `libEGL` and `libGLESv2`.
- Qt eglfs stack with `eglfs_kms` integration support.
- qmake/Qt config feature system (`qt_config`).

**Integration role**
- Acts as the device-specific build profile consumed by qmake for cross/native builds targeting this NUC class hardware.
- Bridges generic Linux device settings with graphics/backend choices needed for embedded Qt platform plugins.

**Risks / caveats**
- Hardcoded `-m64` can conflict with non-64-bit toolchains/targets.
- Explicit EGL/GLES link flags may fail if driver stack exposes different library names/locations.
- Forcing `eglfs_kms` may be wrong if deployment is Wayland-first or lacks KMS-capable setup.
- Comment indicates verification against a specific Yocto image; portability to other distro images is not guaranteed.

**Study notes**
- Compare with sibling device mkspecs to see how backend choice (`eglfs_kms` vs alternatives) varies.
- Trace where `linux_device_pre/post.conf` injects compiler/sysroot/platform plugin defaults.
- Confirm runtime platform selection (`-platform eglfs` vs `-platform wayland`) is handled outside this file.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-nuc-g++/qplatformdefs.h`

**Purpose**
- Reuses standard Linux g++ platform definitions for this device mkspec without adding custom overrides.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Base platform definitions in `mkspecs/linux-g++/qplatformdefs.h`.

**Integration role**
- Ensures this device spec inherits canonical POSIX/Linux compile-time platform macros/types expected by QtCore and related modules.

**Risks / caveats**
- No device-specific adjustments here; if NUC-specific platform-definition tweaks are needed later, this file currently provides none.
- Any upstream changes in shared `linux-g++/qplatformdefs.h` directly affect this device spec.

**Study notes**
- Treat this as an alias/forwarding layer; meaningful behavior lives in the referenced `linux-g++` header.

