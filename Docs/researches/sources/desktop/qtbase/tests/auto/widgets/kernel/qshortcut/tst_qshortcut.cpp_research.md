# Research: sources/desktop/qtbase/tests/auto/widgets/kernel/qshortcut/tst_qshortcut.cpp

Source group: `group-016765-21998344a886`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qshortcut/.gitignore`
- **Purpose:** Ignore local test binary artifact `tst_qshortcut` from this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qshortcut`.
- **Dependencies:** None.
- **Integration role:** Keeps build outputs out of source control for this specific test target.
- **Risks:** If build output names change, stale binaries may stop being ignored.
- **Study notes:** Standard per-test `.gitignore`; low maintenance.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qshortcut/BLACKLIST`
- **Purpose:** Mark a platform-specific exclusion.
- **Important symbols/configuration:** Section `[windowShortcut]` with `wayland`.
- **Dependencies:** Qt test blacklist mechanism.
- **Integration role:** Prevents known-failing behavior on Wayland from failing CI for that test case.
- **Risks:** Can hide regressions if left indefinitely; needs periodic revalidation.
- **Study notes:** Consistent with many in-code `QSKIP` guards for Wayland in this suite.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qshortcut/CMakeLists.txt`
- **Purpose:** Define build/test targets for `QShortcut` widget tests.
- **Important symbols/configuration:**
  - `qt_internal_add_test(tst_qshortcut)` builds from local `tst_qshortcut.cpp`.
  - `qt_internal_add_test(tst_qguishortcut_with_qapplication)` reuses GUI test source `../../../gui/kernel/qshortcut/tst_qshortcut.cpp` with `DEFINES tst_QShortcut=tst_QGuiShortcutWithQApplication`.
  - Links both public and private Qt modules: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`, `Qt::WidgetsPrivate`.
- **Dependencies:** Qt internal test infra (`Qt6BuildInternals`, standalone test component), private Qt APIs.
- **Integration role:** Bridges widget-layer shortcut behavior and GUI-layer shortcut coverage under a QApplication-backed setup.
- **Risks:** Private library/API coupling can break with internal refactors; cross-directory source reuse can drift.
- **Study notes:** The macro rename avoids test-class symbol collisions when compiling reused source.

## `sources/desktop/qtbase/tests/auto/widgets/kernel/qshortcut/tst_qshortcut.cpp`
- **Purpose:** Comprehensive functional test suite for `QShortcut` behavior in widgets, including matching rules, ambiguity handling, context scoping, key consumption, and edge cases.
- **Important symbols/configuration:**
  - **Core fixtures/classes:** `tst_QShortcut`, `MainWindow`, `TestEdit`, `ButtonWidget`, `OverrideCountingWidget`.
  - **State enums:** `Action` (`SetupAccel`, `TestAccel`, etc.), `Widget` slot selectors, `Result` outcome encoding.
  - **Helpers:** `setupShortcut(...)`, `sendKeyEvents(...)`, `testElement()`, `toButtons()`, `defElements()`.
  - **Large data-driven matrices:** `number_data()` and `text_data()` cover key-vs-text sequence parsing, modifiers, special keys (`Tab`/`Backtab`, `F1`, Unicode `Å`, multi-stroke sequences), and ambiguity.
  - **Behavioral tests:** `disabledItems`, `ambiguousItems`, `ambiguousRotation`, `unicodeCompare`, `keypressConsumption`, `context`, `duplicatedShortcutOverride`, `shortcutToFocusProxy`, `deleteLater`, `keys`, `modifierOnly`, `pmf_connect`.
  - **Known limitations encoded:** `QEXPECT_FAIL` for `Shift+Tab` paths due to QTest keyboard simulation gap; multiple Wayland skips.
- **Dependencies:**
  - Qt Test (`QTest`, data-driven APIs, `QSignalSpy`).
  - Qt Widgets/Gui classes and private APIs (`QGuiApplicationPrivate`, `QPlatformIntegration`, `QApplicationPrivate`).
- **Integration role:** Acts as regression safety net for shortcut dispatch semantics in widget apps, including interaction with focus, active window, and ambiguous activation rotation.
- **Risks:**
  - **Platform fragility:** Many tests explicitly skipped/failing on Wayland and depend on window activation behavior.
  - **Private API coupling:** Use of private headers/capabilities may break with internal Qt changes.
  - **Input simulation limits:** Synthetic key events may diverge from real platform key translation/layout behavior.
  - **Order sensitivity:** Ambiguity rotation assumptions depend on deterministic shortcut ordering/enabled state.
- **Study notes:**
  - `testElement()` + data rows form the central execution engine; understanding row schema is key to extending coverage safely.
  - `TestEdit::event()` is intentionally customized to make key-consumption assertions observable in text output (`<Ctrl+X>` style markers).
  - Good reference file for testing shortcut context precedence: `WidgetShortcut` vs `WindowShortcut` vs `ApplicationShortcut`.

