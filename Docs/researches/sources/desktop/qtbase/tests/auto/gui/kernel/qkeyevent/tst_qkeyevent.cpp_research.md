# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qkeyevent/tst_qkeyevent.cpp

Source group: `group-016212-9734452e521f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qkeyevent/CMakeLists.txt`

**Purpose**
- Defines the `tst_qkeyevent` Qt auto-test target and its minimal standalone-test bootstrap logic.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qkeyevent LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test registration:
  - `qt_internal_add_test(tst_qkeyevent ...)`
  - `SOURCES tst_qkeyevent.cpp`
  - `LIBRARIES Qt::Gui`

**Dependencies**
- Build-time: `Qt6BuildInternals` (for standalone path), CMake >= 3.16.
- Link-time: `Qt::Gui` (and transitive Qt test/runtime pieces via internal test macro).

**Integration role**
- Hooks this test into QtBase’s internal test framework; also allows standalone execution outside full Qt build contexts.

**Risks**
- Reliance on internal macro `qt_internal_add_test` ties this file to Qt’s internal build system conventions.
- Standalone/embedded build behavior diverges by condition flags; mis-set flags can cause confusing build failures.

**Study notes**
- This file is intentionally small; most behavior is delegated to Qt’s internal CMake functions.
- Useful entry point for understanding how Qt test targets are normalized across in-tree vs standalone builds.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qkeyevent/tst_qkeyevent.cpp`

**Purpose**
- Verifies GUI key event delivery semantics for `QWindow`:
  - Basic press/release flow for a normal key.
  - Modifier-combination behavior (when `QT_CONFIG(shortcut)` is enabled).

**Important symbols/configuration**
- `class Window : public QWindow`
  - Overrides `keyPressEvent` / `keyReleaseEvent`.
  - Clones incoming events into `keyEvents` via `recordEvent(...)`.
  - `reset()` deletes stored heap-allocated `QKeyEvent`s; destructor calls `reset()`.
- `class tst_QKeyEvent : public QObject`
  - Test slots:
    - `basicEventDelivery()`
    - `modifiers_data()` and `modifiers()` gated by `#if QT_CONFIG(shortcut)`.
- `orderByModifier(...)`
  - Sort comparator for deterministic ordering of generated modifier combinations.
- `modifiersTestRowName(...)`
  - Produces readable row names from key-sequence native text.
- `QTEST_MAIN(tst_QKeyEvent)`
  - Standard QtTest entry point.

**Dependencies**
- Qt Test framework: `<QTest>`, `QVERIFY`, `QCOMPARE`, `QFETCH`, data-driven rows.
- Qt GUI/Event stack: `QWindow`, `QKeyEvent`, `QKeySequence`, key/modifier enums.
- Runtime condition: visible/exposed window required (`qWaitForWindowExposed`) before synthetic key input.

**Integration role**
- Acts as regression coverage for event synthesis/delivery paths used by `QTest::keyClick` and GUI event dispatch.
- Ensures modifier state propagation and key event ordering assumptions used by shortcut/key handling layers.

**Risks**
- Potential platform/window-system flakiness:
  - `qWaitForWindowExposed` can be timing-sensitive in CI/headless environments.
- Event count assumption in `modifiers()`:
  - Uses `qPopulationCount(quint64(modifiers)) + 1`; assumes each modifier bit maps to one generated modifier key event.
- Memory management is manual (`new QKeyEvent` copies); safe here due to deterministic cleanup, but fragile pattern if extended.
- Comparator `orderByModifier` returns `true` when lists are equal, which is not a strict weak ordering; usually harmless for unique combinations, but technically non-ideal for `std::sort`.

**Study notes**
- `basicEventDelivery()` expects exactly two events (`KeyPress`, `KeyRelease`) for non-modified `Key_A`.
- Modifier dataset generation builds the power set of Shift/Control/Alt/Meta excluding empty set, then feeds rows into data-driven test.
- In `modifiers()`, test checks:
  - First half press events, second half release events.
  - Target key appears at transition boundary (`i == numKeys - 1` and `i == numKeys`) with full modifier mask.
- Good file to study QtTest input simulation semantics and practical GUI-key-event assertions.

