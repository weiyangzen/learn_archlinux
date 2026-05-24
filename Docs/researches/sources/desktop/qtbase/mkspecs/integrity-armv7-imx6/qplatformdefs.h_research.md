# Research: sources/desktop/qtbase/mkspecs/integrity-armv7-imx6/qplatformdefs.h

Source group: `group-013807-0fc1619ab47f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/integrity-armv7-imx6/qmake.conf`

**Purpose**
- Defines a Qt `qmake` mkspec variant for INTEGRITY on ARMv7 i.MX6 targets, specializing build flags, default platform plugin, and graphics linkage.

**Important symbols / configuration**
- `include(../common/ghs-integrity-armv7.conf)`: inherits baseline Green Hills/INTEGRITY ARMv7 toolchain settings.
- `DEFINES += QT_STATICPLUGIN`: enables static plugin build behavior.
- `QT_QPA_DEFAULT_PLATFORM = eglfs`: sets EGLFS as default Qt Platform Abstraction backend.
- `EGLFS_DEVICE_INTEGRATION = eglfs_viv`: selects Vivante-specific EGLFS integration.
- `QMAKE_LIBS_EGL` / `QMAKE_LIBS_OPENGL_ES2`: explicitly links EGL/GLES and vendor/system libs (`EGL`, `GAL`, `VSC`, `GLSLC`, `GLESv2`, `fbdev`, `ivfs`).
- `QMAKE_CFLAGS` / `QMAKE_CXXFLAGS += -DINTEGRITY`: injects platform macro for C/C++ compilation.
- `QMAKE_INCDIR_*` / `QMAKE_LIBDIR_* = $$(GL_INC_DIR/GL_LIB_DIR)`: uses environment-provided GL include/lib paths.
- Comment notes OpenGL dependency ordering on `libEGL`.

**Dependencies**
- Common spec file: `../common/ghs-integrity-armv7.conf`.
- External environment variables: `GL_INC_DIR`, `GL_LIB_DIR`.
- Availability of listed target libraries in the INTEGRITY/i.MX6 SDK/runtime.

**Integration role**
- Acts as the platform/toolchain wiring point used by Qt’s build system for this target.
- Ensures Qt GUI stack resolves to EGLFS + Vivante path and links against board/vendor graphics stack.

**Risks**
- Missing or incorrect `GL_INC_DIR` / `GL_LIB_DIR` breaks include/library discovery.
- Library name/order mismatches can cause link failures (especially EGL/OpenGL dependency chains).
- `QT_STATICPLUGIN` may require plugin availability at link time; runtime plugin expectations differ from dynamic builds.
- Hardcoded EGLFS/Vivante choice may be invalid on non-matching hardware/software images.

**Study notes**
- Compare with sibling INTEGRITY mkspecs to identify what is i.MX6/Vivante-specific vs common.
- Verify where `eglfs_viv` plugin is built/packaged in this repo to confirm end-to-end platform support.
- Trace inherited settings in `ghs-integrity-armv7.conf` for compiler, linker, and sysroot defaults.

---

## `sources/desktop/qtbase/mkspecs/integrity-armv7-imx6/qplatformdefs.h`

**Purpose**
- Provides platform definitions entry point for this mkspec by delegating entirely to shared INTEGRITY platform defs.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`.
- Single include: `../common/integrity/qplatformdefs.h`.

**Dependencies**
- Shared header `../common/integrity/qplatformdefs.h` contains the actual platform macro/type/function definitions.

**Integration role**
- Keeps this target-specific mkspec aligned with common INTEGRITY platform behavior while preserving per-mkspec header location conventions expected by Qt build internals.

**Risks**
- Any behavioral/platform mismatch must be solved in the shared common header; this file has no local overrides.
- Path dependency is relative; refactors to mkspec layout could break include resolution.

**Study notes**
- Read the common included header to understand real POSIX/CRT/platform remaps used for INTEGRITY.
- Check whether other INTEGRITY target folders use identical forwarding headers, indicating deliberate centralization.

