# Research: sources/desktop/qtbase/mkspecs/features/unix/no_direct_extern_access.prf

Source group: `group-013797-009714cd906c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/features/unix/bsymbolic_functions.prf`
- Purpose: Adds linker behavior for shared libraries to bind function references locally (`-Bsymbolic-functions` style) and optionally apply a dynamic symbol list.
- Important symbols/configuration: `dll` scope, `QMAKE_LFLAGS_SHLIB`, `QMAKE_LFLAGS_BSYMBOLIC_FUNC`, `QMAKE_DYNAMIC_LIST_FILE`, `QMAKE_LFLAGS_DYNAMIC_LIST`.
- Dependencies: Expects mkspec/toolchain variables to be pre-defined by platform/compiler mkspecs.
- Integration role: Applied during shared-library link flag assembly; affects exported symbol resolution semantics.
- Risks: Over-aggressive symbolic binding can break interposition/override patterns; dynamic-list path errors can produce link failures.
- Study notes: Check where `QMAKE_LFLAGS_BSYMBOLIC_FUNC` and `QMAKE_LFLAGS_DYNAMIC_LIST` are set for each Unix target.

### `sources/desktop/qtbase/mkspecs/features/unix/hide_symbols.prf`
- Purpose: Enables symbol visibility-hiding compiler/linker flags for C, C++, and linker stages.
- Important symbols/configuration: `QMAKE_CFLAGS_HIDESYMS`, `QMAKE_CXXFLAGS_HIDESYMS`, `QMAKE_LFLAGS_HIDESYMS`.
- Dependencies: Requires toolchain support for visibility flags (typically GCC/Clang-compatible).
- Integration role: Global hardening/ABI-surface reduction feature used by Unix builds.
- Risks: Missing explicit exports may hide required API symbols and break dynamic linking.
- Study notes: Pair with Qt export macros and version scripts to verify intended public ABI remains visible.

### `sources/desktop/qtbase/mkspecs/features/unix/largefile.prf`
- Purpose: Enables large-file support feature macros.
- Important symbols/configuration: Adds `DEFINES += _LARGEFILE64_SOURCE _LARGEFILE_SOURCE`.
- Dependencies: Relies on libc headers honoring these feature-test macros.
- Integration role: Compile-time ABI/API selection for 64-bit file operations on Unix-like systems.
- Risks: Macro mismatches across translation units can cause subtle ABI/behavior inconsistencies.
- Study notes: Validate whether `_FILE_OFFSET_BITS=64` is set elsewhere for full large-file model consistency.

### `sources/desktop/qtbase/mkspecs/features/unix/no_direct_extern_access.prf`
- Purpose: Disables direct external-data access optimizations to force safer access model for extern data symbols.
- Important symbols/configuration: Clang path uses `-fno-direct-access-external-data`; non-Clang path uses `-mno-direct-extern-access`.
- Dependencies: Compiler-family detection via `clang { ... } else { ... }`; flag availability varies by target/compiler.
- Integration role: Injected into C/C++ flags where relocation/visibility model needs indirect access.
- Risks: Unsupported flags on some compilers/architectures can fail builds; possible performance cost.
- Study notes: Confirm which Unix mkspecs include this feature and whether guards exist for unsupported toolchains.

### `sources/desktop/qtbase/mkspecs/features/unix/opengl.prf`
- Purpose: Selects OpenGL ES 2 vs desktop OpenGL include/lib settings based on Qt configuration.
- Important symbols/configuration: `qtConfig(opengles2)` branch, `QMAKE_INCDIR_OPENGL_ES2`/`QMAKE_LIBS_OPENGL_ES2` vs `QMAKE_INCDIR_OPENGL`/`QMAKE_LIBS_OPENGL`; `target_qt` controls `LIBS_PRIVATE` vs `LIBS`.
- Dependencies: Requires prior `qtConfig` result and platform-provided OpenGL paths/libs.
- Integration role: Central Unix OpenGL linkage feature for qmake projects.
- Risks: Incorrect config branch or libdir/lib names cause link/runtime failures; public vs private linkage choice affects downstream consumers.
- Study notes: Inspect calling `.pro`/feature chain to see when `target_qt` is active and how transitive linkage is intended.

### `sources/desktop/qtbase/mkspecs/features/unix/separate_debug_info.prf`
- Purpose: Splits debug symbols from built binaries and wires post-link steps/install metadata (Darwin and non-Darwin flows).
- Important symbols/configuration: Guards `have_target:!static` and `(darwin|!isEmpty(QMAKE_OBJCOPY))`; uses `QMAKE_DSYMUTIL`, `QMAKE_STRIP`, `QMAKE_OBJCOPY`; computes `QMAKE_TARGET_DEBUG_INFO`; rewrites `QMAKE_POST_LINK`; extends `INSTALLS`; appends `QMAKE_DISTCLEAN`.
- Dependencies: Requires `resolve_target` feature, platform tool availability, bundle metadata on macOS, and qmake install target conventions.
- Integration role: Build-pipeline post-link augmentation for symbol management, packaging, and debug-link association.
- Risks: Complex conditional logic can mis-handle bundles/paths; missing tools break post-link; post-link command chaining is brittle; platform-specific flags (e.g., QNX `-R.ident`) must match tool behavior.
- Study notes: This is a high-impact feature. Trace generated Makefile `QMAKE_POST_LINK` and install targets on each platform to verify exact command ordering and artifact paths.

### `sources/desktop/qtbase/mkspecs/features/unix/thread.prf`
- Purpose: Applies thread-related compile, include, link, and optional tool override settings.
- Important symbols/configuration: `QMAKE_CFLAGS_THREAD`, `QMAKE_CXXFLAGS_THREAD`, `QMAKE_INCDIR_THREAD`, `QMAKE_LIBS_THREAD`, `QMAKE_LFLAGS_THREAD`, and optional overrides `QMAKE_CC_THREAD`, `QMAKE_CXX_THREAD`, `QMAKE_LINK_THREAD`; also exports thread flags via `QMAKE_EXPORT_*`.
- Dependencies: Depends on mkspec-populated thread variables for target platform/runtime (e.g., pthread model).
- Integration role: Standard Unix threading feature enabling correct flags/libs and propagating them to consumers.
- Risks: Compiler/linker override vars can unexpectedly switch toolchain wrappers; missing thread libs/flags lead to unresolved symbols.
- Study notes: Verify whether this feature is implicitly enabled by `CONFIG += thread` in higher-level project templates.

### `sources/desktop/qtbase/mkspecs/features/unix/x11.prf`
- Purpose: Convenience feature enabling both X11 include and library subfeatures.
- Important symbols/configuration: `CONFIG *= x11lib x11inc`.
- Dependencies: Requires `x11lib.prf` and `x11inc.prf` feature files available in feature path.
- Integration role: Aggregator toggle for X11 build requirements.
- Risks: Implicitly pulls X11 deps even for targets that may not need full linkage/include setup.
- Study notes: `*=` avoids duplicate config entries; check where `CONFIG += x11` is injected in Qt modules/apps.

### `sources/desktop/qtbase/mkspecs/features/unix/x11inc.prf`
- Purpose: Adds X11 include directories and compile flags.
- Important symbols/configuration: `QMAKE_INCDIR_X11`, `QMAKE_CFLAGS_X11` applied to both C and C++ flags.
- Dependencies: Requires X11 development headers and correctly populated X11 flag variables.
- Integration role: Header/compile side of Unix X11 support.
- Risks: Misconfigured include/flags can conflict with system headers or fail on nonstandard X11 install prefixes.
- Study notes: Uses `QMAKE_CFLAGS_X11` for C++ too; confirm that this variable is intentionally language-agnostic.

### `sources/desktop/qtbase/mkspecs/features/unix/x11lib.prf`
- Purpose: Adds X11 library search paths and private link libraries.
- Important symbols/configuration: Optional `QMAKE_LIBDIR_X11` into `QMAKE_LIBDIR`; appends `QMAKE_LIBS_X11` to `LIBS_PRIVATE`.
- Dependencies: Requires X11 libs and correct linker flags from mkspec.
- Integration role: Link-time side of X11 support, kept private for Qt-internal targets.
- Risks: Private linkage may hide required transitive libs for some consumer build models.
- Study notes: Compare with modules that may need public X11 linkage and thus different `LIBS` placement.

### `sources/desktop/qtbase/mkspecs/features/unix/x11sm.prf`
- Purpose: Minimal feature that only adds X11 library directory path.
- Important symbols/configuration: `QMAKE_LIBDIR_X11` to `QMAKE_LIBDIR` when non-empty.
- Dependencies: Assumes some other feature handles actual X11 session-management libs.
- Integration role: Path-prep helper likely composed with additional SM/ICE-specific feature logic elsewhere.
- Risks: On its own, it does not link any libraries; consumers may assume it is sufficient and hit unresolved symbols.
- Study notes: Locate complementary feature(s) that add SM libs to understand why this file is intentionally minimal.

