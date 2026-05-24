# Research: sources/desktop/qtbase/tests/auto/wasm/qwasmwindowstack/tst_qwasmwindowstack.cpp

Source group: `group-016671-bba5b33267c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wasm/qwasmwindowstack/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qwasmwindowstack` auto-test target for Qt WASM window stacking behavior.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `qt_internal_add_test(tst_qwasmwindowstack ...)`:
  - Source: `tst_qwasmwindowstack.cpp`
  - Define: `QT_NO_FOREACH`
  - Links: `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Qt internal build tooling (`Qt6BuildInternals`) for standalone test mode.
- Private Qt GUI API via `Qt::GuiPrivate` (test is tied to internals).

**Integration role**
- Integrates the test into Qt’s internal auto-test infrastructure for the WASM platform plugin area.

**Risks**
- Reliance on private module (`Qt::GuiPrivate`) can break with internal refactors.
- Standalone/non-standalone branching can mask config issues if one path is less used.

**Study notes**
- This file is minimal; most behavior coverage is in the C++ test body.
- `QT_NO_FOREACH` indicates modern iteration style expectations in test compilation.

---

## FILE: `sources/desktop/qtbase/tests/auto/wasm/qwasmwindowstack/tst_qwasmwindowstack.cpp`

**Purpose**
- Validates ordering semantics of `QWasmWindowStack` (WASM platform window z-order manager), including push/raise/lower/remove, preference changes, and transient-parent constraints.

**Important symbols/configuration**
- Test-local mock window type:
  - `class TestWindow` with `transientParent()`, `windowFlags()`, `isModal()` and backing fields.
- Type remapping for template under test:
  - `#define QWasmWindowStack QWasmWindowStack<TestWindow>`
  - `#define QWasmWindow TestWindow`
- Core callbacks/state:
  - `WindowOrderChangedCallbackType m_mockCallback`
  - `m_onTopLevelChangedAction`, `m_topLevelChangedCallCount`, `verifyWindowOrderChanged()`
- Helper utilities:
  - `getWindowsFrontToBack(...)` to snapshot stack order.
  - `LogWindows` + `operator<<` for preference-aware debug dumps.
- Preference categories exercised:
  - `StayOnBottom`, `Regular`, `StayOnTop`, `StayAboveTransientParent`
  - Additional boolean on push for `StayAboveTransientParent` scenarios (`true`/`false`) to test placement variant.

**Dependencies**
- Direct include of private implementation header:
  - `../../../../src/plugins/platforms/wasm/qwasmwindowstack.h`
- Qt test framework:
  - `QTest`, `QCOMPARE`, `QVERIFY`, `QTEST_MAIN`
- Qt GUI enums/flags:
  - `Qt::WindowFlags`, `Qt::Tool`
- Includes `<emscripten/val.h>` but no visible usage in this file.

**Integration role**
- Acts as regression/behavior contract for WASM window ordering policy.
- Encodes expected z-order invariants across mixed groups and transient-parent relationships, guarding platform-plugin logic changes.

**Risks**
- Heavy dependence on exact ordering makes tests brittle to intentional algorithmic changes unless expectations are updated carefully.
- Uses private header path and private behavior; refactors in WASM plugin internals can break compile/tests.
- Callback-count assertions may fail if implementation changes notification policy (even when ordering remains correct).
- Apparent unused include (`emscripten/val.h`) may add noise or unnecessary dependency surface.

**Study notes**
- Window order is asserted as front-to-back vectors after each mutation; comments document expected partitions (`Top | Regular | Bottom`).
- `stayAboveParent*` cases are key: they test cross-group behavior when a transient tool window is constrained relative to parent and then reclassified.
- Good file to derive formal invariants:
  - Raising/lowering generally reorder within legal group bounds.
  - `StayOnTop` windows dominate `Regular`; `StayOnBottom` remain lowest.
  - `StayAboveTransientParent` can behave contextually, then normalize on preference change.


