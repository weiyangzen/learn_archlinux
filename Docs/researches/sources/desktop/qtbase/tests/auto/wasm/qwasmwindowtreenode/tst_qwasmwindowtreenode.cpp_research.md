# Research: sources/desktop/qtbase/tests/auto/wasm/qwasmwindowtreenode/tst_qwasmwindowtreenode.cpp

Source group: `group-016672-24e7648fe0f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/wasm/qwasmwindowtreenode/CMakeLists.txt`

**Purpose**
Defines the `tst_qwasmwindowtreenode` auto-test target for Qt WASM window tree behavior.

**Important symbols/configuration**
- Conditional bootstrap for standalone mode:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(... LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qwasmwindowtreenode ...)`
  - Source: `tst_qwasmwindowtreenode.cpp`
  - Define: `QT_NO_FOREACH`
  - Linked libs: `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Qt build internals (`Qt6BuildInternals`, standalone test component).
- Public Qt modules (`Core`, `Gui`) plus private API (`GuiPrivate`).

**Integration role**
- Registers this WASM-specific unit test in Qt’s internal test suite and ensures private GUI internals are available for low-level platform behavior validation.

**Risks**
- Reliance on `Qt::GuiPrivate` ties test to private/internal API shape.
- Build-path branching for standalone vs in-tree can hide configuration drift between environments.

**Study notes**
- Cross-check other WASM test `CMakeLists.txt` files for consistent standalone gating patterns.
- `QT_NO_FOREACH` indicates modernization/strictness in test code style.


## FILE: `sources/desktop/qtbase/tests/auto/wasm/qwasmwindowtreenode/tst_qwasmwindowtreenode.cpp`

**Purpose**
Validates `QWasmWindowTreeNode` hierarchy and z-order mechanics using a controlled test double (`TestWindowTreeNode`) and callback capture.

**Important symbols/configuration**
- Includes private implementation header:
  - `../../../../src/plugins/platforms/wasm/qwasmwindowtreenode.h`
- Test doubles and aliases:
  - `TestQWindow` minimal stub.
  - `TestWindowTreeNode : QWasmWindowTreeNode<TestWindowTreeNode>` overrides core virtual hooks.
  - Macros:
    - `#define QWasmWindowTreeNode QWasmWindowTreeNode<TestWindowTreeNode>`
    - `#define QWasmWindow TestWindowTreeNode`
- Callback plumbing:
  - `OnSubtreeChangedCallback` records insertion/removal events.
  - `SetWindowZOrderCallback` records computed z-order updates.
- Qt test entry:
  - `QTEST_MAIN(tst_QWasmWindowTreeNode)`

**Dependencies**
- Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`).
- Qt GUI types (`QWindow`, `Qt::WindowFlags`).
- Emscripten JS interop type (`emscripten::val`) to satisfy WASM node interface.
- Internal WASM window tree classes (`QWasmWindowTreeNode`, `QWasmWindowStack`, change-type enum).

**Integration role**
- Acts as regression coverage for internal WASM window stack behavior:
  - Parent/child insertion and removal notifications.
  - Stack ordering operations (`bringToTop`, detach via `setParent(nullptr)`).
  - Recomputed child z-order propagation through `setWindowZOrder`.

**Behavior verified**
- `nestedWindowStacks()`:
  - Child insertions increase stack size and update `topWindow()`.
  - `bringToTop()` reorders siblings.
  - Unparenting emits `NodeRemoval` and shrinks stack to empty.
- `settingChildWindowZOrder()`:
  - Adding/reordering children triggers full z-order callback sequences.
  - Expected z-values (`3`, `4`, `5`) are asserted for sibling ordering.

**Risks**
- Assertions depend on exact z numeric baseline (`3+`), making test brittle if policy constants change.
- Uses local stack-allocated nodes and raw pointers in expectations; safe here but tightly coupled to current ownership model.
- Macro aliasing (`QWasmWindowTreeNode`, `QWasmWindow`) can reduce readability during maintenance.

**Study notes**
- To understand z-baseline rationale, inspect `qwasmwindowtreenode.h`/`QWasmWindowStack` implementation (not shown here).
- `PositionPreference::Regular` passed in `setParent` is fixed in test double; alternate preferences are untested.
- `transientParent()`, modal behavior, and activation paths are stubbed/no-op, so this file focuses strictly on tree/stack ordering invariants.

