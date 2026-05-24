# Research: sources/desktop/qtbase/tests/auto/gui/painting/qpainterstateguard/tst_qpainterstateguard.cpp

Source group: `group-016250-807446edab65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainterstateguard/CMakeLists.txt`

**Purpose**
Defines the `tst_qpainterstateguard` Qt auto-test target and supports both in-tree Qt builds and standalone test builds.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` triggers standalone setup.
  - `cmake_minimum_required(VERSION 3.16)`, `project(... LANGUAGES CXX)`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qpainterstateguard ...)`
  - Source: `tst_qpainterstateguard.cpp`
  - Link: `Qt::Gui`

**Dependencies**
- CMake 3.16+ (standalone path).
- Qt internal CMake APIs (`qt_internal_add_test`, `Qt6BuildInternals`).
- Runtime/library dependency: `Qt::Gui`.

**Integration role**
Hooks this test into QtBase’s GUI painting test suite so it runs through Qt’s internal test infrastructure in CI and local runs.

**Risks**
- Uses Qt-internal CMake functions; portability outside Qt’s build ecosystem is limited.
- If `Qt6BuildInternals` or `STANDALONE_TEST` component is unavailable, standalone configuration fails.

**Study notes**
- This file is purely build wiring; behavioral coverage is entirely in the `.cpp` test logic.
- The dual-mode guard (`QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`) is a common Qt test pattern worth reusing.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/painting/qpainterstateguard/tst_qpainterstateguard.cpp`

**Purpose**
Validates `QPainterStateGuard` state-save/restore behavior for both initialization modes (`Save` vs `NoSave`), including move semantics and explicit restore.

**Important symbols/configuration**
- Local assert override:
  - `#define Q_ASSERT(cond) ... qCritical(#cond)` converts assert failures into critical logs (test-observable).
- Test class:
  - `tst_QPainterStateGuard : QObject` with `basics_data()` and `basics()`.
- Data-driven parameters:
  - `QPainterStateGuard::InitialState initialState`
  - `bool expectWarning`
  - Rows:
    - `"Save"` => `InitialState::Save`, `false`
    - `"NoSave"` => `InitialState::NoSave`, `true`
- Warning expectations:
  - For `NoSave`: ignores critical `"m_level > 0"` and warning `"QPainter::restore: Unbalanced save/restore"`.
  - For `Save`: fails on warning `"QPainter::restore: Unbalanced save/restore"`.
- Behavior checks:
  - Create `QPainter` on `QPixmap`.
  - Capture default pen.
  - Build guard via lambda returning by value (exercise move/return path).
  - Change pen to red, move guard to `guard2`, call `guard2.restore()`.
  - Final assertion:
    - `expectWarning` => pen differs from default.
    - otherwise pen restored to default.

**Dependencies**
- Qt Test framework (`QTest`, `QTEST_MAIN`, data tables, message expectations).
- GUI painting classes: `QPixmap`, `QPainter`, `QPainterStateGuard`, `QPen`.

**Integration role**
Acts as a regression/contract test for painter state guard semantics in Qt GUI painting, especially correctness under move construction and explicit `restore()`.

**Risks**
- String-matched diagnostics (`ignoreMessage` / `failOnWarning`) are brittle if Qt log text changes.
- Redefining `Q_ASSERT` in test TU may hide/assert-path differences versus default behavior.
- Test depends on warning/critical emission order and presence, which can vary if internals change.

**Study notes**
- The test intentionally distinguishes semantic correctness (state restoration) from warning-path behavior.
- The lambda-returned guard plus `std::move` is a focused probe for RAII ownership transfer.
- `InitialState::NoSave` is expected to produce imbalance diagnostics; test documents that this is intentional behavior, not a failure.

