# Research: sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/tst_androiditemmodel.cpp

Source group: `group-015326-ba31443e075d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/CMakeLists.txt`

**Purpose**
- Defines and wires the `tst_androiditemmodel` autotest target for QtBase, including Android-specific packaging of Java test assets.

**Important symbols / configuration**
- Conditional standalone bootstrap:
  - If not building inside full Qt (`NOT QT_BUILDING_QT`) and not using standalone test umbrella, sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `qt_internal_add_test(tst_androiditemmodel ...)`:
  - Source: `tst_androiditemmodel.cpp`
  - Links: `Qt::Gui`, `Qt::CorePrivate`
- Android packaging hook:
  - Appends `QT_ANDROID_PACKAGE_SOURCE_DIR` to `${CMAKE_CURRENT_SOURCE_DIR}/testdata` so Java-side test classes/resources are bundled into the Android test package.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- Private Qt Core API via `Qt::CorePrivate` (non-public, internal ABI).
- Android package source directory content under `testdata` (required by JNI-based test code).

**Integration role**
- Build-system bridge between C++ test binary and Android-side Java model implementations used via JNI.

**Risks**
- Relies on private Qt internals; fragile across refactors.
- If `testdata` packaging is missing/misconfigured, runtime JNI class resolution in tests will fail.
- Standalone vs in-tree build branch can hide environment-specific failures.

**Study notes**
- Confirm what is inside `testdata` (Java classes, manifest snippets) when tracing failures.
- This file is mostly glue; behavioral assertions live in the `.cpp` test file.

---

### `sources/desktop/qtbase/tests/auto/corelib/platform/androiditemmodel/tst_androiditemmodel.cpp`

**Purpose**
- Validates `QAndroidItemModelProxy` behavior by adapting Java `AbstractItemModel`/`AbstractListModel` test doubles into `QAbstractItemModel*` and asserting Qt model semantics.

**Important symbols / configuration**
- JNI class bindings:
  - `Q_DECLARE_JNI_CLASS(TestQtAbstractItemModel, ".../TestQtAbstractItemModel")`
  - `Q_DECLARE_JNI_CLASS(TestQtAbstractListModel, ".../TestQtAbstractListModel")`
- Core test fixture:
  - `QJniObject jModel` (Java model instance)
  - `QAbstractItemModel *qProxy` (native proxy returned by `QAndroidItemModelProxy::createNativeProxy`)
- Custom data roles (`ROLE_STRING`, `ROLE_BOOLEAN`, `ROLE_INTEGER`, `ROLE_DOUBLE`, `ROLE_LONG`) mapped to expected names/types/values.
- Data-driven setup via `initTestCase_data()`:
  - Runs all tests for both table-like model (`columnCount=3`, `isList=false`) and list model (`columnCount=1`, `isList=true`).
- `QTEST_MAIN(tst_AndroidItemModel)` and MOC include for Qt test harness.

**Dependencies**
- Qt test stack: `QTest`, `QSignalSpy`, `QAbstractItemModelTester`.
- JNI bridge: `QJniObject`, `qjnitypes`, `JQtModelIndex`, private Android model proxy headers.
- Java-side model contract (methods like `addRow`, `addCol`, `removeRow`, `removeCol`, `reset`, `index`, `setData`; field `m_dataChangedCount`).

**Integration role**
- Regression coverage for cross-language model adaptation:
  - Structure mutations (`add/remove row/column`)
  - Role metadata (`roleNames`)
  - Incremental loading (`canFetchMore`/`fetchMore`)
  - Index validity (`hasIndex`)
  - Data marshaling/type conversion (`data`)
  - Signal propagation and role payload correctness (`setData` + `dataChanged`)

**Risks**
- Tight coupling to Java test model behavior and method names; any Java-side contract drift breaks tests.
- Uses private Qt headers (`*_p.h`), so internal API churn can invalidate tests.
- `setData` passes `QJniObject(Void())`; assumes Java test implementation treats this as acceptable input.
- `resetModel()` only checks row count after reset; column reset invariants are not explicitly asserted.
- Long role check compares via `toULongLong()` against computed expression; signed/width assumptions may differ across platforms/JNI conversions.

**Study notes**
- `nonDestructiveChecks()` uses `QAbstractItemModelTester` for generic model consistency after populating data; this is broad safety coverage.
- `fetchMore()` encodes expected Java behavior in comments (threshold 30, batch size 10), making this a contract test for lazy population policy.
- `setData()` validates both Qt-side signal emission and Java-side counter increment, giving bidirectional verification of bridge callbacks.

