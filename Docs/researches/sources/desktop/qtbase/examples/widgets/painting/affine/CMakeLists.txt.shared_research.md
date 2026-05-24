# Research: sources/desktop/qtbase/examples/widgets/painting/affine/CMakeLists.txt.shared

Source group: `group-013655-7a9f1ddb6620`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/examples/widgets/painting/affine/CMakeLists.txt`
- Purpose: CMake build/install definition for the Qt Widgets `affine` example.
- Important symbols/configuration: `project(affine)`, `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(affine ...)`, `set_target_properties(... WIN32_EXECUTABLE/MACOSX_BUNDLE)`, two `qt_add_resources` blocks (`/res` shared assets, `/res/affine` example assets), `qt_generate_deploy_app_script`.
- Dependencies: Qt6 Core/Gui/Widgets; `painting_shared::painting_shared` target via `../shared/use_lib.cmake`; image/text/source resources embedded into RCC.
- Integration role: Connects this example to the shared painting example infrastructure and packages runtime assets so `:res/...` lookups in code work.
- Risks: Relative path coupling to `../shared`; missing shared target/include breaks build; resource prefix mismatches would break runtime asset loading.
- Study notes: Resource layout directly explains runtime paths used in `xform.cpp` and source/description loading calls.

### `sources/desktop/qtbase/examples/widgets/painting/affine/CMakeLists.txt.shared`
- Purpose: Qt Creator project-side configuration to disable junction-based build/source directory handling.
- Important symbols/configuration: `UseJunctionsForSourceAndBuildDirectories=false`, `UseGlobalSettings=false`.
- Dependencies: Qt Creator IDE behavior, not compiler/linker behavior.
- Integration role: Ensures example can access sibling `../shared` directory reliably when opened in Qt Creator.
- Risks: IDE-only; easy to overlook in non-Qt Creator workflows.
- Study notes: This complements the relative-path usage in CMake/qmake files.

### `sources/desktop/qtbase/examples/widgets/painting/affine/affine.pro`
- Purpose: qmake-era build file equivalent for the same example.
- Important symbols/configuration: `SOURCES`, `HEADERS`, `QT += widgets`, `SHARED_FOLDER=../shared`, `include($$SHARED_FOLDER/shared.pri)`, `RESOURCES += affine.qrc`, install target path under Qt examples.
- Dependencies: qmake toolchain; shared example pri file.
- Integration role: Backward-compatible build path alongside CMake.
- Risks: Dual build-system drift (CMake vs qmake resources/deps may diverge).
- Study notes: Mirrors CMake intent but shared resources are pulled through shared.pri instead of explicit `qt_add_resources`.

### `sources/desktop/qtbase/examples/widgets/painting/affine/affine.qrc`
- Purpose: RCC manifest for affine-specific assets.
- Important symbols/configuration: Prefix `/res/affine`; files `xform.cpp`, `xform.html`, `bg1.jpg`.
- Dependencies: Qt resource system.
- Integration role: Enables runtime access for “show source”, description panel, and pixmap loading.
- Risks: Prefix/file mismatch would break `:res/affine/...` lookups.
- Study notes: Deliberately embeds `xform.cpp` as display content, not just build source.

### `sources/desktop/qtbase/examples/widgets/painting/affine/bg1.jpg`
- Purpose: Embedded JPEG asset used as transformable pixmap sample.
- Important symbols/configuration: Binary JPEG payload referenced as `:res/affine/bg1.jpg`.
- Dependencies: Qt image plugin support for JPEG decoding.
- Integration role: Input for `PixmapType` rendering path.
- Risks: Corrupt/missing asset degrades pixmap mode only; other modes still work.
- Study notes: No source-level metadata beyond being a bundled runtime resource.

### `sources/desktop/qtbase/examples/widgets/painting/affine/main.cpp`
- Purpose: App entry point and top-level widget/style initialization.
- Important symbols/configuration: `QApplication`, `XFormWidget`, shared `ArthurStyle` applied to root and all child widgets, touch events enabled on children.
- Dependencies: `xform.h`; style/frame classes from shared painting support (`ArthurStyle`).
- Integration role: Bootstraps UI and ensures consistent custom visual style with other Arthur painting examples.
- Risks: Manual style object lifetime relies on Qt parent/style ownership conventions; broad child iteration applies touch attr globally.
- Study notes: Minimal logic; all behavior is delegated to `XFormWidget`/`XFormView`.

### `sources/desktop/qtbase/examples/widgets/painting/affine/xform.cpp`
- Purpose: Core demo logic and rendering for affine transforms on vector art, pixmap, and text, plus control-panel UI wiring.
- Important symbols/configuration:  
  - `XFormView`: transformation state (`m_rotation`, `m_scale`, `m_shear`), mode enum, control points via `HoverPoints`, timer-driven animation.  
  - Rendering methods: `drawVectorType`, `drawPixmapType`, `drawTextType`.  
  - Interaction methods: `updateControlPoints`, slider adapters (`changeRotation/Scale/Shear`), `wheelEvent`, `reset`, `setAnimation`.  
  - `XFormWidget`: constructs full side panel (sliders/radios/buttons/text), signal-slot graph, source/description loading.
- Dependencies: `ArthurFrame`/Arthur example framework, `HoverPoints`, Qt Widgets/Painter stack, resource files (`:res/affine/bg1.jpg`, `xform.cpp`, `xform.html`).
- Integration role: Main functional implementation of the example; demonstrates geometric transforms and UI-driven state synchronization.
- Risks:  
  - `timerEvent` uses static increment variables shared across instances.  
  - Very large hand-authored vector path block is hard to maintain/review.  
  - Transform order is intentional and sensitive; small changes can alter visual semantics significantly.  
  - `setUpdatesEnabled(false/true)` around signal emissions can hide repaint timing issues if modified.
- Study notes: Best read in three passes: event/state flow, transform math order, then vector path payload (treat payload as data, not logic).

### `sources/desktop/qtbase/examples/widgets/painting/affine/xform.h`
- Purpose: Declarations for transform view and composite widget.
- Important symbols/configuration: `XFormView` properties (`Q_PROPERTY` for type/animation/shear/rotation/scale/text/pixmap), signals for slider sync (`rotationChanged`, `scaleChanged`, `shearChanged`), enum `XFormType`, timer/wheel overrides.
- Dependencies: `arthurwidgets.h`, `QBasicTimer`, `QPolygonF`, forward-declared `HoverPoints`, `QLineEdit`.
- Integration role: Defines the public API surface for designer/property systems and signal-slot integration used in `xform.cpp`.
- Risks: Property semantics depend on consistent signal/update behavior in implementation; no explicit range enforcement in setters (ranges enforced mainly by UI/input paths).
- Study notes: Header cleanly exposes demo model: interactive control points + affine parameters + rendering mode.

### `sources/desktop/qtbase/examples/widgets/painting/affine/xform.html`
- Purpose: End-user instructional text shown via `ArthurFrame` description UI.
- Important symbols/configuration: Explains drag handles, rotation, scaling, shear controls.
- Dependencies: Loaded from Qt resources (`:res/affine/xform.html`).
- Integration role: In-app help tied to “What’s This?”/description features.
- Risks: Documentation can drift from behavior if UI interactions change.
- Study notes: Useful quick map of intended UX before reading code paths.

