# Research: sources/desktop/qtbase/examples/widgets/painting/deform/CMakeLists.txt.shared

Source group: `group-013659-99befe8422ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/CMakeLists.txt`
- **Purpose:** CMake build/install definition for the `deform` Qt Widgets example.
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(deform ...)`, `WIN32_EXECUTABLE` + `MACOSX_BUNDLE`, dual resource bundles (`/res` shared assets, `/res/deform` local sources/docs), deploy script generation via `qt_generate_deploy_app_script`.
- **Dependencies:** Qt6 Core/Gui/Widgets; `painting_shared::painting_shared` target (from `../shared/use_lib.cmake` if not already present); many shared PNG assets.
- **Integration role:** Wires this example into Qt’s example infrastructure, including resource embedding and cross-platform app deployment/install behavior.
- **Risks:** Resource path coupling to `../shared` is brittle if directory layout changes; build fails if `painting_shared` setup is missing or altered.
- **Study notes:** Compare with `.pro` to see Qt’s qmake-to-CMake migration pattern and equivalent resource handling.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/CMakeLists.txt.shared`
- **Purpose:** Qt Creator project metadata override for CMake behavior.
- **Important symbols/configuration:** `UseJunctionsForSourceAndBuildDirectories=false`, `UseGlobalSettings=false`, `Version=22`.
- **Dependencies:** Qt Creator-specific XML format; no runtime app impact.
- **Integration role:** Prevents junction-based build/source mapping so the example can access sibling `shared` directory correctly.
- **Risks:** IDE-specific; easy to overlook in non-QtCreator workflows, causing environment mismatch.
- **Study notes:** Treat as tooling config, not build system logic.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/deform.pro`
- **Purpose:** Legacy qmake project definition for the same example.
- **Important symbols/configuration:** `SOURCES/HEADERS`, `SHARED_FOLDER=../shared`, `include(.../shared.pri)`, `RESOURCES += deform.qrc`, `QT += widgets`, install target path under Qt examples.
- **Dependencies:** qmake, shared `.pri` file, `deform.qrc`.
- **Integration role:** Backward compatibility for qmake-based builds and example packaging.
- **Risks:** Dual build-system maintenance drift vs CMake file.
- **Study notes:** Useful for mapping old `shared.pri` conventions to current CMake targets/resources.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/deform.qrc`
- **Purpose:** Qt resource collection for deform-specific files.
- **Important symbols/configuration:** Prefix `/res/deform`; embeds `pathdeform.cpp` and `pathdeform.html`.
- **Dependencies:** Qt RCC resource system.
- **Integration role:** Enables runtime loading of source/HTML from resource URLs (used by `loadSourceFile`/`loadDescription`).
- **Risks:** Embedding source code file increases binary size; resource path mismatch would break “show source”/description features.
- **Study notes:** Mirrors CMake `qt_add_resources` for the same payload.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/main.cpp`
- **Purpose:** App entry point and top-level widget/style setup.
- **Important symbols/configuration:** `-small-screen` CLI flag; `PathDeformWidget`; `ArthurStyle` applied to main widget and child widgets; fullscreen behavior on small-screen mode.
- **Dependencies:** `QApplication`, `PathDeformWidget`, `ArthurStyle` (from shared Arthur widgets layer).
- **Integration role:** Bootstraps renderer + controls UX mode and ensures consistent custom style across widget tree.
- **Risks:** Manual style propagation to child widgets can miss dynamically created widgets later.
- **Study notes:** Good example of mode-switching UI via command-line and style injection in Qt Widgets.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/pathdeform.cpp`
- **Purpose:** Core implementation of controls UI, deformation renderer, interaction, and animation loop.
- **Important symbols/configuration:**  
  - `PathDeformControls::layoutForDesktop/layoutForSmallScreen` build two control UIs.  
  - `PathDeformRenderer` state: radius/intensity/font/text, motion vectors, timers (`QBasicTimer`, `QElapsedTimer`).  
  - `lensDeform()` applies radial displacement to each `QPainterPath` element.  
  - `paint()` tiles text paths and draws cached lens overlay (`QImage`/`QPixmap` depending on `preferImage()`).
- **Dependencies:** Qt Widgets/Gui classes (`QPainterPath`, `QPainter`, `QMouseEvent`, `QScreen`, layouts, sliders/buttons/line edit), math helpers (`qSqrt`, `qRound`), `ArthurFrame` APIs (`preferImage`, description/source helpers).
- **Integration role:** Implements the actual demo behavior: editable text converted to vector paths, lens deformation animation, and small-screen control toggling.
- **Risks:**  
  - Per-frame path deformation over many elements can be CPU-heavy.  
  - Unicode “quick path” heuristic uses hardcoded range and may misclassify scripts.  
  - Timer intervals differ (`25ms` vs `10ms` on release), affecting frame pacing consistency.  
  - Pointer/mouse drag thresholds are tuned constants, may feel inconsistent across DPI/input types.
- **Study notes:** Focus on `setText()` (path generation strategy), `timerEvent()` (motion/bounce integration), and `lensDeform()` (mathematical deformation kernel).

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/pathdeform.h`
- **Purpose:** Public/class interface for renderer, controls, and wrapper widget.
- **Important symbols/configuration:**  
  - `Q_PROPERTY` set for `animated`, `radius`, `fontSize`, `intensity`, `text`.  
  - Signals: renderer `clicked()`, controls `okPressed()/quitPressed()`.  
  - Slots for parameter mutation (`setRadius`, `setFontSize`, `setText`, `setIntensity`, `setAnimated`).
- **Dependencies:** `arthurwidgets.h`, Qt timing/path types (`QBasicTimer`, `QElapsedTimer`, `QPainterPath`).
- **Integration role:** Defines how UI controls, style layer, and renderer communicate through Qt signals/slots and property bindings.
- **Risks:** State fields are mutable and tightly coupled; no explicit thread-safety (assumed GUI-thread only).
- **Study notes:** Header cleanly shows architectural separation: renderer engine vs control panel vs container widget.

## FILE: `sources/desktop/qtbase/examples/widgets/painting/deform/pathdeform.html`
- **Purpose:** Embedded explanatory text shown by the demo’s description feature.
- **Important symbols/configuration:** Documents `QPainterPath::addText()`, vector deformation concept, and radial-gradient lens rendering/caching.
- **Dependencies:** Loaded as Qt resource content.
- **Integration role:** In-app educational documentation complementing the interactive example.
- **Risks:** Narrative can drift from implementation details if code changes.
- **Study notes:** Aligns conceptually with code hotspots: `setText()`, `lensDeform()`, `generateLensPixmap()`.

