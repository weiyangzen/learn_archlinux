# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qlist/CMakeLists.txt

Source group: `group-016058-0a679eff2282`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qlist/.gitignore`
- **Purpose:** Ignores a generated test binary (`tst_qvector`) in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qvector`.
- **Dependencies:** None (Git ignore metadata only).
- **Integration role:** Prevents local build artifacts from polluting git status during test runs.
- **Risks:** Entry name appears legacy/mismatched with current target names (`tst_qlist`, `tst_qlist_strict_iterators`), so it may miss current binaries and accidentally track them.
- **Study notes:** Verify whether this should also ignore `tst_qlist*` outputs for current build tooling.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qlist/CMakeLists.txt`
- **Purpose:** Defines and wires QList auto-tests.
- **Important symbols/config:**
  - Standalone guard for external test builds:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT) ... find_package(Qt6BuildInternals ... STANDALONE_TEST)`
  - Two test targets from the same source:
    - `tst_qlist` with `QT_NO_STRICT_QLIST_ITERATORS`
    - `tst_qlist_strict_iterators` with `QT_STRICT_QLIST_ITERATORS` and class rename define `tst_QList=tst_QList_strict_iterators`
  - Links private libs: `Qt::CorePrivate`, `Qt::TestPrivate`.
- **Dependencies:** Qt internal CMake macros (`qt_internal_add_test`), Qt private test/core libs.
- **Integration role:** Runs the same behavioral suite under two iterator-policy modes, catching mode-specific regressions.
- **Risks:** Heavy reliance on private APIs/libs; build/test can break when Qt internals change. Dual-build macro setup can hide one-mode-only failures if not both executed in CI.
- **Study notes:** The class rename define is key to avoid symbol collisions when compiling the same test source twice.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qlist/tst_qlist.cpp`
- **Purpose:** Large behavioral/regression suite for `QList` covering construction, mutation, copy-on-write/detach behavior, iterator correctness, memory/layout assumptions, threading safety, and bug regressions.
- **Important symbols/configuration:**
  - Iterator-mode preprocessor handling at top:
    - `QT_NO_STRICT_QLIST_ITERATORS` can undefine `QT_STRICT_QLIST_ITERATORS`.
  - Compile-time conformance checks (when available):
    - `std::contiguous_iterator<QList<int>::iterator>`
    - `std::ranges::contiguous_range<QList<int>>`
  - Test payload types:
    - `Movable`, `NoexceptMovable`, `Custom` with lifecycle invariants and `QAtomicInt` counters.
    - `Q_DECLARE_TYPEINFO(..., Q_RELOCATABLE_TYPE)` and `QTypeInfo` static_assert matrix.
  - Leak/lifetime guard:
    - `LeakChecker<T>` and `TST_QLIST_CHECK_LEAKS(Type)`.
  - Main test object:
    - `class tst_QList : public QObject` with extensive `private slots` + templated helpers.
  - Internal-state/data-layout probes:
    - `data_ptr()`, `isDetached()`, `isSharedWith()`, `d.freeSpaceAtBegin()/freeSpaceAtEnd()`.
  - Notable regression hooks:
    - `qtbug90359`, `qtbug91360`, `QTBUG-51758`, `QTBUG-130643`.
- **Dependencies:**
  - Qt headers: `qlist.h`, `QTest`, `QThread`, `QSemaphore`, atomics, private compare helper.
  - Qt private internals implied by CMake (`Qt::CorePrivate`, `Qt::TestPrivate`).
  - STL features: iterators, ranges/concepts (conditionally), `std::vector`, `std::shared_ptr`.
- **Integration role:** Core validation gate for QList semantics in qtbase; exercises both public API behavior and internal invariants expected by Qt’s container implementation.
- **Risks:**
  - High coupling to implementation internals (`d.*`, `data_ptr()`), so refactors can break tests without user-visible regressions.
  - Thread-safety tests use timing/yield patterns; potential flakiness under stressed CI.
  - Conditional skips/guards (`QT_NO_EXCEPTIONS`, QNX, feature macros) leave platform-specific coverage gaps.
  - Some checks rely on specific allocation/capacity behavior, which can be allocator/platform sensitive.
- **Study notes:**
  - The relocatable vs non-relocatable type triad (`int`/`Movable`/`Custom`) is the backbone of coverage.
  - `stability_*` tests encode iterator/reference invalidation expectations; treat them as de facto contract tests.
  - `assignUsesPrependBuffer*` and `freeSpaceAtBeginEventuallyShrinks` specifically target prepend-buffer optimization behavior.
  - `emplaceConsistentWithStdVectorImpl` is useful for expected parity vs `std::vector`, while documenting deliberate semantic differences (self-move safety).

