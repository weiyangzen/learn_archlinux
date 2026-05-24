# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qcommandlinkbutton/tst_qcommandlinkbutton.cpp

Source group: `group-016798-208e1b11d4a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qcommandlinkbutton/.gitignore`

**Purpose**
- Ignores the built test executable `tst_qcommandlinkbutton` in this test directory.

**Important symbols/configuration**
- Single ignore entry: `tst_qcommandlinkbutton`.

**Dependencies**
- Implicitly tied to local build outputs and naming used by CMake test target.

**Integration role**
- Keeps build artifacts out of version control for this specific auto-test.

**Risks**
- If build system renames output binary, ignore rule may become stale.

**Study notes**
- Typical per-test `.gitignore` pattern in Qt test trees: one binary name per test folder.

---

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qcommandlinkbutton/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_qcommandlinkbutton` unit/integration test target for Qt Widgets.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qcommandlinkbutton ...)`
  - Source: `tst_qcommandlinkbutton.cpp`
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.

**Dependencies**
- Public Qt modules: `Gui`, `Widgets`.
- Private API dependency: `Qt::GuiPrivate` (used in test code for platform theme internals).

**Integration role**
- Supports both in-tree Qt build and standalone test execution.
- Registers the test with Qt’s internal test infrastructure.

**Risks**
- Use of private module links test behavior to internal APIs that may change across Qt versions.

**Study notes**
- The standalone/in-tree gate is a common Qt test CMake pattern; useful to compare across sibling tests for consistency.

---

## `sources/desktop/qtbase/tests/auto/widgets/widgets/qcommandlinkbutton/tst_qcommandlinkbutton.cpp`

**Purpose**
- Regression and behavior test suite for `QCommandLinkButton`, covering properties, signals, keyboard/mouse interaction, default-button behavior in dialogs, menu/popup safety, and sizing with large icons.

**Important symbols/configuration**
- Test class: `tst_QCommandLinkButton : QObject` with `private slots` test cases and helper slots.
- Shared fixture object: `QCommandLinkButton *testWidget` created in `initTestCase()`, reset in `init()`.
- Signal counters:
  - `click_count`, `toggle_count`, `press_count`, `release_count`.
- Key test methods:
  - `getSetCheck()` for text/description/menu property roundtrips.
  - `pressed()`, `clicked()`, `setAutoRepeat()` for input/signal semantics.
  - `setAccel()` guarded by `#if QT_CONFIG(shortcut)`.
  - `defaultAndAutoDefault()` for dialog default/autoDefault behavior and reparenting effects.
  - `popupCrash()` for menu + delayed deletion crash safety scenario.
  - `heightForWithWithIcon()` checks icon-driven button height.
- Private API/platform behavior dependency:
  - `QGuiApplicationPrivate::platformTheme()->themeHint(QPlatformTheme::ButtonPressKeys)` used to skip Enter-key assumptions on platforms where Enter is configured as press key.

**Dependencies**
- Qt Test framework: `QTest`.
- Widgets/UI classes: `QCommandLinkButton`, `QDialog`, `QMenu`, layouts, painting types.
- Timing/event helpers: `QTimer`, `QTRY_VERIFY`, `qWaitForWindowActive`, `qWaitForWindowExposed`.
- Private header: `<private/qguiapplication_p.h>` and QPA theme hint API.

**Integration role**
- Validates cross-platform interactive behavior of a core Widgets control.
- Encodes expected signal ordering/count behavior for keyboard, mouse, and shortcut activation.
- Guards platform-specific Enter behavior to reduce false failures on theme-configured systems.

**Risks**
- Flakiness potential from timing waits (`qWait(1000)`, `qWait(500)`, `singleShot(1000)`), window activation/exposure requirements, and maximized-window behavior.
- Global raw pointer `pb` in popup crash test is stateful and less isolated.
- Assertions rely on exact signal counts under auto-repeat; may vary under slow/loaded CI environments.
- Private API usage increases maintenance burden when internals evolve.

**Study notes**
- This test demonstrates Qt’s strategy for platform-variant key semantics: query `ButtonPressKeys` and branch instead of hardcoding.
- Good reference for `default` vs `autoDefault` interactions in `QDialog`, including when buttons are parented directly vs via layout/reparenting.
- The `toggle()`/`toggled()` checks explicitly encode that `QCommandLinkButton` remains non-checkable by default.

