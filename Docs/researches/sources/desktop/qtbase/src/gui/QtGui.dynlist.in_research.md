# Research: sources/desktop/qtbase/src/gui/QtGui.dynlist.in

Source group: `group-014281-21befa032a0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/CMakeLists.txt`

- **Purpose:** Primary build manifest for QtGui module (`qt_internal_add_module(Gui)`), wiring core sources, plugin types, platform backends, optional features, resources, SIMD variants, and platform-specific link rules.
- **Important symbols/config:**
  - `QT_QPA_DEFAULT_PLATFORM` / `QT_QPA_PLATFORMS` default platform selection and cache forcing.
  - `QT_QPA_DEFAULT_PLATFORM_NAME` compile define exported into code.
  - `qt_internal_extend_target(Gui CONDITION ...)` as the main feature/platform gate mechanism.
  - `ELF_LINKER_DYNAMIC_LIST QtGui.dynlist.in` controls exported ELF symbols.
  - Vulkan generation path: custom command producing `qvulkanfunctions*.{h,cpp}` via `qvkgen`, or `touch` when Vulkan disabled.
- **Dependencies:** Strong coupling to `Qt::Core/CorePrivate`; optional external libs include OpenGL/GLES/EGL, X11/XCB/XKB, Vulkan headers, HarfBuzz, FreeType, PNG, DBus, GLib, RenderDoc, Apple frameworks, Windows D3D/DirectWrite/Direct2D libs, and bundled 3rdparty code (md4c, zlib, D3D12 allocator, pixman, ICC, etc.).
- **Integration role:** Consumes feature decisions from `configure.cmake`; embeds shader/resource assets; determines which backend/source sets become part of `QtGui` on each OS/feature profile.
- **Risks/oddities:**
  - `CMAKE_CXX_COMPILER_VESION` typo in one MinGW condition likely makes that condition ineffective.
  - `QT_FEATURE_standarditemmodel` source extension appears twice (possible duplication debt).
  - Highly branched conditions increase regression risk when changing feature names or platform guards.
  - Vulkan host-tool path resolution (`QT_HOST_PATH`/`QT_OPTIONAL_TOOLS_PATH`) is a common cross-build fragility point.
- **Study notes:** For behavior changes, trace from `QT_FEATURE_*` in `configure.cmake` to matching `qt_internal_extend_target` block here; pay attention to platform + feature conjunctions (especially XCB/EGL/OpenGL/Wayland).

## FILE: `sources/desktop/qtbase/src/gui/QtGui.dynlist.in`

- **Purpose:** ELF dynamic list template restricting exported C++ symbols from QtGui.
- **Important symbols/config:** Exposes only `QGuiApplication::notify(QObject*, QEvent*)` (with namespace placeholder substitution).
- **Dependencies:** Used by CMake via `ELF_LINKER_DYNAMIC_LIST`.
- **Integration role:** Part of ABI/symbol-visibility control for Unix-like ELF linkers.
- **Risks:** Signature or namespace-mangling changes to `notify` require this template to stay aligned, or symbol export/link behavior may break.
- **Study notes:** Treat this as linker ABI policy, not runtime logic.

## FILE: `sources/desktop/qtbase/src/gui/configure.cmake`

- **Purpose:** Configure-time feature system for QtGui: user inputs, package discovery, compile tests, feature toggles, summaries, and configure-time warnings/errors.
- **Important symbols/config:**
  - User input cache vars like `INPUT_freetype`, `INPUT_harfbuzz`, `INPUT_libpng`, `INPUT_libmd4c`, etc.
  - `qt_find_package(...)` for external deps and qmake metadata propagation.
  - `qt_config_compile_test(...)` probes (EGL/X11, OpenGL ES levels, XCB extensions, libinput hires wheel, DirectWrite/Direct2D, Wayland buffer paths, RenderDoc, etc.).
  - `qt_feature(...)` / `qt_feature_definition(...)` graph controlling `QT_FEATURE_*`.
  - Report entries that enforce hard constraints (e.g., OpenGL missing, invalid xcb/xkbcommon combination).
- **Dependencies:** Central dependency broker for graphics stack (OpenGL/EGL/Vulkan/Metal), text stack (FreeType/HarfBuzz/Fontconfig/md4c), window system stacks (X11/XCB/Wayland), and platform-specific input/backends.
- **Integration role:** Produces the feature matrix consumed by `src/gui/CMakeLists.txt` and downstream QPA/plugin subtrees.
- **Risks/oddities:**
  - Complex feature interdependencies can produce surprising cascades (e.g., disabling one low-level lib disables multiple GUI subsystems).
  - Multiple `... OR FIXME` placeholder conditions suggest technical debt/migration placeholders.
  - Misspelled helper var `plaform_graphics_libs` is consistent locally, but hurts maintainability.
  - Platform notes/warnings indicate intentionally unsupported or weakly tested combinations (notably XCB on Apple).
- **Study notes:** Debug build config failures by following order: `INPUT_*` -> `qt_find_package`/tests -> `qt_feature` conditions -> report entry messages.

## FILE: `sources/desktop/qtbase/src/gui/qt_cmdline.cmake`

- **Purpose:** Declares QtGui-specific configure command-line options and maps them to feature/input variables.
- **Important symbols/config:**
  - Enum options (`freetype`, `harfbuzz`, `libjpeg`, `libmd4c`, `libpng`, `opengl`) encode `no/qt/system` or OpenGL mode choices.
  - `qpa` and `default-qpa` map directly to `QT_QPA_PLATFORMS` / `QT_QPA_DEFAULT_PLATFORM`.
  - Alias option `opengl-es-2` maps to `opengl=es2`.
- **Dependencies:** Feeds values consumed in `configure.cmake` feature enable/disable logic and then in `CMakeLists.txt` target composition.
- **Integration role:** User-facing control surface for the QtGui configuration graph.
- **Risks:** Option presence does not guarantee effect unless corresponding `qt_feature` conditions are satisfied; mismatches between option names and downstream feature names can be subtle during maintenance.
- **Study notes:** When adding a new configurable GUI feature, this file is the CLI entry point that must align with `configure.cmake` inputs/features.

