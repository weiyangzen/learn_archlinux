# Research: sources/desktop/qtbase/tests/auto/corelib/global/q20/utility/tst_q20_utility.cpp

Source group: `group-015071-0d6063a3ac94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/q20/utility/CMakeLists.txt`

**Purpose**
- Defines the `tst_q20_utility` auto-test target for Qt Core q20 utility comparisons/range helpers.

**Important symbols/configuration**
- Conditional bootstrap:
  - If not in full Qt build (`NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT`), it sets `cmake_minimum_required(3.16)`, creates project, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
- Test target:
  - `qt_internal_add_test(tst_q20_utility ...)`
  - Source: `tst_q20_utility.cpp`
  - Link: `Qt::Core`

**Dependencies**
- CMake >= 3.16 (standalone path).
- Qt build internals package for standalone test wiring.
- `Qt::Core` module.

**Integration role**
- Build-system entrypoint that makes this test runnable both inside Qt superbuild and as standalone test.

**Risks**
- Relies on Qt internal CMake API (`qt_internal_add_test`, `Qt6BuildInternals`), which is stable for Qt repo usage but not general external projects.
- No explicit extra test deps listed; assumes `Qt::Core` transitively provides what test needs.

**Study notes**
- Good example of Qt test dual-mode configuration (in-tree vs standalone).

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/global/q20/utility/tst_q20_utility.cpp`

**Purpose**
- Verifies correctness of `q20` integer comparison helpers (`cmp_*`) and `q20::in_range` across signed/unsigned and cross-width type combinations.

**Important symbols/configuration**
- Test class: `tst_q20_utility : QObject` with QTest slots.
- Template helpers:
  - `dataImpl1<LeftType, RightType>()` and `dataImpl2<LeftType, RightType>()` prepare table-driven rows (`a`, `b`, expected `Qt::strong_ordering`).
  - `compareImpl<LeftType, RightType>()` runs all `q20::cmp_*` predicates in both argument orders, using `QtOrderingPrivate::reversed`.
- Slot coverage includes:
  - `short/ushort`, `int/uint`, `long/ulong`, `qlonglong/qulonglong`, mixed-size/mixed-sign pairs.
  - `QT_SUPPORTS_INT128` gated tests for `qint128/quint128`.
- Specialized dataset:
  - `compareCrossSizeTypes_data()` targets `qlonglong` vs `ushort` using `SHRT_*`/`USHRT_MAX` boundaries.
- Compile-time assertions:
  - `inRange()` uses `static_assert(q20::in_range<T>(value))` and negative checks for boundary/sign behavior.
- Harness:
  - `QTEST_MAIN(tst_q20_utility)` + generated MOC include.

**Dependencies**
- Qt Test framework (`QTest`, `QCOMPARE`, table data APIs).
- Qt Core q20 utilities (`QtCore/q20utility.h`).
- Qt compare/order helpers (`QtCore/qcompare.h`, `Qt::strong_ordering`, `is_eq/is_lt/...`).
- Standard numeric limits and C integer limit macros.

**Integration role**
- Regression guard for Qt’s C++20-like safe integer comparison/range utilities, especially tricky signed/unsigned conversions and edge values.

**Risks**
- `dataImpl1` and `dataImpl2` are currently identical; duplication increases maintenance risk if one changes and the other is forgotten.
- Uses `QtOrderingPrivate::reversed` (private namespace), coupling test logic to internal helper behavior.
- `inRange()` is compile-time only; it validates constant-expression behavior but does not add runtime-path variability.

**Study notes**
- The core strategy is to encode expected three-way ordering once, then derive expectations for all six predicate forms and reversed operands.
- Boundary-focused rows (`min`, `max`, `-1`, unsigned max) are the key to catching UB-prone or narrowing-conversion bugs.

