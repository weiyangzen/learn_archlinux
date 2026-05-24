# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qsurfaceformat/tst_qsurfaceformat.cpp

Source group: `group-016222-dc546d4e8d3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qsurfaceformat/CMakeLists.txt`

**Purpose**
Defines the `tst_qsurfaceformat` Qt auto-test target and supports both in-tree Qt builds and standalone test builds.

**Important symbols/configuration**
- Conditional bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up standalone mode.
  - In standalone mode: `cmake_minimum_required(VERSION 3.16)`, `project(...)`, and `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qsurfaceformat ...)`
  - Source: `tst_qsurfaceformat.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- CMake 3.16+ (standalone path).
- Qt build internals (`Qt6BuildInternals`, standalone test component).
- Qt private and public modules (`CorePrivate`, `Gui`, `GuiPrivate`).

**Integration role**
- Registers this test in Qt’s internal test infrastructure.
- Ensures the same test source can be built in different Qt build contexts (monorepo/internal vs standalone).

**Risks**
- Uses private Qt libs (`*Private`), so changes in private APIs/build internals may break build/test wiring.
- Build-context conditionals can fail if expected Qt build variables are not set correctly by callers.

**Study notes**
- This file is build plumbing only; behavior validation is entirely in `tst_qsurfaceformat.cpp`.
- Presence of private libs suggests test may rely on internals even if current source appears mostly public-API focused.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qsurfaceformat/tst_qsurfaceformat.cpp`

**Purpose**
Validates ordering/comparison semantics of `QSurfaceFormat::version()` against `(major, minor)` pairs, specifically `>=` behavior.

**Important symbols/configuration**
- Test class: `tst_QSurfaceFormat : public QObject`
- Test slots:
  - `versionCheck_data()` defines table-driven cases.
  - `versionCheck()` executes assertions.
- Qt Test macros/APIs:
  - `QTest::addColumn`, `QTest::newRow`
  - `QFETCH`
  - `QCOMPARE`
  - `QTEST_MAIN(tst_QSurfaceFormat)`
- Core API under test:
  - `QSurfaceFormat::setMajorVersion`, `setMinorVersion`, `setVersion`
  - `QSurfaceFormat::version() >= std::pair(compareMajor, compareMinor)`

**Dependencies**
- `<qsurfaceformat.h>` (Qt GUI surface format API).
- `<QTest>` (Qt test framework).
- C++ pair comparison semantics via `std::pair` (used in expectations).

**Integration role**
- Acts as a regression/spec test for version comparison behavior in GUI/kernel layer.
- Confirms consistency between separate setters (`setMajorVersion`/`setMinorVersion`) and combined setter (`setVersion`).

**Risks**
- Narrow scope: only tests `>=`; does not exercise `<`, `==`, invalid/default versions, or negative/unusual version values.
- Assumes `QSurfaceFormat::version()` returns a pair-like comparable object consistent with `std::pair` ordering; interface changes could invalidate this.
- Data set is comprehensive for relative major/minor ordering around one base case, but not broad across multiple base versions.

**Study notes**
- The data matrix intentionally covers all 3x3 relative combinations (lower/same/greater major × lower/same/greater minor).
- Expected outcomes encode lexicographic version ordering: major dominates, minor breaks ties.
- Duplicate assertion path (`setMajorVersion`/`setMinorVersion` vs `setVersion`) checks API-path equivalence, not just value ordering.

