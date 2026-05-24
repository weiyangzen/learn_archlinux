# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qduplicatetracker/tst_qduplicatetracker.cpp

Source group: `group-016048-55b7737de909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qduplicatetracker/CMakeLists.txt`

**Purpose**
- Declares and configures the `tst_qduplicatetracker` Qt autotest target.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets:
    - `cmake_minimum_required(VERSION 3.16)`
    - `project(tst_qduplicatetracker LANGUAGES CXX)`
    - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test registration:
  - `qt_internal_add_test(tst_qduplicatetracker ...)`
  - Source: `tst_qduplicatetracker.cpp`
  - Link dependency: `Qt::CorePrivate`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`)
- Qt build internals package for standalone test mode
- `Qt::CorePrivate` (private API test target)

**Integration role**
- Bridges this unit test into Qt’s internal/standalone test build pipelines.
- Signals that the test intentionally validates private Core internals (`qduplicatetracker_p.h`).

**Risks**
- Reliance on private APIs (`Qt::CorePrivate`) can break with internal refactors.
- Standalone-vs-in-tree logic may be fragile if global build flags change semantics.

**Study notes**
- This file is mostly harness glue; behavioral coverage is entirely in the `.cpp` test body.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/tools/qduplicatetracker/tst_qduplicatetracker.cpp`

**Purpose**
- Verifies correctness and move/copy behavior of `QDuplicateTracker` across value types and operations:
  - duplicate detection (`hasSeen`, `contains`)
  - reset (`clear`)
  - exporting contents (`appendTo`)
  - move-sensitive export paths (`appendTo_special`)

**Important symbols/configuration**
- Test class: `tst_QDuplicateTracker : QObject` with QtTest slots:
  - `hasSeen()`
  - `clear()`
  - `appendTo()`
  - `appendTo_special()`
- Core type under test:
  - `QDuplicateTracker<T, Prealloc>` (e.g., `<int,2>`, `<QString,2>`, `<std::string,2>`)
  - runtime-sized form used in `appendTo_special`: `QDuplicateTracker<ConstructionCounted> tracker(3);`
- Behavior flag:
  - `QDuplicateTracker<...>::uses_pmr` gates assertions that depend on std/pmr-backed container behavior.
- Support type for copy/move instrumentation:
  - `ConstructionCounted` tracks `copies` and `moves`, with custom move/copy ctor/assignment.
  - Hash integration for both container backends:
    - `std::hash<ConstructionCounted>`
    - `qHash(const ConstructionCounted&, size_t)`

**Dependencies**
- Qt Test framework: `<QtTest/QTest>`
- Private Core header: `<QtCore/private/qduplicatetracker_p.h>`
- Qt containers/types: `QList`, `QString`, `QSet` hashing path
- STL: `std::string`, `std::move`, `std::sort`, `std::equal`, `std::hash`

**Integration role**
- Acts as regression/contract test for a private core utility likely used in dedup workflows.
- Validates both Qt and std-backed internals indirectly by asserting behavior under `uses_pmr` branches.

**Risks**
- Test expectations differ by backend (`uses_pmr`), so behavior portability depends on compile-time/container selection.
- Move/copy count assertions are subtle and could become brittle if implementation optimizations change object transfer patterns.
- Includes private header; upstream internal refactors can require synchronized test updates.

**Study notes**
- `hasSeen` is tested as “insert-if-absent then report prior presence”.
- “Prealloc amount” comments indicate tests intentionally cross small-buffer/preallocated thresholds.
- `appendTo` verifies:
  - export into existing list
  - iteration order matches tracker insertion order
  - moved-from tracker state checks only when backend semantics guarantee it (`uses_pmr`)
- `clear` loops 100 times to catch state-reset regressions over repeated reuse.

