# Research: sources/desktop/qtbase/mkspecs/devices/integrity-armv8-SA8155P/qplatformdefs.h

Source group: `group-013752-837a14ef61a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-SA8155P/qmake.conf`

**Purpose**
Defines a Qt `qmake` device mkspec for **INTEGRITY on ARMv8 Qualcomm SA8155P ADP**, including compiler/linker flags, EGLFS platform defaults, and required external include/lib paths.

**Important symbols / configuration**
- `load(device_config)` and `include(../../common/ghs-integrity-armv8.conf)` pull shared device/toolchain defaults.
- Toolchain flags:
  - `QMAKE_CFLAGS` sets many Green Hills-style options (`--signed_fields`, `--no_commons`, many `--diag_suppress`, exceptions).
  - `QMAKE_CXXFLAGS` extends C flags with C++ options (`--no_implicit_include`, template/link options, `--c++17`).
  - `QMAKE_LFLAGS += --thread_local_storage --exceptions`.
  - `-bigswitch` added to C/CXX/LINK flags.
  - `-DINTEGRITY` macro added to C/CXX flags.
- Qt platform selection:
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
  - `EGLFS_DEVICE_INTEGRATION = eglfs_openwfd`
- Required env vars with hard errors if missing:
  - `QC_MULTIMEDIA_INC_DIR`
  - `GL_INC_DIR`
  - `GL_LIB_DIR`
- Graphics libs:
  - `QMAKE_LIBS_EGL` appends a large Qualcomm/Adreno/OpenWFD/system library set.
  - `QMAKE_LIBS_OPENGL_ES2 += $${QMAKE_LIBS_EGL}` (reuses EGL lib list for GLES2).
- Ends with `load(qt_config)`.

**Dependencies**
- Common spec file: `../../common/ghs-integrity-armv8.conf`.
- qmake features: `device_config`, `qt_config`.
- Build environment variables above.
- Vendor libraries (Adreno/EGL/OpenWFD/etc.) and their corresponding library/include directories.

**Integration role**
Acts as the central build contract between QtBase and the SA8155P INTEGRITY toolchain/runtime stack, especially for EGLFS/OpenWFD graphics and vendor multimedia integration.

**Risks**
- Build is fragile to environment setup; missing env vars cause immediate failure.
- Long `--diag_suppress` list may hide meaningful compiler diagnostics.
- Heavy vendor-specific library coupling reduces portability and may break with SDK version drift.
- `QMAKE_LIBS_OPENGL_ES2` inheriting full EGL lib set may over-link or create link-order sensitivity.

**Study notes**
- Verify where `ghs-integrity-armv8.conf` defines compiler executable and base flags.
- Trace Qt EGLFS/OpenWFD plugin availability to ensure `eglfs_openwfd` exists in target build.
- Map each required env var to CI/toolchain provisioning scripts for reproducibility.


## FILE: `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-SA8155P/qplatformdefs.h`

**Purpose**
Thin wrapper platform header for this device mkspec; delegates platform definitions to shared INTEGRITY definitions.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`.
- Single include:
  - `#include "../../common/integrity/qplatformdefs.h"`

**Dependencies**
- Shared header at `mkspecs/common/integrity/qplatformdefs.h`.

**Integration role**
Keeps device-specific mkspec minimal while reusing canonical INTEGRITY platform macro/type/ABI definitions used by Qt’s low-level platform abstraction.

**Risks**
- Any behavioral/platform macro change in the shared common header affects this device immediately.
- Relative include path coupling can break if mkspec layout changes.

**Study notes**
- For actual platform behavior, inspect `common/integrity/qplatformdefs.h`; this file itself adds no custom overrides.

