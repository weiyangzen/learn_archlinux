# Research: sources/desktop/qtbase/examples/widgets/painting/gradients/CMakeLists.txt.shared

Source group: `group-013660-4b38a3e752ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/CMakeLists.txt`
- Purpose: CMake build/install definition for the Qt Widgets gradients example.
- Important symbols/configuration: `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(gradients ...)`, platform flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), `qt_add_resources` for shared UI assets and local source/help assets.
- Dependencies: Qt6 Core/Gui/Widgets; `painting_shared::painting_shared` target via `../shared/use_lib.cmake`; image assets under `../shared/images`.
- Integration role: Wires this example into Qt’s example/deployment flow, including install locations and generated deploy script.
- Risks: Relative paths to `../shared` are brittle if directory layout changes; resource list is manual and easy to desync from real files; dual source/resource embedding of `gradients.cpp` is intentional for “Show Source” behavior but can confuse maintainers.
- Study notes: Compare with `gradients.pro` to understand qmake↔CMake parity and migration choices.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/CMakeLists.txt.shared`
- Purpose: Qt Creator project-side setting file (XML), not a build script.
- Important symbols/configuration: `UseJunctionsForSourceAndBuildDirectories=false` and `UseGlobalSettings=false`.
- Dependencies: Qt Creator behavior (especially v15+ junction handling).
- Integration role: Ensures the example can resolve/access sibling `shared` directory in IDE-managed CMake builds.
- Risks: IDE-specific; easy to ignore in CLI builds; version-coupled to Qt Creator metadata schema (`Version=22`).
- Study notes: Treat as tooling workaround for developer UX, not runtime/build artifact.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/gradients.cpp`
- Purpose: Core implementation of gradient editor UI, rendering logic, presets/defaults, and signal-slot wiring.
- Important symbols/configuration:  
  - `ShadeWidget`: channel-specific shade strip with draggable `HoverPoints`; `ARGBShade` uses checkerboard + alpha fade composition.  
  - `GradientEditor::pointsUpdated()`: merges RGBA control points, sorts by X, samples per-channel colors, emits unified `QGradientStops`.  
  - `GradientWidget`: builds side panel (type/spread/presets/examples) and connects controls to renderer/editor.  
  - `GradientWidget::changePresetBy()`: maps `QGradient::Preset` to editable linear gradients and rescales geometry into widget space.  
  - `GradientRenderer::paint()`: builds `QLinearGradient`/`QRadialGradient`/`QConicalGradient` from hover points + stops + spread.
- Dependencies: `gradients.h`; `hoverpoints.h`; Qt Widgets/Gui types (`QPainter`, gradients, layouts, controls, `QMetaEnum`, `QTimer`); base class behavior from `ArthurFrame`.
- Integration role: Main behavior engine for the demo; consumes resource-embedded description/source and drives interactive painting.
- Risks:  
  - Geometry/state coupling to current widget size (defaults/preset mapping depend on runtime dimensions).  
  - `pointsUpdated()` returns early if `x/w > 1`, potentially dropping updates with out-of-range points.  
  - Assumes at least two hover points in renderer/editor paths.  
  - Manual channel extraction from pixel values is correct but opaque for newcomers.
- Study notes: Start reading from `GradientWidget` constructor (wiring), then `GradientEditor::pointsUpdated()`, then `GradientRenderer::paint()` for end-to-end data flow.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/gradients.h`
- Purpose: Class declarations for the demo’s editor, renderer, and top-level widget.
- Important symbols/configuration: `ShadeWidget::ShadeType`, slots for spread/type toggles, default/preset slot helpers, `GradientRenderer` inheriting `ArthurFrame`.
- Dependencies: `arthurwidgets.h`; forward-declared `HoverPoints`, `QRadioButton`; Qt meta-object system (`Q_OBJECT`, signals/slots).
- Integration role: Defines public interaction surface used by `main.cpp` and internal signal-slot contracts used across `gradients.cpp`.
- Risks: API exposes raw pointers for child widgets/hover points; safe in Qt parent ownership model but not modern C++ ownership style.
- Study notes: Use alongside `gradients.cpp` to map slot names to connected UI controls quickly.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/gradients.html`
- Purpose: End-user explanatory text shown in-demo (“What’s This”/description panel).
- Important symbols/configuration: Documents gradient types, color-table editing behavior, defaults, and named presets.
- Dependencies: Loaded via Qt resource path `:res/gradients/gradients.html`.
- Integration role: Runtime help content for educational framing of the example.
- Risks: Can drift from actual UI behavior if code changes (e.g., control labels/workflow).
- Study notes: Useful for validating intended UX semantics against implementation.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/gradients.pro`
- Purpose: Legacy qmake project definition for the same example.
- Important symbols/configuration: `SOURCES/HEADERS`, `include(../shared/shared.pri)`, `RESOURCES += gradients.qrc`, `QT += widgets`, install target path under Qt examples.
- Dependencies: qmake toolchain; shared example pri file.
- Integration role: Backward-compatible build path parallel to CMake.
- Risks: Dual build-system maintenance burden; qmake and CMake resource/dependency lists can diverge.
- Study notes: Useful for identifying historical/portable assumptions that predate Qt6 CMake-first setup.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/gradients.qrc`
- Purpose: Qt resource collection for local example assets.
- Important symbols/configuration: Prefix `/res/gradients`; embeds `gradients.cpp` and `gradients.html`.
- Dependencies: Qt resource system (`RCC`), consumed by runtime calls like `loadSourceFile(":res/gradients/gradients.cpp")`.
- Integration role: Enables shipping source/help text inside binary for demo introspection.
- Risks: If files renamed/moved, runtime “Show Source”/description features fail silently or at runtime.
- Study notes: Complements CMake `qt_add_resources`; check both in mixed build-system contexts.

### FILE: `sources/desktop/qtbase/examples/widgets/painting/gradients/main.cpp`
- Purpose: Application entry point and style/bootstrap setup.
- Important symbols/configuration: Creates `QApplication`, `GradientWidget`, applies shared `ArthurStyle` to widget tree, enables `WA_AcceptTouchEvents` on children, runs event loop.
- Dependencies: `gradients.h` (for `GradientWidget`, `ArthurStyle` transitively), Qt Widgets runtime.
- Integration role: Minimal host that instantiates and displays the example with consistent custom style behavior.
- Risks: Style object allocated with `new` and never explicitly deleted (typically process-lifetime acceptable in examples); touch attribute blanket application may be broader than needed.
- Study notes: Confirms example intent as interactive/touch-friendly demo, not just static rendering.

