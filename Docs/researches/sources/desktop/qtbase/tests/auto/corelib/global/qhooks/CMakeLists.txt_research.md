# Research: sources/desktop/qtbase/tests/auto/corelib/global/qhooks/CMakeLists.txt

Source group: `group-015083-9eee14dd9139`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qhooks/CMakeLists.txt`

**Purpose**
Defines the `tst_qhooks` auto-test target for Qt Core global hook behavior.

**Important symbols/configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: enables standalone test bootstrapping when not inside a full Qt build.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt internal test infra in standalone mode.
- `qt_internal_add_test(tst_qhooks ...)`: registers test target.
- `SOURCES tst_qhooks.cpp`: single test source file.
- `LIBRARIES Qt::CorePrivate`: explicitly depends on private Core API.

**Dependencies**
- CMake `>= 3.16` for standalone path.
- Qt build internals and private Qt Core linkage.

**Integration role**
Bridges the same test source to two contexts:
- in-tree Qt build (`QT_BUILDING_QT`).
- standalone test build using Qt internal tooling.

**Risks**
- Reliance on `Qt::CorePrivate` means tight coupling to non-public internals; breakage likely across internal refactors.
- Standalone gating logic must stay consistent with Qt’s test infra variables.

**Study notes**
- This file is minimal but signals intent: `qhooks` behavior is tested as internal ABI/data-contract, not public API.
- Useful anchor when tracing why private headers are available in the test.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/global/qhooks/tst_qhooks.cpp`

**Purpose**
Validates runtime behavior of Qt’s global hook table (`qtHookData`) for QObject add/remove callbacks, metadata/version fields, and manual hook chaining.

**Important symbols/configuration**
- `#include <QtCore/private/qhooks_p.h>`: test targets private hook internals.
- `qtHookData[...]`: central mutable hook slot array under test.
- `QHooks::HookDataVersion`, `HookDataSize`, `QtVersion`: metadata integrity checks in `testVersion()`.
- `QHooks::AddQObject`, `RemoveQObject`: callback slots used in behavioral tests.
- `cleanup()`: resets hook slots after each test (`private slots` + QtTest lifecycle).
- `objectCount` + `objectAddHook/objectRemoveHook`: verifies callback invocation on `QObject` ctor/dtor.
- `existingAddHook/existingRemoveHook` and `second*Hook`: demonstrates explicit chaining pattern.
- `QTEST_APPLESS_MAIN(tst_QHooks)`: app-less test harness.

**Dependencies**
- QtTest framework (`QTest`, `QCOMPARE`, `QVERIFY`).
- `QObject` lifecycle side effects from Qt Core internals.
- Private hook ABI from `qhooks_p.h`.

**Integration role**
Acts as a guardrail test for Qt internal observability/diagnostic hook mechanics:
- detects regressions in hook table layout/version fields.
- confirms QObject lifecycle emits add/remove hook calls.
- documents expected chaining strategy for multiple hook consumers.

**Risks**
- Global mutable state (`qtHookData`, `objectCount`, `hookOrder`, `existing*Hook`) can cause cross-test interference; mitigated partly by `cleanup()` and local clearing.
- No thread-safety coverage; hooks are global and this test assumes single-threaded execution.
- Chaining relies on manual cast/storage (`reinterpret_cast`), so ABI/signature mismatches would fail at runtime.
- Tests assert ordering for a very specific chaining style; alternative valid implementations might require updates.

**Study notes**
- `HookDataSize == QHooks::LastHookIndex` is a lightweight ABI consistency check.
- Chaining example is practical documentation: save current callback, install wrapper, call previous first, then own logic.
- Good candidate file when studying how Qt internal hooks are expected to be extended without losing existing handlers.

