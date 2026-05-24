# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-aarch64/qplatformdefs.h

Source group: `group-013780-8538319d8477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-aarch64/qmake.conf`

### Purpose
Device mkspec for cross-building Qt on Raspberry Pi 4 (AArch64) with `qmake`, tuned for Raspberry Pi OS/Debian-style toolchains and GLES/EGL graphics stack.

### Important symbols / configuration
- `DISTRO_OPTS += deb-multi-arch`  
  Enables Debian multi-arch assumptions in Qt build logic.
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_device_post.conf)`  
  Wraps this spec with shared Linux device defaults/overrides.
- Graphics libs:
  - `QMAKE_LIBS_EGL += -lEGL`
  - `QMAKE_LIBS_OPENGL_ES2 += -lGLESv2 -lEGL`
- CPU flags:
  - `QMAKE_CFLAGS += -march=armv8-a`
  - `QMAKE_CXXFLAGS += $$QMAKE_CFLAGS`
- Platform integration:
  - `EGLFS_DEVICE_INTEGRATION = eglfs_kms` (Qt EGLFS via KMS backend)
- Link tuning:
  - `LINKER_FLAGS += -Wl,-O1 -Wl,--hash-style=gnu -Wl,--as-needed`
- `load(qt_config)` loads resolved Qt configuration state.

### Dependencies
- Relies on shared mkspec fragments in `../common/`.
- Expects EGL/GLES userspace libraries in sysroot/toolchain.
- Assumes AArch64 cross-compiler (example comment uses `aarch64-linux-gnu-` prefix).
- Coupled to Qt’s `eglfs_kms` plugin availability at build/runtime.

### Integration role
Acts as the device-specific pivot between generic Qt build system and Raspberry Pi 4 deployment target: compiler flags, link flags, graphics libs, distro behavior, and EGLFS backend selection.

### Risks
- Hardcoded `-march=armv8-a` may be too generic/specific depending on desired tuning and binary portability.
- `eglfs_kms` assumption can fail on systems using different display stacks/drivers.
- Missing/incompatible sysroot EGL/GLES libs will cause link/runtime failures.
- Debian multi-arch expectation may mismatch non-Debian rootfs setups.

### Study notes
- Compare with sibling Pi/device mkspecs to see deltas in GPU/display integration.
- Inspect `linux_device_pre.conf` / `linux_device_post.conf` to understand inherited defaults and possible overrides.
- Validate how `LINKER_FLAGS` here merge with toolchain defaults in full configure output.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi4-aarch64/qplatformdefs.h`

### Purpose
Minimal platform-definitions bridge for this device spec, reusing standard Linux GCC platform definitions.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Depends entirely on `mkspecs/linux-g++/qplatformdefs.h` for low-level platform/compiler defines.

### Integration role
Prevents duplication: device mkspec inherits canonical Linux/G++ platform behavior while keeping a device-local file expected by mkspec layout.

### Risks
- Any behavior change in upstream `linux-g++/qplatformdefs.h` propagates here automatically.
- No device-specific overrides are possible unless this file is expanded later.

### Study notes
- If debugging platform macro or syscall/stdio behavior, inspect the referenced `linux-g++/qplatformdefs.h` first.
- Treat this file as an alias/forwarder, not a customization point in current state.

