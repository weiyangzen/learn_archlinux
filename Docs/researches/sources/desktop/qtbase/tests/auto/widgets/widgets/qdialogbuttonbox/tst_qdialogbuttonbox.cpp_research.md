# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/tst_qdialogbuttonbox.cpp

Source group: `group-016801-44309a22bc1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/.gitignore)
- **Purpose:** Ignores the built test executable `tst_qdialogbuttonbox` in this test directory.
- **Important config:** Single ignore entry, tightly scoped to this target name.
- **Dependencies/Integration:** Matches the test target declared in CMake; prevents local build artifacts from polluting source control.
- **Risks:** If target naming changes, ignore rule can drift and start tracking binaries.
- **Study notes:** Keep this aligned with `qt_internal_add_test(...)` target names.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/CMakeLists.txt)
- **Purpose:** Build definition for the `tst_qdialogbuttonbox` auto test.
- **Important symbols/configuration:**
  - Conditional standalone bootstrap when not in full Qt build (`QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`).
  - `qt_internal_add_test(tst_qdialogbuttonbox ...)` with source `tst_qdialogbuttonbox.cpp`.
  - Links `Qt::Gui`, `Qt::Widgets`, and `Qt::WidgetsPrivate`.
- **Dependencies:** Requires Qt test infra (`Qt6BuildInternals`, standalone test component) and private widgets API.
- **Integration role:** Registers this test into Qt’s test suite and enables both in-tree and standalone execution modes.
- **Risks:** Private library dependency (`Qt::WidgetsPrivate`) makes tests sensitive to internal refactors and non-public API changes.
- **Study notes:** Entry point for understanding how this test is compiled and which internal APIs it is allowed to exercise.

### [sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/tst_qdialogbuttonbox.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/widgets/widgets/qdialogbuttonbox/tst_qdialogbuttonbox.cpp)
- **Purpose:** Comprehensive behavioral regression suite for `QDialogButtonBox` constructors, button-role mapping, signal semantics, focus/default-button behavior, deletion/removal safety, and layout/orientation transitions.
- **Important symbols/configuration:**
  - Test class: `tst_QDialogButtonBox` (`Q_OBJECT`, `QTEST_MAIN`).
  - Uses data-driven tests (`*_data` + `QFETCH`) for many matrix cases.
  - Internal/private API usage under `QT_BUILD_INTERNAL`:
    - `QDialogButtonBoxPrivate`, `QObjectPrivate::get`, hidden/visible button internals.
  - Signal-order instrumentation via timestamps (`buttonClicked1TimeStamp`, `acceptTimeStamp`, etc.).
  - Bug-regression anchors: `QTBUG-45835`, `QTBUG-114377`, plus `task191642_default`.
- **Dependencies:**
  - Qt Test stack: `QTest`, `QSignalSpy`, async helpers (`QTRY_*`, `qWaitForWindowExposed`, `qWaitForWindowActive`).
  - Widgets/UI classes: `QDialogButtonBox`, `QPushButton`, `QDialog`, `QLineEdit`, layouts, style hints.
  - Platform/style behavior (`QStyle::SH_DialogButtonLayout`, Wayland skip, macOS conditional ordering).
- **Integration role:** Guards widget UX contracts that higher-level dialogs rely on:
  - Standard button creation and mapping consistency.
  - Correct `accepted/rejected/helpRequested/clicked` emission behavior and ordering.
  - Default/focus behavior in real dialogs with keyboard activation.
  - Stability when buttons are hidden, deleted, removed, or re-added.
- **Risks / fragility points:**
  - Platform-dependent behavior (Wayland skip, macOS ordering/layout strings).
  - Timing/event-loop sensitivity (`QTRY_*`, explicit waits).
  - Internal-only test paths gated by `QT_BUILD_INTERNAL`, so coverage differs by build mode.
  - String expectations vary by layout policy/localization context (mnemonic stripping handled).
- **Study notes:**
  - Start with constructor/add/remove/signal tests to understand public API invariants.
  - Then inspect default-focus tests (`automaticDefaultButton`, `initialFocus`) for keyboard UX rules.
  - Internal focus-navigation regression (`hideAndShowButton`) is key for tab-order issues but only in internal builds.

