# Research: sources/desktop/qtbase/mkspecs/integrity-armv8-rcar/qplatformdefs.h

Source group: `group-013808-a47b8d91b0b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/integrity-armv8-rcar/qmake.conf`

- **Purpose**: qmake mkspec override for Qt builds targeting **INTEGRITY on ARMv8 R-Car**, specializing toolchain flags, platform defaults, and graphics linkage.
- **Important symbols/configuration**:
  - `include(../common/ghs-integrity-armv7.conf)`: reuses ARMv7 INTEGRITY baseline (toolchain/setup inheritance).
  - `DEFINES += INTEGRITY` and `DEFINES += __WINSCW__`: enables INTEGRITY-specific code paths and a compatibility define for R-Car EGL API parameter typing (per inline comment).
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`: default Qt platform plugin set to EGLFS (fullscreen/embedded graphics path).
  - `EGLFS_DEVICE_INTEGRATION = eglfs_rcar`: selects R-Car-specific EGLFS backend integration.
  - `QMAKE_LIBS_EGL`, `QMAKE_LIBS_OPENGL_ES2`, `QMAKE_LIBS_GUI`: explicit vendor/system libs for EGL/GLES2/GUI.
  - `QMAKE_CFLAGS/CXXFLAGS/LFLAGS += -bigswitch`: adds compiler/linker option consistently.
  - `QMAKE_INCDIR_*` and `QMAKE_LIBDIR_*` derived from env vars `GL_INC_DIR` and `GL_LIB_DIR` via `split(...)`.
- **Dependencies**:
  - Upstream mkspec: `../common/ghs-integrity-armv7.conf`.
  - Environment variables: `GL_INC_DIR`, `GL_LIB_DIR`.
  - R-Car/PowerVR-style libraries (`IMGegl`, `srv_um`, `pvrWSEGL_WM`, etc.) and INTEGRITY user libs (`mmgr_usr`, `wm_usr`, `prr_usr`).
- **Integration role**: acts as the platform binding layer between Qt’s generic build system and the specific INTEGRITY+R-Car graphics stack; ensures Qt GUI/OpenGL modules resolve correct headers/libs and runtime platform plugin defaults.
- **Risks**:
  - Hardcoded library names/order can break with SDK version drift.
  - `__WINSCW__` may unintentionally affect conditional compilation beyond intended EGL typing compatibility.
  - Reliance on external env vars may cause silent misconfiguration if unset/malformed.
  - Inheriting ARMv7 common config for ARMv8 assumes compatibility; edge ABI/toolchain differences could surface.
- **Study notes**:
  - Compare with sibling INTEGRITY/R-Car mkspecs to validate lib lists and flags.
  - Trace where `eglfs_rcar` integration plugin is implemented to confirm runtime coupling.
  - Verify whether `-bigswitch` is required for current Green Hills compiler versions.

## FILE: `sources/desktop/qtbase/mkspecs/integrity-armv8-rcar/qplatformdefs.h`

- **Purpose**: thin platform-definitions wrapper for this mkspec; delegates actual platform macros/types to shared INTEGRITY header.
- **Important symbols/configuration**:
  - Include guard: `QPLATFORMDEFS_H`.
  - Single include: `../common/integrity/qplatformdefs.h`.
- **Dependencies**:
  - Central shared file: `mkspecs/common/integrity/qplatformdefs.h` (real source of POSIX/platform mappings for Qt internals).
- **Integration role**: keeps this target-specific mkspec aligned with common INTEGRITY platform definitions while providing a per-mkspec include entry point expected by Qt build layout.
- **Risks**:
  - Any incompatibility for ARMv8 R-Car must be handled in shared common header or via other config; this file itself cannot localize fixes.
  - Path coupling to relative common header can break if mkspec layout changes.
- **Study notes**:
  - Review the referenced common `qplatformdefs.h` for actual syscall/type macro behavior.
  - Check whether any armv8-rcar-specific overrides are expected elsewhere (since none exist here).

