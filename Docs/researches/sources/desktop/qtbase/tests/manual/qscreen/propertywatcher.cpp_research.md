# Research: sources/desktop/qtbase/tests/manual/qscreen/propertywatcher.cpp

Source group: `group-017252-23aa70d1b656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qscreen/CMakeLists.txt`
- Purpose: Defines the manual test binary `qscreen` in Qt’s CMake build.
- Important symbols/config:
  - `qt_internal_add_manual_test(qscreen ...)`
  - Sources: `main.cpp`, `propertyfield.*`, `propertywatcher.*`
  - `NO_PCH_SOURCES main.cpp` because it intentionally does `#undef QT_NO_FOREACH`.
  - Links `Qt::Gui`, `Qt::Widgets`.
- Dependencies: Qt internal test macro + GUI/Widgets modules.
- Integration role: CMake-side build entry for this manual test.
- Risks: Legacy `Q_FOREACH` use in `main.cpp` requires special compile handling.
- Study notes: Compare with `qscreen.pro` for qmake parity/migration context.

### `sources/desktop/qtbase/tests/manual/qscreen/README`
- Purpose: Manual test procedure and platform behavior notes for validating `QScreen` property updates during real display changes.
- Important content:
  - Recommends live reconfiguration tools (`xrandr`, `arandr`, desktop control panels, macOS Displays, Windows display settings).
  - Explains Linux multi-output virtual-screen model vs separate X screens.
  - Notes app behavior: creates windows centered on screens; discusses `QWindow::setScreen()`/`DISPLAY`.
  - Calls out `physicalSize` const-ness and DPI discrepancies in rotation/virtual displays.
- Dependencies: Real OS display stack behavior (X11/macOS/Windows), not just Qt internals.
- Integration role: Operational guidance to exercise and interpret test output.
- Risks: Platform-specific assumptions can confuse results; behavior differs by X server topology.
- Study notes: Treat this as expected-behavior spec for interpreting `main.cpp` logic.

### `sources/desktop/qtbase/tests/manual/qscreen/main.cpp`
- Purpose: Main manual UI app for observing screen lifecycle, screen-change events, and screen-related property updates.
- Important symbols/config:
  - `MouseMonitor`: interactive label showing mouse screen, `topLevelAt()` probing, mouse grab lifecycle.
  - `ScreenPropertyWatcher : PropertyWatcher`: adds manual `virtualSiblings` field (not a Qt property, no notifier).
  - `ScreenWatcherMainWindow`: per-screen window; handles `QEvent::ScreenChangeInternal`, updates watcher subject/status.
  - `screenAdded`/`screenRemoved`: window creation/cleanup for dynamic screen topology.
  - Legacy `Q_FOREACH` usage (`foreach`) explains `QT_NO_FOREACH` undef handling.
- Dependencies: `PropertyWatcher`, `QApplication/QGuiApplication`, `QScreen`, `QWindow`, widgets/menu/status APIs.
- Integration role: Orchestrates the full manual test workflow and dynamic binding to `QScreen` instances.
- Risks:
  - Uses internal-ish event type `ScreenChangeInternal`, potentially backend-sensitive.
  - Mixed old/new connect styles and legacy foreach macros.
  - Manual test only; behavior depends on runtime display changes.
- Study notes: Focus on event flow: screen add/remove -> window subject assignment -> property field updates.

### `sources/desktop/qtbase/tests/manual/qscreen/propertyfield.cpp`
- Purpose: Implements a read-only line edit that tracks one QObject meta-property and highlights recent changes.
- Important symbols/config:
  - Constructor wires property notify signal (if present) to `propertyChanged()`.
  - `valueToString()` custom formatting for enum/double/size/sizef/rect.
  - `propertyChanged()` shows transition text (`old -> new`) and red text for ~1s after change.
- Dependencies: `QMetaProperty`, `QMetaMethod`, `QVariant`, `QElapsedTimer`, `QPalette`.
- Integration role: Per-property visualization unit used by `PropertyWatcher`.
- Risks:
  - Reads via meta-object system; non-readable/unusual types fall back to `toString()`.
  - Time-based change highlighting can obscure rapid successive changes.
- Study notes: Good reference for runtime property introspection + notify-signal wiring.

### `sources/desktop/qtbase/tests/manual/qscreen/propertyfield.h`
- Purpose: Declares `PropertyField` widget abstraction.
- Important symbols/config:
  - Slot: `propertyChanged()`.
  - Helper: `valueToString(QVariant)`.
  - State: subject pointer, last shown/current text, elapsed timer, cached default brush, `QMetaProperty`.
- Dependencies: `QLineEdit`, `QMetaProperty`, `QElapsedTimer`.
- Integration role: Public API consumed by `PropertyWatcher`.
- Risks: Stores raw `QObject*` subject (lifetime safety relies on surrounding ownership/disconnect behavior).
- Study notes: Pair with `.cpp` to understand change-diff UI semantics.

### `sources/desktop/qtbase/tests/manual/qscreen/propertywatcher.cpp`
- Purpose: Builds/refreshes a form view of all readable properties of a subject `QObject`.
- Important symbols/config:
  - `PropertyWatcher::setSubject(...)` rebuilds UI rows from `metaObject()->propertyCount()`.
  - RAII `UpdatesEnabledBlocker` disables updates while rebuilding to reduce repaint churn.
  - Adds manual `Update` button to force-refresh all `PropertyField`s.
  - Emits `updatedAllFields(this)` after refresh.
- Dependencies: Qt meta-object reflection, `QFormLayout`, `QPushButton`, `QLabel`, `PropertyField`.
- Integration role: Generic property-inspection container; `ScreenPropertyWatcher` extends it for screen-specific non-property data.
- Risks:
  - Full teardown/rebuild on subject change can be heavy with many properties.
  - `subjectDestroyed()` only logs; doesn’t null/reset UI state itself.
- Study notes: Central file for understanding UI composition and refresh lifecycle.

### `sources/desktop/qtbase/tests/manual/qscreen/propertywatcher.h`
- Purpose: Declares `PropertyWatcher` interface and signals/slots.
- Important symbols/config:
  - `setSubject(QObject*, annotation)` for retargeting watched object.
  - `updateAllFields()` slot and `updatedAllFields(PropertyWatcher*)` signal.
  - Accessors: `subject()`, `formLayout()`.
- Dependencies: `QWidget` + forward declarations (`QFormLayout`, `QLineEdit`).
- Integration role: Base abstraction enabling reusable property inspector behavior.
- Risks: Mutable subject without stronger ownership semantics; callers must handle object lifetime patterns.
- Study notes: Minimal API surface, with extension point via signal (used by `ScreenPropertyWatcher`).

### `sources/desktop/qtbase/tests/manual/qscreen/qscreen.pro`
- Purpose: qmake project definition for same manual app.
- Important symbols/config:
  - `QT += core gui widgets`
  - `CONFIG += console`
  - `TARGET = qscreen`, `TEMPLATE = app`
  - Source/header lists match core app files.
- Dependencies: qmake toolchain, Qt Core/Gui/Widgets modules.
- Integration role: Legacy/parallel build system entry alongside CMake.
- Risks: Drift risk vs `CMakeLists.txt` if one side changes and the other is not updated.
- Study notes: Useful for historical compatibility and cross-build verification.

