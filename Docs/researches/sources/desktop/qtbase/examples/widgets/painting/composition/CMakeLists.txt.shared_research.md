# Research: sources/desktop/qtbase/examples/widgets/painting/composition/CMakeLists.txt.shared

Source group: `group-013658-50b4260e0ee8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/CMakeLists.txt`
- **Purpose**: CMake build/install definition for the Qt Widgets `composition` example.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core Gui Widgets)`
  - `qt_add_executable(composition ...)`
  - `set_target_properties(... WIN32_EXECUTABLE TRUE MACOSX_BUNDLE TRUE)`
  - Two `qt_add_resources(...)` blocks: shared UI assets under `/res`, example assets under `/res/composition`.
  - `qt_generate_deploy_app_script(...)` for platform deployment.
- **Dependencies**: Qt6 Core/Gui/Widgets, `painting_shared::painting_shared` target via `../shared/use_lib.cmake`.
- **Integration role**: Primary modern build path; wires source, resources, shared helper library, install layout, deploy scripting.
- **Risks**:
  - Resource paths are relative (`../shared/...`), fragile if directory layout changes.
  - Duplicate `radiobutton-on.png` and `radiobutton_on.png` may be intentional cross-naming but is easy to break.
  - Coexists with qmake files; drift risk between CMake and qmake definitions.
- **Study notes**: Compare with `composition.pro`/`composition.qrc` to see Qt’s transitional dual-build support.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/CMakeLists.txt.shared`
- **Purpose**: Qt Creator project metadata (XML), not a build script.
- **Important symbols/config**:
  - `UseJunctionsForSourceAndBuildDirectories=false`
  - `UseGlobalSettings=false`
- **Dependencies**: Qt Creator IDE behavior (especially v15+).
- **Integration role**: Ensures IDE build setup can still access sibling `../shared` directory.
- **Risks**: IDE-specific; ignored by CLI builds, so behavior may differ between Qt Creator and command-line workflows.
- **Study notes**: This file explains a tooling workaround, not runtime/build logic of the app itself.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/composition.cpp`
- **Purpose**: Implements UI controls and rendering behavior for demonstrating `QPainter` composition modes.
- **Important symbols/config**:
  - `animationInterval = 15ms` (comment says ~60 FPS; actual is ~66.7 FPS).
  - `CompositionWidget`: builds radio-button matrix of composition modes, sliders (hue/alpha), animation toggle, help/source buttons.
  - `CompositionRenderer` (`ArthurFrame` subclass): handles animation timer, image loading (`flower.jpg` + alpha channel), drawing base and source layers, mouse dragging.
  - Rendering pipeline:
    1. Build cached `m_base_buffer` once per size.
    2. `memcpy` into `m_buffer` each paint.
    3. Draw composited source circle with current mode.
- **Dependencies**: Qt Widgets, QPainter/QImage/QGradient APIs, `ArthurFrame` from shared example framework/resources.
- **Integration role**: Core demo logic linking UI signals to composition mode slots and renderer state updates.
- **Risks**:
  - `QDateTime::currentDateTime()` per frame for animation; simple but timing-jitter prone.
  - Manual `memcpy` assumes matching image format/size lifecycle correctness.
  - `nextMode()` is dead/commented logic; indicates unfinished or intentionally disabled feature.
- **Study notes**: Good reference for incremental repaint (`update(oldRect | newRect)`) and composition-mode experimentation.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/composition.h`
- **Purpose**: Declares controller widget and custom renderer class API/state.
- **Important symbols/config**:
  - `CompositionWidget` with many `QRadioButton*` members for each blend mode.
  - `CompositionRenderer : ArthurFrame` with `Q_PROPERTY` entries:
    - `circleColor`
    - `circleAlpha`
    - `animation`
  - Slot-per-mode setters directly map to `QPainter::CompositionMode_*`.
  - Timer/event/mouse overrides for animation and interaction.
- **Dependencies**: `arthurwidgets.h`, Qt event/painting/timer types.
- **Integration role**: Contract between UI controls (`CompositionWidget`) and rendering engine (`CompositionRenderer`).
- **Risks**:
  - `m_cycle_enabled` declared but unused.
  - `ObjectType` includes `Rectangle`, `Image` but only `Circle`/`NoObject` used.
- **Study notes**: Header shows intended extensibility beyond current implementation.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/composition.html`
- **Purpose**: In-app explanatory text for “What’s This”/description pane.
- **Important symbols/config**: Describes `Source`, `SourceOver`, Porter-Duff family.
- **Dependencies**: Loaded via `view->loadDescription(":res/composition/composition.html")`.
- **Integration role**: Educational context embedded in the demo UI.
- **Risks**: Static doc can drift from implemented options if modes/UI change.
- **Study notes**: Confirms tutorial/teaching intent of this example.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/composition.pro`
- **Purpose**: Legacy qmake project definition for same example.
- **Important symbols/config**:
  - `SOURCES += main.cpp composition.cpp`
  - `HEADERS += composition.h`
  - `include(../shared/shared.pri)`
  - `RESOURCES += composition.qrc`
  - `QT += widgets`
- **Dependencies**: qmake toolchain + shared example PRI infrastructure.
- **Integration role**: Alternative build path parallel to CMake.
- **Risks**: Feature/resource drift versus `CMakeLists.txt`.
- **Study notes**: Useful for understanding older Qt example packaging conventions.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/composition.qrc`
- **Purpose**: qmake-era resource collection for composition-specific files.
- **Important symbols/config**:
  - Prefix `/res/composition`
  - Includes `composition.cpp`, `composition.html`, `flower.jpg`, `flower_alpha.jpg`.
- **Dependencies**: Qt Resource System (RCC).
- **Integration role**: Provides runtime resource embedding when building via qmake.
- **Risks**: Resource list duplication with CMake `qt_add_resources`.
- **Study notes**: Including `composition.cpp` as a viewable resource supports “show source” in UI.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/flower.jpg`
- **Purpose**: Base image used as destination/background in composition demo.
- **Important symbols/config**: JPEG binary asset (not human-readable source).
- **Dependencies**: Loaded via `QImage(":res/composition/flower.jpg")`.
- **Integration role**: Visual substrate for blend mode demonstration.
- **Risks**: Asset replacement changes perceived blend behavior; image format/alpha assumptions matter.
- **Study notes**: Content-level analysis unavailable from binary dump.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/flower_alpha.jpg`
- **Purpose**: Alpha-mask image applied to `flower.jpg`.
- **Important symbols/config**: JPEG binary asset used by `m_image.setAlphaChannel(...)`.
- **Dependencies**: Loaded from `:res/composition/flower_alpha.jpg`.
- **Integration role**: Defines transparency profile for destination image before source compositing.
- **Risks**:
  - `setAlphaChannel` API usage can vary across Qt versions/deprecations.
  - JPEG is lossy; as alpha mask it may introduce soft/quantized edges.
- **Study notes**: Mask quality directly affects clarity of mode comparisons.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/composition/main.cpp`
- **Purpose**: Application entry point and style bootstrapping.
- **Important symbols/config**:
  - Creates `QApplication`.
  - Instantiates `ArthurStyle` and applies it to `CompositionWidget` and all child widgets.
  - Shows widget and runs `app.exec()`.
- **Dependencies**: Qt application loop, `ArthurStyle` from shared framework.
- **Integration role**: Connects shared example styling system to this demo at runtime.
- **Risks**:
  - Style object lifetime relies on scoped pointer in `main`; valid for app lifetime here, but pattern is subtle.
- **Study notes**: Explicit child style propagation ensures uniform look across nested controls.

