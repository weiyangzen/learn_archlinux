# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-v3d-g++/qplatformdefs.h

Source group: `group-013781-a6057ae73fff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-v3d-g++/qmake.conf`

**Purpose**
Defines a Qt `mkspec` for cross-compiling QtBase to Raspberry Pi 4 (32-bit ARM) with the Mesa V3D graphics stack (not Broadcom proprietary stack), targeting accelerated OpenGL ES via EGL on X11/DRM-KMS.

**Important symbols/configuration**
- `include(../common/linux_device_pre.conf)` / `include(../common/linux_arm_device_post.conf)`: pulls shared Linux device + ARM cross-build defaults.
- `QMAKE_LIBS_EGL += -lEGL`
- `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`: explicitly links EGL/GLESv2.
- `QMAKE_CFLAGS = -march=armv8-a -mtune=cortex-a72 -mfpu=crypto-neon-fp-armv8`
- `QMAKE_CXXFLAGS = $$QMAKE_CFLAGS`: aligns C++ flags with C.
- `DISTRO_OPTS += hard-float` and `deb-multi-arch`: ABI/packaging assumptions for Debian-style multiarch armhf sysroots.
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms`: selects KMS/GBM path for EGLFS.
- `load(qt_config)`: finalizes qmake config loading.

**Dependencies**
- Toolchain/sysroot correctness is critical (example references Linaro GCC 7.4 + Raspbian Buster sysroot).
- Runtime/link expectations: Mesa `libEGL`, `libGLESv2`, KMS/GBM stack, X11 EGL path if used.
- Relies on shared mkspec fragments in `mkspecs/devices/common`.

**Integration role**
This is the primary device profile used by Qt’s configure/qmake pipeline when `-device linux-rasp-pi4-v3d-g++` is selected. It influences feature detection (EGLFS/GBM/EGL-on-X11) and link/ABI behavior across the build.

**Risks**
- Sysroot symlink breakage can produce linker failures (`_dl_stack_flags` note in comments).
- Hardcoded CPU/FPU flags may mismatch non-Pi4 or different ABI/toolchain variants.
- Assumes Mesa/V3D userspace; incompatible expectations if proprietary stack is present.
- Historically tested stack/toolchain versions may diverge from modern distros/toolchains.

**Study notes**
- Validate configure summary for `EGLFS`, `EGLFS GBM`, and `EGL on X11` all `yes`.
- Compare with nearby Pi mkspecs to understand differences between Broadcom vs Mesa paths.
- Confirm how `DISTRO_OPTS` is consumed in common include files during feature probing.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-v3d-g++/qplatformdefs.h`

**Purpose**
Thin platform-defs shim for this device mkspec; reuses generic Linux GNU++ platform definitions.

**Important symbols/configuration**
- Single include: `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Fully depends on `mkspecs/linux-g++/qplatformdefs.h` for low-level platform/compiler macro behavior.

**Integration role**
Keeps device-specific mkspec lightweight by inheriting canonical Linux g++ platform definitions rather than redefining them.

**Risks**
- Any behavioral change in upstream `linux-g++/qplatformdefs.h` propagates here automatically.
- No local overrides means device-specific quirks must be handled elsewhere (e.g., in `qmake.conf` or common includes).

**Study notes**
- If investigating platform macro issues, inspect the referenced `linux-g++/qplatformdefs.h` first; this file is only an indirection layer.

