# Research: sources/desktop/qtbase/mkspecs/devices/linux-arm-hisilicon-hix5hd2-g++/qplatformdefs.h

Source group: `group-013758-77cb0cd76d7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-arm-hisilicon-hix5hd2-g++/qmake.conf`

### Purpose
Device mkspec for cross-compiling Qt (`qtbase`) to a HiSilicon HiX5HD2 ARM target using `arm-linux-gnueabihf-` toolchain, Mali EGL/GLES stack, and eglfs integration.

### Important symbols / configuration
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared Linux device and ARM defaults.
- `QMAKE_INCDIR_POST`, `QMAKE_LIBDIR_POST`: appends host-side cross sys include/lib paths (`/usr/arm-linux-gnueabihf/...`).
- `QMAKE_LIBS += -lrt`: links POSIX realtime library.
- EGL/GLES path wiring:
  - `QMAKE_INCDIR_EGL += $$[QT_SYSROOT]/egl/include`
  - `QMAKE_LIBDIR_EGL += $$[QT_SYSROOT]/egl/lib`
  - GLES2 dirs inherit EGL dirs.
- GPU libs:
  - `QMAKE_LIBS_EGL += -lMali`
  - GLES2/OpenVG reuse EGL libs.
- ABI/CPU tuning:
  - `DISTRO_OPTS += hard-float`
  - `QMAKE_CFLAGS += -march=armv7-a -mcpu=cortex-a9 -mfpu=vfpv3-d16`
  - `QMAKE_CXXFLAGS += $$QMAKE_CFLAGS`
- `EGLFS_DEVICE_INTEGRATION = eglfs_mali`: selects preferred Qt eglfs backend for Mali.
- `load(qt_config)`: finalizes spec with Qt config loading.

### Dependencies
- External cross toolchain: `arm-linux-gnueabihf-*`.
- Sysroot content under `$$[QT_SYSROOT]`, especially `egl/include`, `egl/lib`.
- Mali userspace library (`libMali`).
- Shared Qt mkspec fragments in `mkspecs/devices/common/`.

### Integration role
Used by Qt configure via `-device linux-arm-hisilicon-hix5hd2-g++` and `-device-option CROSS_COMPILE=...`; drives compiler flags, include/lib resolution, and graphics backend selection for target builds.

### Risks / gotchas
- Hardcoded `/usr/arm-linux-gnueabihf/...` may mismatch non-Debian toolchain layouts.
- `-mcpu=cortex-a9` and `-mfpu=vfpv3-d16` are target-specific; wrong silicon variant can break runtime.
- `-lMali` assumes vendor binary blob presence/ABI compatibility in sysroot.
- `hard-float` ABI must match all target libraries (`gnueabihf` consistency).

### Study notes
- Compare with other Qt device mkspecs to see which values are inherited vs overridden.
- Verify how `EGLFS_DEVICE_INTEGRATION` maps to available Qt plugins at build/runtime.
- Track how `QT_SYSROOT` is resolved during configure/qmake phases.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-arm-hisilicon-hix5hd2-g++/qplatformdefs.h`

### Purpose
Delegates platform-level C/C++/POSIX macro definitions to the generic Linux g++ platform header.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- `mkspecs/linux-g++/qplatformdefs.h` provides the actual platform definitions.

### Integration role
Keeps this device spec lightweight by reusing Linux g++ defaults rather than maintaining a device-specific platformdefs variant.

### Risks / gotchas
- Any Linux-ARM-specific platformdefs divergence cannot be expressed here unless this file is extended later.
- Relative include path correctness depends on mkspec directory structure stability.

### Study notes
- If platform behavior differences appear, inspect upstream `linux-g++/qplatformdefs.h` first before changing device-level config.

