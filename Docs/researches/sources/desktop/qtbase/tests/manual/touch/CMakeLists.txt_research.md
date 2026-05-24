# Research: sources/desktop/qtbase/tests/manual/touch/CMakeLists.txt

Source group: `group-017332-c98dcb987a44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/touch/CMakeLists.txt`
- **Purpose:** Defines the Qt manual test target `touch` in CMake-based builds.
- **Important symbols/configuration:** `qt_internal_add_manual_test(touch)` with sources `gestures.*`, `main.cpp`, `mainwindow.*`; links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
- **Dependencies:** Public GUI/widgets APIs plus private GUI API (`GuiPrivate`), indicating platform/input internals are exercised.
- **Integration role:** Build-system entry for the manual touch/gesture inspector app under `qtbase/tests/manual`.
- **Risks:** Private module dependency can break with internal API changes across Qt versions.
- **Study notes:** Compare with `touch.pro` to confirm parity between CMake and qmake source/module lists.

### FILE: `sources/desktop/qtbase/tests/manual/touch/gestures.cpp`
- **Purpose:** Implements gesture snapshot objects and rendering of completed gestures onto the test widget.
- **Important symbols/configuration:** `Gesture::fromQGesture()`, `PanGesture::draw()`, `SwipeGesture::draw()`, helper `drawArrow()`, `swipeDirectionAngle()`.
- **Dependencies:** `QGesture` subclasses, `QPainter`, widget coordinate mapping (`mapFromGlobal`).
- **Integration role:** Called by `TouchTestWidget::handleGestureEvent()` to convert runtime gesture events into drawable records (`GesturePtr` list).
- **Risks:**  
  - `fromQGesture()` casts `TapGesture`/`TapAndHoldGesture` to `QPanGesture*` via `static_cast`; this is type-unsafe and can cause undefined behavior.  
  - `PinchGesture` is explicitly not converted, so selected pinch gestures are not visualized.
- **Study notes:** Visual encoding is: red horizontal swipe direction, green vertical, blue raw swipe angle; hotspot fallback is widget rect center when gesture hotspot is absent.

### FILE: `sources/desktop/qtbase/tests/manual/touch/gestures.h`
- **Purpose:** Declares gesture abstraction hierarchy plus drawing helpers for points/ellipses.
- **Important symbols/configuration:** `Gesture` base class (`draw`, `fromQGesture`, `drawHotSpot`), `PanGesture`, `SwipeGesture`, aliases `GesturePtr`/`GesturePtrs`, inline `drawEllipse`/`fillEllipse`.
- **Dependencies:** `QGesture`, `QPainter`, `QSharedPointer`, `QList`.
- **Integration role:** Shared contract between gesture capture (`mainwindow.cpp`) and visualization (`gestures.cpp`).
- **Risks:** `Gesture` stores `m_type` but current implementation does not use it for behavior/validation; factory correctness depends entirely on switch logic.
- **Study notes:** Ownership is managed through `QSharedPointer`, preventing manual delete burden for stored gesture history.

### FILE: `sources/desktop/qtbase/tests/manual/touch/main.cpp`
- **Purpose:** App entrypoint; parses CLI options controlling logging, event filtering scope, touch acceptance, and gesture grabbing.
- **Important symbols/configuration:** Options like `--global`, `--ignore`, `--nogesturelog`, `--tap/--pan/--swipe`; globals populated: `optIgnoreTouch`, `optGestures`, `eventTypes`, `globalEventFilter`.
- **Dependencies:** `QApplication`, `QCommandLineParser`, `MainWindow` factory.
- **Integration role:** Configures global runtime behavior before creating first window; supports multi-window cleanup via `qDeleteAll(mainWindows)`.
- **Risks:** Extensive mutable global state makes behavior order-dependent and harder to reason about in future refactors/tests.
- **Study notes:** If no gesture flags are provided, default set includes tap/tap-hold/pan/pinch/swipe to ensure gesture grabbing + logging + visualization path is active.

### FILE: `sources/desktop/qtbase/tests/manual/touch/mainwindow.cpp`
- **Purpose:** Implements UI, event logging/filtering, touch-point/gesture rendering, counters, and platform-specific settings dialog.
- **Important symbols/configuration:**  
  - Globals definitions (`optIgnoreTouch`, `optGestures`, `eventTypes`, `mainWindows`, `globalEventFilter`).  
  - `eventBucket()` maps `QEvent::Type` to `MainWindow::LogBucket`.  
  - `EventFilter` throttles log flush to ~30Hz via `QTimer::singleShot(33, ...)` and emits bucket counters.  
  - `TouchTestWidget::event()` handles mouse/touch/gesture paths and touch accept/ignore behavior toggle.  
  - `MainWindow::createMainWindow()` wires either shared global filter (`--global`) or per-window filter.
- **Dependencies:** Qt Widgets stack, gesture/touch event types, `QPointingDevice` enumeration, optional Windows native interface (`QNativeInterface::Private::QWindowsApplication`).
- **Integration role:** Core of the manual diagnostic tool: displays incoming input events, visualizes touch/gesture traces, and offers runtime toggles for synthesis/gesture grabbing/touch acceptance.
- **Risks:**  
  - Shared global filter mode couples counters across all windows; reset in one window affects all.  
  - `setVisible()` connects `screenChanged` each call, potentially creating duplicate connections if visibility toggles repeatedly.  
  - Gesture visualization reliability is limited by factory issues in `gestures.cpp`.
- **Study notes:** Good performance hygiene for a manual test: batched log appends, capped log history (`5000` blocks), and selective event-type logging.

### FILE: `sources/desktop/qtbase/tests/manual/touch/mainwindow.h`
- **Purpose:** Declares data model (`Point`), global runtime knobs, `MainWindow`, `EventFilter`, `TouchTestWidget`, and optional Windows `SettingsDialog`.
- **Important symbols/configuration:** `PointType`, `EventTypeVector`, `MainWindow::LogBucket` (`Q_ENUM` for runtime/metaenum UI generation), signal/slot contracts for logging and per-bucket counts.
- **Dependencies:** Qt object model (`Q_OBJECT`, signals/slots), widgets/events, gesture declarations from `gestures.h`.
- **Integration role:** Public contract for app wiring done in `main.cpp` and implementations in `mainwindow.cpp`.
- **Risks:** Header-exposed globals increase coupling and make independent component testing harder.
- **Study notes:** `TouchTestWidget` explicitly owns runtime toggles (`drawPoints`, `acceptTouch`, `grabGestures`) that map directly to toolbar actions.

### FILE: `sources/desktop/qtbase/tests/manual/touch/touch.pro`
- **Purpose:** qmake build definition for the same manual test app.
- **Important symbols/configuration:** `TEMPLATE = app`, `QT = core gui gui-private widgets`, `CONFIG -= app_bundle`, matching source/header lists.
- **Dependencies:** Same module profile as CMake target, including private GUI API.
- **Integration role:** Legacy/parallel build entry for environments still using qmake in Qt test workflows.
- **Risks:** Dual build-system files can drift; mismatched source/module lists cause build inconsistency.
- **Study notes:** Current file appears aligned with CMake target contents, which reduces immediate drift risk.

