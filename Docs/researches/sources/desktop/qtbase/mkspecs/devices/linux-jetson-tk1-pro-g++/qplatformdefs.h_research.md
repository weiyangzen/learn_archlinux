# Research: sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-pro-g++/qplatformdefs.h

Source group: `group-013770-8256e40c30f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-pro-g++/qmake.conf`

### Purpose
Device mkspec for cross-compiling Qt to **Jetson TK1 Pro** on NVIDIA Vibrante Linux. It defines include/lib search paths, ARM tuning flags, EGLFS backend choice, and a custom sanity check for required SDK location.

### Important symbols / configuration
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`  
  Base Linux-device and ARM-device defaults are layered in first/last.
- `QMAKE_INCDIR_POST`  
  Adds:
  - `$${VIBRANTE_SDK_TOPDIR}/include`
  - `$$[QT_SYSROOT]/usr/include`
- `QMAKE_LIBDIR_POST` / `QMAKE_RPATHLINKDIR_POST`  
  Adds Vibrante target libs + sysroot lib dirs, including `arm-linux-gnueabihf` multilib paths.
- `DISTRO_OPTS += hard-float`  
  Declares hard-float ABI expectation.
- `COMPILER_FLAGS += -mtune=cortex-a15 -march=armv7-a -mfpu=neon-vfpv4 -DWIN_INTERFACE_CUSTOM`  
  Targets Cortex-A15/ARMv7 + NEON/VFPv4; also defines `WIN_INTERFACE_CUSTOM`.
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms_egldevice`  
  Selects EGLFS backend using KMS + EGLDevice/EGLStream path.
- `defineTest(qtConfSanitizeMkspec)` override  
  Replaces default sanitize behavior to enforce:
  - `VIBRANTE_SDK_TOPDIR` must be passed via `-device-option`
  - `deviceSanityCheckCompiler()` still runs.
- `load(qt_config)` finalizes config loading.

### Dependencies
- Qt mkspec infrastructure (`linux_device_pre.conf`, `linux_arm_device_post.conf`, qmake test functions).
- External Vibrante SDK layout (`include`, `lib-target`).
- Correct `QT_SYSROOT` and cross-toolchain alignment with hard-float ARMhf paths.

### Integration role
Acts as the board-specific glue between generic Qt ARM device logic and NVIDIA Vibrante SDK/sysroot conventions, especially for graphics stack selection (`eglfs_kms_egldevice`) and link-time path resolution.

### Risks
- Mis-set/missing `VIBRANTE_SDK_TOPDIR` hard-fails configure.
- ABI mismatch risk if toolchain/sysroot isn’t hard-float ARMhf-compatible.
- Library path precedence could accidentally mix host/target or incompatible sysroot variants.
- `X11 (untested)` note in comments signals potentially unvalidated runtime path.

### Study notes
- Compare with other Jetson mkspecs to see when `eglfs_kms_egldevice` vs other EGLFS backends are used.
- Trace `deviceSanityCheckCompiler()` in common mkspec logic to understand exact compiler validation.
- Verify why `-DWIN_INTERFACE_CUSTOM` is required for this platform branch.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-jetson-tk1-pro-g++/qplatformdefs.h`

### Purpose
Minimal platform-def header shim for this device mkspec; reuses standard Linux g++ platform definitions.

### Important symbols / configuration
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

### Dependencies
- Relies entirely on shared `linux-g++` `qplatformdefs.h` behavior (types/macros/system interface defs expected by Qt build logic).

### Integration role
Confirms this device does not need custom low-level platform-def overrides beyond the generic Linux g++ baseline.

### Risks
- If Jetson/Vibrante needs special libc/kernel interface macro changes, they are not handled here.
- Path coupling to `../../linux-g++/qplatformdefs.h` means tree layout changes could break include resolution.

### Study notes
- Check whether any Jetson-specific mkspecs provide custom `qplatformdefs.h`; if none do, this inheritance is intentional and stable.


