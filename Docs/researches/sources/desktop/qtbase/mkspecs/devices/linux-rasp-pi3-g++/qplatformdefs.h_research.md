# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-g++/qplatformdefs.h

Source group: `group-013778-e17e04d6b81b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-g++/qmake.conf`

**Purpose**
- Device mkspec for building Qt on Raspberry Pi 3 with Broadcom `/opt/vc` graphics stack, while still including common Linux device pre/post settings.
- Balances two environments: modern Yocto sysroots (`egl.pc` via pkg-config) and older/Raspbian-style static paths.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared cross-device and ARM defaults.
- `QMAKE_RPATHLINKDIR_POST += $$[QT_SYSROOT]/opt/vc/lib`: adds sysroot vc lib path for link-time resolution (noted as required by EGL config test).
- Broadcom path variables:
  - `VC_LIBRARY_PATH = /opt/vc/lib`
  - `VC_INCLUDE_PATH = =/opt/vc/include`
  - `VC_LINK_LINE = -L=$${VC_LIBRARY_PATH}`
- Graphics lib/include wiring:
  - `QMAKE_LIBDIR_OPENGL_ES2`, `QMAKE_LIBDIR_EGL`, `QMAKE_LIBDIR_OPENVG` -> vc lib dir.
  - `QMAKE_INCDIR_EGL` includes vc headers plus `vcos/pthreads` and `vmcs_host/linux`.
  - `QMAKE_LIBS_OPENGL_ES2 = ... -lGLESv2`
  - `QMAKE_LIBS_EGL = ... -lEGL -lGLESv2` (explicit GLESv2 due to EGL refs).
- BCM host:
  - `QMAKE_LIBDIR_BCM_HOST`, `QMAKE_INCDIR_BCM_HOST`, `QMAKE_LIBS_BCM_HOST = -lbcm_host`
- CPU tuning:
  - `QMAKE_CFLAGS = -march=armv8-a -mtune=cortex-a53 -mfpu=crypto-neon-fp-armv8`
  - `QMAKE_CXXFLAGS = $$QMAKE_CFLAGS`
- Distro flags:
  - `DISTRO_OPTS += hard-float`
  - `DISTRO_OPTS += deb-multi-arch`
- Platform integration:
  - `EGLFS_DEVICE_INTEGRATION= eglfs_brcm`
- `load(qt_config)` finalizes config loading.

**Dependencies**
- Relies on Qt common mkspec fragments and qmake variable semantics.
- Runtime/link-time dependency on Broadcom userspace stack in `/opt/vc` (`libEGL`, `libGLESv2`, `libbcm_host`).
- Assumes ARMv8/Cortex-A53 target characteristics.

**Integration role**
- Acts as the central per-device toolchain/graphics binding for Qt build system on RPi3.
- Supplies include/lib dirs and linker flags used by Qt modules/tests needing EGL/GLES/BCM.
- Selects `eglfs_brcm` backend for EGLFS.

**Risks**
- Hardcoded `/opt/vc` paths can break on systems using Mesa/KMS-only stacks or different sysroot layout.
- CPU flags may be invalid for non-RPi3 ARM targets.
- Mixed pkg-config/static-path strategy can cause duplicated or conflicting link/include flags.
- `VC_INCLUDE_PATH = =/opt/vc/include` unusual `=` prefix is intentional qmake style in this file, but easy to misread/mis-edit.

**Study notes**
- Compare with other device mkspecs (e.g., newer Pi/KMS variants) to understand migration from Broadcom legacy stack.
- Trace how `EGLFS_DEVICE_INTEGRATION` maps to plugin selection at Qt runtime/build time.
- Verify how qmake interprets `=`-prefixed paths and `-L=` forms in cross/sysroot contexts.

---

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi3-g++/qplatformdefs.h`

**Purpose**
- Thin platform-definitions bridge for this device spec; reuses generic Linux g++ platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Directly depends on `mkspecs/linux-g++/qplatformdefs.h` for actual macro/type/platform definitions.

**Integration role**
- Keeps device-specific mkspec complete while delegating low-level platform ABI/CRT/file API definitions to the standard Linux g++ layer.
- Minimizes divergence from upstream Linux behavior.

**Risks**
- Any needed Raspberry-Pi-specific platform-def overrides are absent here; all behavior is inherited.
- Path coupling: relative include path must remain valid if mkspec layout changes.

**Study notes**
- If platform behavior issues appear, inspect the referenced `linux-g++/qplatformdefs.h` first, not this file.
- This file indicates intentional reuse rather than customization.

