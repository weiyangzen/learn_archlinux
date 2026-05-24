# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic/tst_qapplicationstatic.cpp

Source group: `group-015267-7a258e24fd70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qapplicationstatic` autotest target in QtBase’s test suite.

**Important symbols / configuration**
- Conditional standalone bootstrapping:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target creation:
  - `qt_internal_add_test(tst_qapplicationstatic SOURCES tst_qapplicationstatic.cpp)`.

**Dependencies**
- CMake >= 3.16 in standalone mode.
- `Qt6BuildInternals` with `STANDALONE_TEST` component when not building inside normal Qt test infra.
- Qt internal CMake API (`qt_internal_add_test`).

**Integration role**
- Makes this test runnable both within Qt’s monorepo build and as a standalone test package, consistent with Qt test infrastructure conventions.

**Risks**
- Relies on internal Qt CMake functions; external consumers cannot treat this as generic CMake.
- Standalone path correctness depends on availability/version of `Qt6BuildInternals`.

**Study notes**
- The guard pattern is common in Qt tests; compare with neighboring tests for how standalone vs in-tree behavior is standardized.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/kernel/qapplicationstatic/tst_qapplicationstatic.cpp`

**Purpose**
- Verifies lifecycle semantics of `Q_APPLICATION_STATIC` objects across repeated `QCoreApplication` create/destroy cycles.

**Important symbols / configuration**
- `Q_APPLICATION_STATIC(QObject, tstObject)`: defines an application-scoped static `QObject`.
- Test class: `tst_qapplicationstatic` with slot `testCreateMultipleApplications()`.
- Main macro: `QTEST_APPLESS_MAIN(tst_qapplicationstatic)`.

**Key test behavior**
- Loops 5 times:
  - Creates `QCoreApplication`.
  - Asserts `tstObject` exists during app lifetime.
  - Uses `QPointer<QObject>` to track destruction.
  - Confirms fresh object state (`objectName().isEmpty()`) each iteration.
  - Mutates state (`setObjectName("tstObject")`).
  - Deletes app and verifies tracked object is destroyed.

**Dependencies**
- Qt Test (`QTest`, `QVERIFY`, `QVERIFY2`).
- Qt Core (`QCoreApplication`, `QObject`, `QStringLiteral`, `QPointer`).
- Internal/private-ish include path usage: `"QtCore/qapplicationstatic.h"`.

**Integration role**
- Regression coverage for core kernel behavior: application-static object reinitialization and teardown tied to `QCoreApplication` lifecycle.
- Helps ensure no cross-application stale singleton state leaks.

**Risks**
- Assumes deterministic destruction on `delete app`; if lifecycle policy changes, test may need adaptation.
- Uses C-style cast for argv literal (`(char *)`), which is test-local but non-ideal style.
- Validates one observable field (`objectName`) as freshness proxy; other stale internal state would not be detected.

**Study notes**
- This test captures a critical contract: `Q_APPLICATION_STATIC` instances should be recreated per application instance and destroyed with it.
- `QPointer` is used correctly as a destruction sentinel for QObject ownership/lifetime checks.

