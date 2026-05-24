# Research: sources/desktop/qtbase/tests/manual/widgets/kernel/qtooltip/CMakeLists.txt

Source group: `group-017380-9da092d74077`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/qtooltip/CMakeLists.txt`

- **Purpose**
  - Defines a Qt manual test binary named `qtooltip` for tooltip behavior exploration.
- **Important symbols/config**
  - `qt_internal_add_manual_test(qtooltip ...)` marks this as a **manual** (not automated CI unit) test target.
  - `SOURCES`: `main.cpp`.
  - `LIBRARIES`: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`.
- **Dependencies**
  - Qt Widgets stack plus Qt Test utilities (`QTest::qWait` used in source).
- **Integration role**
  - CMake-side build entry for QtBase’s manual widget/kernel tooltip test.
  - Coexists with legacy qmake project (`qtooltip.pro`) during mixed build-system support.
- **Risks / caveats**
  - Internal macro (`qt_internal_add_manual_test`) implies tight coupling to Qt’s internal build infrastructure.
- **Study notes**
  - Compare with `.pro` file to confirm module parity during migration/maintenance.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/qtooltip/main.cpp`

- **Purpose**
  - Interactive/manual test app to inspect tooltip duration and style-hint timing behavior (wake/sleep delays) in Qt Widgets.
- **Important symbols/config**
  - `QToolTipTest : QProxyStyle`
    - Overrides `styleHint(...)` for:
      - `SH_ToolTip_WakeUpDelay`
      - `SH_ToolTip_FallAsleepDelay`
    - Runtime-adjustable via slots:
      - `setWakeTime(int)`
      - `setSleepTime(int)`
  - `TestDialog : QDialog`
    - Creates controls with varying tooltip durations.
    - `showSomeToolTips()` explicitly drives `QToolTip::showText(...)` with different timeout values and waits.
  - `main(...)`
    - Installs custom style globally via `QApplication::setStyle(style)`.
- **Dependencies**
  - Qt classes: `QApplication`, `QDialog`, `QToolTip`, `QLabel`, `QPushButton`, `QVBoxLayout`, `QProxyStyle`, `QSpinBox`.
  - `QTest::qWait` from `Qt::Test`.
  - Qt meta-object system (`Q_OBJECT`, `#include "main.moc"`).
- **Integration role**
  - Manual diagnostic harness for tooltip timing semantics across style hints, widget `toolTipDuration`, and direct `QToolTip::showText` calls.
  - Useful for regressions in tooltip lifecycle/timing UX.
- **Risks / caveats**
  - **Manual-only** and timing-dependent; not deterministic for CI.
  - Uses old `SIGNAL`/`SLOT` string syntax (less compile-time safety than function-pointer connects).
  - Potential UI quirk: `wakeLabel` is added to layout twice (likely accidental duplication).
  - `Q_ASSERT` checks only active in debug builds.
  - Global style replacement may affect all widgets in app, which is intended here but can mask per-widget behavior.
- **Study notes**
  - Distinguish three timing layers:
    - style hints (`wake/sleep`)
    - per-widget `setToolTipDuration`
    - explicit timeout in `QToolTip::showText`
  - Observe note in code: showing a new tooltip dismisses existing tooltip; impacts perceived duration tests.

---

### FILE: `sources/desktop/qtbase/tests/manual/widgets/kernel/qtooltip/qtooltip.pro`

- **Purpose**
  - Legacy qmake project file for the same manual tooltip test.
- **Important symbols/config**
  - `SOURCES = main.cpp`
  - `QT += widgets testlib`
- **Dependencies**
  - `widgets` and `testlib` modules mirror CMake target intent.
- **Integration role**
  - Alternative build path where qmake is used; keeps manual test buildable across toolchains.
- **Risks / caveats**
  - Dual build definitions (`CMakeLists.txt` + `.pro`) require synchronization to avoid drift.
- **Study notes**
  - Quick consistency check: module requirements align with CMake (`Qt::Widgets`, `Qt::Test`; GUI implied through widgets stack).

