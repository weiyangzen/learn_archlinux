# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-vc4-g++/qplatformdefs.h

Source group: `group-013779-fccae2daf792`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-vc4-g++/qmake.conf`

**Purpose**
- Device mkspec for cross-building Qt on Raspberry Pi 3 (32-bit userspace) targeting the Mesa VC4/KMS/DRM stack instead of Broadcom proprietary graphics.
- Tunes Qt build for EGL/OpenGL ES2 and `eglfs` via GBM/KMS, with comments documenting expected configure flow and caveats.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared Linux-device and ARM-device defaults around local overrides.
- Graphics libs:
  - `QMAKE_LIBS_EGL += -lEGL`
  - `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`
- CPU flags:
  - `QMAKE_CFLAGS = -march=armv8-a -mtune=cortex-a53 -mfpu=crypto-neon-fp-armv8`
  - `QMAKE_CXXFLAGS = $$QMAKE_CFLAGS`
- Distro flags:
  - `DISTRO_OPTS += hard-float`
  - `DISTRO_OPTS += deb-multi-arch`
- Qt platform integration:
  - `EGLFS_DEVICE_INTEGRATION = eglfs_kms`
- `load(qt_config)`: finalizes qmake config loading.

**Dependencies**
- Mesa/DRM/GBM userspace (`libEGL`, `libGLESv2`) and kernel/userspace support for VC4.
- Shared mkspec fragments in `mkspecs/devices/common/`.
- Qt eglfs KMS backend availability (`eglfs_kms` plugin path).
- Cross-toolchain/sysroot setup via configure-time `-device-option CROSS_COMPILE=...` and `-sysroot ...` (documented in comments).

**Integration role**
- Selected by Qt `configure` using `-device linux-rasp-pi3-vc4-g++`; determines compiler flags, linker libs, distro traits, and eglfs backend behavior for the whole build.

**Risks / caveats**
- Commented as experimental VC4 path; not equivalent to proprietary Broadcom stack.
- Potential missing multimedia acceleration/features (video/camera/extensions).
- Explicit warning about `gold` linker issues on ARMv8 (`-no-use-gold-linker` suggested).
- Build may succeed but runtime eglfs can fail if configure output does not report `EGLFS GBM ... yes`.

**Study notes**
- This file is mostly policy glue: local overrides + shared pre/post includes.
- `EGLFS_DEVICE_INTEGRATION=eglfs_kms` is the key switch linking this mkspec to DRM/KMS behavior.
- Comments provide historical operational guidance (raspi-config VC4 enablement), useful for reproducing legacy environments.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-vc4-g++/qplatformdefs.h`

**Purpose**
- Device-specific `qplatformdefs.h` shim that reuses generic Linux g++ platform definitions.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Relies entirely on `mkspecs/linux-g++/qplatformdefs.h` for POSIX/compiler/platform macro definitions.

**Integration role**
- Keeps this device mkspec aligned with standard Linux g++ ABI/platform definitions without duplicating headers.

**Risks / caveats**
- Any behavioral changes in upstream `linux-g++/qplatformdefs.h` propagate here automatically.
- Minimal local control: device-specific platform-def overrides are not provided in this file.

**Study notes**
- Intentionally thin indirection layer; most meaningful behavior for this device is in `qmake.conf`, not here.

