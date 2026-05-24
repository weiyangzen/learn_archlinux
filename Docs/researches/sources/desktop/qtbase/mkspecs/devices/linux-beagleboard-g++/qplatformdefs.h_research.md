# Research: sources/desktop/qtbase/mkspecs/devices/linux-beagleboard-g++/qplatformdefs.h

Source group: `group-013760-b5bff7193521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-beagleboard-g++/qmake.conf`

### Purpose
Device mkspec for building Qt (and qmake projects) targeting BeagleBoard/BeagleBoard xM on Linux with a GCC cross-toolchain.

### Important symbols / configuration
- Build system baseline:
  - `MAKEFILE_GENERATOR = UNIX`
  - `CONFIG += incremental`
  - `QMAKE_INCREMENTAL_STYLE = sublib`
- Inherited base configs:
  - `include(../../common/linux.conf)`
  - `include(../../common/gcc-base-unix.conf)`
  - `include(../../common/g++-unix.conf)`
- Device/runtime defaults:
  - `load(device_config)`
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
  - `EGLFS_DEVICE_INTEGRATION = none` (force compiled-in/default EGLFS path, not plugin-specific integration)
- Cross-compiler tool overrides via `CROSS_COMPILE` prefix:
  - `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP`
- ARM tuning:
  - `COMPILER_FLAGS = -march=armv7-a -mtune=cortex-a8 -mfpu=neon -mthumb`
  - Applied to C/C++ flags; release adds `-O3`
- Link/runtime libs:
  - `QMAKE_LIBS += -lrt -lpthread -ldl`
- EGL/GLES/OpenVG wiring:
  - Include/lib dirs for EGL left empty (resolved externally)
  - `QMAKE_LIBS_EGL = -lEGL -lIMGegl -lsrv_um`
  - `QMAKE_LIBS_OPENGL_ES2 = -lGLESv2 ...`
  - `QMAKE_LIBS_OPENVG = -lOpenVG ...`
- ABI hint:
  - `DISTRO_OPTS += hard-float`
- Finalization:
  - `include(../common/linux_arm_device_post.conf)`
  - `load(qt_config)`

### Dependencies
- Relies on Qt mkspec common fragments and post-config include.
- Relies on `device_config` and `qt_config` feature loaders.
- Requires external cross-toolchain binaries matching `CROSS_COMPILE`.
- Assumes target graphics stack provides EGL/GLES/OpenVG libs (notably `IMGegl`/`srv_um`).

### Integration role
This file is the central target profile that translates generic Qt/qmake build logic into BeagleBoard-specific compiler, linker, ABI, and graphics settings for cross-compilation and runtime platform defaults.

### Risks / gotchas
- If `CROSS_COMPILE` is unset/mismatched, tool resolution fails.
- Hard-coded ARMv7/Cortex-A8/NEON/thumb flags can break on non-matching CPUs.
- `hard-float` must match toolchain/sysroot ABI.
- Empty EGL include/lib dirs mean sysroot/library discovery must be correct elsewhere.
- `-lIMGegl -lsrv_um` are vendor-specific; unavailable on many stacks.

### Study notes
- Good file to trace how Qt device mkspecs layer common config + device overrides.
- Compare with other `mkspecs/devices/*/qmake.conf` to see portability tradeoffs.
- `EGLFS_DEVICE_INTEGRATION = none` is intentional policy, not omission.

---

## FILE: `sources/desktop/qtbase/mkspecs/devices/linux-beagleboard-g++/qplatformdefs.h`

### Purpose
Minimal platform-definitions bridge for this device mkspec; delegates all platform macro/OS abstraction definitions to the generic Linux g++ platform defs.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Direct dependency on `mkspecs/linux-g++/qplatformdefs.h`.
- No local macro overrides in this file.

### Integration role
Acts as an alias/forwarder so this device-specific mkspec reuses standard Linux g++ platform definitions without duplication.

### Risks / gotchas
- Any behavioral differences must come from other mkspec files; not from this header.
- Changes in upstream `linux-g++/qplatformdefs.h` automatically affect this device.

### Study notes
- Confirms this device mkspec customizes toolchain/build flags in `qmake.conf`, not low-level platform header semantics.

