# Research: sources/desktop/qtbase/mkspecs/devices/integrity-armv8-msm8996au/qplatformdefs.h

Source group: `group-013754-53872567652f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-msm8996au/qmake.conf`

**Purpose**
Defines a Qt `qmake` device mkspec for **INTEGRITY + ARMv8 + Qualcomm MSM8996AU (Snapdragon 820 Automotive)**, especially graphics stack setup (`eglfs` + OpenWFD) and required SDK/BSP environment bindings.

**Important symbols / configuration**
- `load(device_config)` and `load(qt_config)`: enters Qt’s device/config phases.
- `include(../../common/ghs-integrity-armv8.conf)`: imports shared compiler/toolchain defaults for GHS + INTEGRITY ARMv8.
- Platform selection:
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
  - `EGLFS_DEVICE_INTEGRATION = eglfs_openwfd`
- Required env vars validated with hard errors:
  - `INTEGRITY_BSP`, `INTEGRITY_DIR`, `QCLIBS_DIR`, `QC_MULTIMEDIA_INC_DIR`, `GL_INC_DIR`, `GL_LIB_DIR`
- Include/link setup:
  - Adds multimedia include dir to `QMAKE_INCDIR`
  - `QMAKE_LIBS_EGL` includes a large Qualcomm/Adreno/OpenWFD-oriented link list
  - `QMAKE_LIBS_OPENGL_ES2 += $${QMAKE_LIBS_EGL}`
  - EGL/ES2 include and lib dirs set from `GL_*` plus `QCLIBS_DIR/base` and `QCLIBS_DIR/multimedia/display`
- Toolchain flags:
  - `-DINTEGRITY` on C/C++
  - `-bigswitch` on C/C++/linker

**Dependencies**
- Qt mkspec framework (`device_config`, `qt_config`)
- Shared mkspec include: `ghs-integrity-armv8.conf`
- External BSP/SDK layout via env vars
- Qualcomm/Adreno/OpenWFD libraries named in `QMAKE_LIBS_EGL`

**Integration role**
Acts as the device-specific binding layer between QtBase build logic and a vendor RTOS graphics stack. It enforces environment readiness and wires Qt’s EGL/ES2 usage to Qualcomm-provided binaries and paths.

**Risks**
- Strong dependence on correct env vars; missing or stale values fail configuration immediately.
- Hardcoded vendor library set may be brittle across BSP/library revisions.
- Coupling ES2 libs directly to EGL list can over-link or mask needed separation if stack changes.
- `-bigswitch` is toolchain-specific; portability risk outside expected GHS context.

**Study notes**
- Compare with other `integrity-*` device mkspecs to identify reusable vs chipset-specific link requirements.
- Trace where `eglfs_openwfd` plugin expectations are validated in Qt configure/runtime.
- Verify which libraries are transitively required vs explicitly listed (possible cleanup target).


## `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-msm8996au/qplatformdefs.h`

**Purpose**
Thin forwarding header that selects common INTEGRITY platform definitions for this device mkspec.

**Important symbols / configuration**
- Include guard `QPLATFORMDEFS_H`
- Single include:
  - `../../common/integrity/qplatformdefs.h`

**Dependencies**
- Relies entirely on shared `common/integrity/qplatformdefs.h` for platform-specific low-level defs.

**Integration role**
Provides the device mkspec-local `qplatformdefs.h` entry point expected by Qt build structure while centralizing actual definitions in shared INTEGRITY common code.

**Risks**
- Any incompatibility is likely in the shared common header, not here.
- Relative include path dependency can break if directory structure changes.

**Study notes**
- Review the shared `common/integrity/qplatformdefs.h` to understand real ABI/system-call/file API mappings for this target.
- Confirm whether any device-specific overrides are intentionally absent for MSM8996AU.

