# Research: sources/desktop/qtbase/examples/widgets/animation/easing/CMakeLists.txt

Source group: `group-013593-3c27e3b9e0ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/CMakeLists.txt`
- **Purpose:** CMake build definition for the Qt Widgets `easing` example app.
- **Important symbols/config:** `project(easing LANGUAGES CXX)`, `find_package(Qt6 ... Core Gui Widgets)`, `qt_add_executable(...)`, `qt_add_resources(...)`, `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt 6 modules `Core`, `Gui`, `Widgets`; UI file (`form.ui`), resource image (`images/qt-logo.png`), source/header set.
- **Integration role:** Declares target packaging behavior (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), installation destinations, and deploy script installation for runnable example distribution.
- **Risks:** Resource path or UI/source list drift can break build/runtime loading; deploy script behavior varies by platform (`NO_UNSUPPORTED_PLATFORM_ERROR` suppresses hard failure on unsupported targets).
- **Study notes:** Compare with `easing.pro` to understand dual build-system maintenance (qmake + CMake) for the same example.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/animation.h`
- **Purpose:** Custom `QPropertyAnimation` subclass that supports alternate motion paths (linear vs circular).
- **Important symbols/config:** `Animation::PathType` enum (`LinearPath`, `CirclePath`), `setPathType(...)`, override `updateCurrentTime(int)`, members `m_path`, `m_pathType`.
- **Dependencies:** `QPropertyAnimation`, `QEasingCurve`, `QPainterPath`, Qt value conversion via `startValue()/endValue().toPointF()`.
- **Integration role:** Used by `Window` to animate `PixmapItem`’s `pos` property while still honoring selected easing curve.
- **Risks:** `setPathType` warns on invalid enum but still assigns; circle path is lazily cached and only rebuilt when path type changes (not directly when start/end values change); modulo math depends on non-negative duration handling logic.
- **Study notes:** Key behavior is custom progress remapping for circular path while preserving easing (`valueForProgress` then `pointAtPercent`).

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/easing.pro`
- **Purpose:** qmake project file for the same example.
- **Important symbols/config:** `QT += widgets`, `requires(qtConfig(listwidget))`, source/header/form/resource lists, install target path under Qt examples.
- **Dependencies:** Qt Widgets and listwidget feature availability; `easing.qrc`; `form.ui`.
- **Integration role:** Legacy/parallel build entrypoint for environments still using qmake.
- **Risks:** File lists must stay in sync with CMakeLists; feature gate (`requires(...)`) may skip build in constrained Qt configs.
- **Study notes:** Useful for understanding minimum module/features needed independent of CMake APIs.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/easing.qrc`
- **Purpose:** Qt resource collection embedding `images/qt-logo.png`.
- **Important symbols/config:** Single `<qresource>` with `<file>images/qt-logo.png</file>`.
- **Dependencies:** Image asset location relative to qrc file.
- **Integration role:** Enables runtime lookup via `:/images/qt-logo.png` in `window.cpp`.
- **Risks:** Path mismatch causes null pixmap and invisible/empty animated item.
- **Study notes:** Mirrors `qt_add_resources` entry in CMake; both must reference same asset path.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/form.ui`
- **Purpose:** Designer-authored widget layout for easing demo controls and preview canvas.
- **Important symbols/config:** `QListWidget` (`easingCurvePicker`), `QGraphicsView` (`graphicsView`), path radio buttons (`lineRadio`, `circleRadio`) grouped in `buttonGroup`, spin boxes (`periodSpinBox`, `amplitudeSpinBox`, `overshootSpinBox`) default disabled with `-1` values.
- **Dependencies:** `ui_form.h` generation via Qt UI tools; consumed by `Window::m_ui.setupUi(this)`.
- **Integration role:** Provides all UI elements wired by `window.cpp` signal-slot connections.
- **Risks:** Object name changes break compile-time member access in `ui_form.h` usage; spinbox defaults rely on runtime overwrite from `QEasingCurve dummy`.
- **Study notes:** Layout intentionally separates control panel and animation viewport; list widget uses icon mode for curve previews.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/main.cpp`
- **Purpose:** Application entrypoint.
- **Important symbols/config:** `QApplication app(argc, argv);`, `Window w;`, `w.resize(400, 400);`, `return app.exec();`.
- **Dependencies:** Qt Widgets application lifecycle and `Window` class.
- **Integration role:** Boots event loop and displays configured demo window.
- **Risks:** Minimal; fixed startup size may not reflect full designed UI dimensions from `.ui`.
- **Study notes:** Standard Qt Widgets main; all substantive behavior lives in `Window` and `Animation`.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/window.cpp`
- **Purpose:** Implements UI initialization, easing icon generation, animation setup, and runtime control reactions.
- **Important symbols/config:** `Window::Window`, `createEasingCurve(...)`, `createCurveIcons()`, `startAnimation()`, slots `curveChanged`, `pathChanged`, `periodChanged`, `amplitudeChanged`, `overshootChanged`.
- **Dependencies:** `Ui::Form`, `QGraphicsScene/QGraphicsView`, custom `Animation`, `QEasingCurve` enum/metaobject APIs, resource pixmap `:/images/qt-logo.png`.
- **Integration role:** Central orchestrator connecting UI controls to animation behavior and visualizing each easing curve as an icon.
- **Risks:** Assumes `QEasingCurve::Type` enum order aligns with list row indices; circle-path interpretation depends on `Animation`’s path construction from start/end rectangle; invalid/missing resource yields degraded demo output.
- **Study notes:** Notable technique: uses `QMetaEnum` to label curve types dynamically and excludes `Custom`; enables/disables parameter spin boxes based on curve family ranges.

### FILE: `sources/desktop/qtbase/examples/widgets/animation/easing/window.h`
- **Purpose:** Declares main demo window and animatable pixmap item type.
- **Important symbols/config:** `PixmapItem` with `Q_OBJECT` + `Q_PROPERTY(QPointF pos ...)`; `Window` slots and private helpers; members `m_ui`, `m_scene`, `m_item`, `m_anim`, `m_iconSize`.
- **Dependencies:** Generated `ui_form.h`, custom `animation.h`, Qt Widgets/Graphics classes.
- **Integration role:** Header-level contract tying designer UI, custom animation engine, and graphics item into one QWidget-based example.
- **Risks:** Raw pointers (`m_item`, `m_anim`) rely on Qt ownership/lifetime conventions; safe here but important when extending.
- **Study notes:** `Q_PROPERTY` on `PixmapItem` is the key enabler allowing `QPropertyAnimation` to drive position updates.

