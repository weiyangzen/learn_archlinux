# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/tst_qhashfunctions.cpp

Source group: `group-016055-690a8b5b6b94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/.gitignore)
- **Purpose:** Ignores the local test binary `tst_qhashfunctions`.
- **Important symbols/config:** Single ignore entry: `tst_qhashfunctions`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts from polluting source control in this test directory.
- **Risks:** Minimal. If executable name changes, ignore rule may miss new artifact.
- **Study notes:** Confirms this folder expects an out-of-source or local test executable generation flow.

## [sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/CMakeLists.txt)
- **Purpose:** Defines the `tst_qhashfunctions` Qt auto-test target.
- **Important symbols/config:** `QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`, `find_package(Qt6BuildInternals ... STANDALONE_TEST)`, `qt_internal_add_test(...)`.
- **Dependencies:** Qt build internals and Qt test infrastructure; source file `tst_qhashfunctions.cpp`.
- **Integration role:** Lets the test build both inside Qt’s monorepo and as a standalone test project.
- **Risks:** Build behavior depends on Qt internal macros and environment flags; mis-set flags can break standalone setup.
- **Study notes:** Small but important dual-mode build pattern reused across Qt tests.

## [sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/tst_qhashfunctions.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/corelib/tools/qhashfunctions/tst_qhashfunctions.cpp)
- **Purpose:** Comprehensive regression and consistency suite for `qHash` and related helpers across types, seeds, and APIs.
- **Important symbols/config:**  
  - Global `seed` and per-row seed setup in `initTestCase()`/`init()`.  
  - Core test slots: pointer/integer/floating/string consistency, `qHashRange`, `qHashRangeCommutative`, `stdHash`, `stdPair_*`, enum hashing consistency, deprecated global-seed API checks.  
  - Macros/features: `QT_SUPPORTS_INT128`, `QT_DEPRECATED_SINCE`, `QT6_ONLY`, `QEXPECT_FAIL`, `QSKIP`, `QT_SPECIALIZE_STD_HASH_TO_CALL_QHASH_BY_CREF`.
- **Dependencies:** `QTest`, QtCore hashing/string/container types (`QString`, `QByteArray`, `QMap`, `QVarLengthArray`, `QHash`), `qfloat16`, plus STL (`pair`, iterators, `unordered_set`, streams, algorithms).
- **Integration role:** Guards hash behavior contracts used by Qt containers and std interop, including ADL/hidden-friend discovery and seed-sensitive behavior across platforms and Qt versions.
- **Risks:**  
  - Several checks are probabilistic (“not guaranteed”), so collision-based assertions may be inherently weak.  
  - Known bugs are masked with `QEXPECT_FAIL` and early-return logic (for specific QTBUGs), which can hide regressions if not revisited.  
  - Platform/compiler branches (`ARM`, `char8_t`, 32/64-bit `size_t`, int128 support) create coverage variability.  
  - Function-pointer roundtrip via `void *` in padded-float test harness is non-ideal portability-wise.
- **Study notes:**  
  - Read by test family, not linearly: seed model, numeric consistency, textual consistency, range hashing, std interop.  
  - QTBUG references are key to understanding why some expected equalities are intentionally relaxed.  
  - This file is both correctness testing and behavior documentation for `qHash` edge semantics (null/empty, `-0.0`, padding bits, ADL).

