# Research: sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi2-g++/qplatformdefs.h

Source group: `group-013777-f3da743dab70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi2-g++/qmake.conf`

**Purpose**
- Device-specific qmake mkspec for Raspberry Pi 2 cross-builds in Qt (`qtbase`), defining toolchain flags, sysroot include/lib paths, graphics stack linkage, and platform integration defaults.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_arm_device_post.conf)`: pulls shared Linux device and ARM defaults.
- VideoCore paths under sysroot:
  - `QMAKE_LIBDIR_OPENGL_ES2`, `QMAKE_LIBDIR_EGL`, `QMAKE_LIBDIR_OPENVG` -> `$$[QT_SYSROOT]/opt/vc/lib`
  - `QMAKE_INCDIR_EGL` (+ vcos/vmcs_host subdirs) -> `$$[QT_SYSROOT]/opt/vc/include/...`
- Graphics libs:
  - `QMAKE_LIBS_EGL = -lEGL -lGLESv2`
  - `QMAKE_LIBS_OPENVG = -lEGL -lOpenVG -lGLESv2`
- Broadcom host interface:
  - `QMAKE_INCDIR_BCM_HOST`, `QMAKE_LIBDIR_BCM_HOST`, `QMAKE_LIBS_BCM_HOST = -lbcm_host`
- Linker runtime search assist:
  - `QMAKE_RPATHLINKDIR_POST += $$[QT_SYSROOT]/opt/vc/lib`
- CPU/ABI tuning:
  - `QMAKE_CFLAGS += -march=armv7-a ... -mfpu=neon-vfpv4 -mtune=cortex-a7 -mabi=aapcs-linux`
  - `QMAKE_CXXFLAGS = $$QMAKE_CFLAGS`
- Distro tags:
  - `DISTRO_OPTS += hard-float`, `deb-multi-arch`
- Preferred Qt eglfs backend:
  - `EGLFS_DEVICE_INTEGRATION = eglfs_brcm`
- `load(qt_config)` finalizes config loading.

**Dependencies**
- Qt mkspec common includes (`../common/*`).
- Sysroot content at `opt/vc` (Broadcom/VideoCore headers and libs).
- EGL/GLES/OpenVG and `bcm_host` libraries.
- qmake variable expansion (`$$[QT_SYSROOT]`, `$$QMAKE_*`).

**Integration role**
- Selected when building Qt/apps for Pi 2 via this device mkspec; drives compile/link behavior and runtime graphics integration (eglfs Broadcom path).

**Risks**
- Hardcoded `/opt/vc` assumes legacy Raspberry Pi userland layout; newer stacks may differ.
- CPU flags are tightly Pi2-specific; reuse on other ARM targets can miscompile or underperform.
- `eglfs_brcm` ties runtime to Broadcom backend; portability to KMS/GBM paths is limited.
- Missing/incorrect sysroot libs can surface as link or runtime EGL init failures.

**Study notes**
- Compare with other Raspberry Pi mkspecs (Pi3/Pi4, KMS/GBM variants) to track backend evolution.
- Validate how `DISTRO_OPTS` influences package/library resolution in Qt’s mkspec logic.
- Trace include order effects from `linux_device_pre.conf` and `linux_arm_device_post.conf` for override precedence.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-rasp-pi2-g++/qplatformdefs.h`

**Purpose**
- Minimal platform-definitions shim for this device mkspec; reuses generic Linux GCC platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Upstream `linux-g++/qplatformdefs.h` provides actual macro/type/platform behavior.

**Integration role**
- Keeps device mkspec aligned with standard Linux GCC platform definitions without duplication; device-specific behavior stays in `qmake.conf`.

**Risks**
- Any needed Pi2-specific platform macro adjustments are not present here; must come from shared Linux defs or elsewhere.
- Relative include path correctness is critical to mkspec directory structure consistency.

**Study notes**
- Review `linux-g++/qplatformdefs.h` to understand effective low-level platform macros used by this device target.


