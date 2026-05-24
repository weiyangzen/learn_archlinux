# Research: sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/tst_qabstractitemview.cpp

Source group: `group-016736-7b478fd81467`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qabstractitemview` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qabstractitemview`.
- **Dependencies:** Tied to local build artifact naming from Qt test build rules.
- **Integration role:** Keeps generated test binary out of VCS noise for this specific auto-test target.
- **Risks:** If build output name changes, ignore rule may become stale and artifacts may leak into status.
- **Study notes:** Verify whether out-of-source builds make this mostly legacy; still useful for in-tree builds.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/BLACKLIST`
- **Purpose:** Declares known failing/skipped test cases on specific platforms/environments.
- **Important symbols/configuration:**  
  - `focusNextOnHide` -> `wayland`  
  - `selectionAutoScrolling` -> `wayland`  
  - `testDialogAsEditor` -> `xcb ubuntu-24.04 # QTBUG-129516`
- **Dependencies:** Consumed by Qt test infra to suppress expected failures in CI/platform matrices.
- **Integration role:** Stabilizes CI by quarantining environment-specific regressions while bugs remain open.
- **Risks:** Can hide regressions if entries become outdated; requires periodic revalidation and bug tracking hygiene.
- **Study notes:** Cross-check these entries against current bug status and remove when fixed.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qabstractitemview` auto-test target.
- **Important symbols/configuration:**  
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` with `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.  
  - Test target via `qt_internal_add_test(tst_qabstractitemview ...)`.  
  - Source: `tst_qabstractitemview.cpp`.  
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies:** Uses private Qt modules/APIs, so this test is tightly coupled to Qt internals and not just public ABI.
- **Integration role:** Entry point for building/running this itemview regression suite in Qt’s test system.
- **Risks:** Private library linkage increases churn sensitivity across internal refactors.
- **Study notes:** Private deps signal these tests validate behavior not directly exposed through stable public APIs.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/qtlogo.png`
- **Purpose:** Binary PNG asset (likely test resource/artifact for UI-related scenarios).
- **Important symbols/configuration:** 64x64 RGBA PNG (from header metadata).
- **Dependencies:** Potentially referenced by tests/resources; no direct usage shown in provided text.
- **Integration role:** Ancillary data file in the test directory, probably for visual/model item payload scenarios.
- **Risks:** Unused assets can accumulate; if referenced implicitly, missing resource registration can cause silent test drift.
- **Study notes:** Confirm whether this file is actually loaded by `tst_qabstractitemview.cpp` or related `.qrc` files.

### FILE: `sources/desktop/qtbase/tests/auto/widgets/itemviews/qabstractitemview/tst_qabstractitemview.cpp`
- **Purpose:** Large Qt Widgets auto-test suite for `QAbstractItemView` behavior, focused on regressions, selection semantics, editing lifecycle, focus/activation, drag interactions, scrolling, and input method handling across view types.
- **Important symbols/configuration:**  
  - Test class: `tst_QAbstractItemView` with extensive `private slots` test cases.  
  - Helper/fixture classes: `GeometriesTestView`, `MyAbstractItemDelegate`, `DialogItemDelegate`, `TestModel`, `StateChangeDelegate`, `ScrollModeProxyStyle`, `SetSelectionTestView`, `EditorItemDelegate`, `SpinBoxDelegate`, templated `DragRecorderView`.  
  - Utility: `moveCursorAway()` to avoid accidental hover/cursor effects (notably macOS behavior note).  
  - Data-driven tests: multiple `_data()` methods with `QTest::addRow` tables for permutations.  
  - Platform gating/skips: capability checks via `QPlatformIntegration::WindowActivation`, explicit Wayland skip in one case, compile-time exclusions for disabled DnD tests.
- **Dependencies:**  
  - Core Qt test stack: `QTest`, `QSignalSpy`, `QTRY_*`, `QTEST_MAIN`.  
  - Qt Widgets item-view ecosystem: `QListView/QTableView/QTreeView/QHeaderView`, delegates, models, proxy models, scrollbars/scroller.  
  - Private APIs: `qguiapplication_p.h`, `qabstractitemview_p.h`, `qapplication_p.h`, `Qt::TestPrivate` helpers.
- **Integration role:**  
  - Serves as a regression net for many historical bugs (`QTBUG-*`, `task*` tests).  
  - Exercises public API contracts plus internal state transitions that are hard to validate externally.  
  - Anchors cross-platform behavior expectations while documenting known exceptions via skips/blacklist.
- **Risks:**  
  - GUI/event timing flakiness (mouse/keyboard synthesis, focus, window activation, scroller gestures).  
  - Platform/window-manager variance (Wayland/X11/macOS/Windows differences).  
  - Heavy reliance on private internals increases fragility during refactors.  
  - Some tests intentionally disabled (`#if 0` DnD block), leaving partial coverage gaps.
- **Study notes:**  
  - Prioritize understanding clusters: selection engine (`selectionCommand`, `mouseSelection`), editor lifecycle (`setItemDelegate`, `removeIndexWhileEditing`, IME tests), and focus restoration (`checkFocusAfterActivationChanges`, `focusNextOnHide`).  
  - The file doubles as behavioral documentation for nuanced selection and edit-trigger rules.  
  - For debugging failures, map to capability checks and backend (`wayland/xcb`) first before assuming logic regression.

