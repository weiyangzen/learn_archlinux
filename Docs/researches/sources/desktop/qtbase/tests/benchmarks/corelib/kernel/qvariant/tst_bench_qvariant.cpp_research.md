# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qvariant/tst_bench_qvariant.cpp

Source group: `group-016899-ac12d673cfe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qvariant/CMakeLists.txt`

**Purpose**
Defines the benchmark test binary `tst_bench_qvariant` for QVariant-related microbenchmarks in Qt Corelib kernel tests.

**Important symbols / configuration**
- `qt_internal_add_benchmark(tst_bench_qvariant ...)`
  - Source: `tst_bench_qvariant.cpp`
  - Base dependency: `Qt::Test`
- Conditional extension:
  - `qt_internal_extend_target(... CONDITION TARGET Qt::Gui ...)`
  - Adds `Qt::Gui` link only when that target exists.

**Dependencies**
- Mandatory: `Qt::Test`
- Optional: `Qt::Gui` (enables GUI-dependent benchmark code paths).

**Integration role**
Hooks this benchmark into Qt’s internal benchmark build system; keeps GUI-related measurements optional so the benchmark can still build in non-GUI configurations.

**Risks / notes**
- Build/runtime comparability differs by configuration: with `Qt::Gui`, extra benchmark(s) are compiled; without it, coverage is narrower.
- The `TARGET Qt::Gui` condition prevents hard failure in Core-only builds.

**Study notes**
- This file is purely build wiring; all measurement logic lives in the paired `.cpp`.
- Good example of Qt internal pattern for optional module-linked benchmark scopes.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qvariant/tst_bench_qvariant.cpp`

**Purpose**
Implements microbenchmarks for QVariant operations:
- creation
- `setValue`
- assignment
- value conversion (`toX`)
- type-erased construction across Qt core metatypes

Also includes one non-QVariant baseline-ish microbenchmark (`qBound<qreal>`).

**Important symbols / configuration**
- `ITERATION_COUNT 1e5`: loop count for each benchmark.
- `class tst_QVariant : QObject` with many private slot benchmarks.
- `ABenchmarkEnum` + `Q_ENUM` + `Q_DECLARE_METATYPE`: enum metatype benchmark coverage.
- `BigClass` / `SmallClass`:
  - `static_assert` against `QVariant::Private::MaxInternalSize` to force large vs inline-storage behavior.
  - `Q_DECLARE_TYPEINFO(..., Q_RELOCATABLE_TYPE)` and `Q_DECLARE_METATYPE(...)`.
- Template helpers:
  - `variantCreation<T>()` (with specializations using `QVariant::fromValue` for custom/enum types)
  - `variantSetValue<T>()`
  - `variantAssignment<T>()`
- Data-driven tests:
  - `createCoreType_data()` iterates `QMetaType::FirstCoreType..LastCoreType`, filtering invalid entries.
  - `createCoreType()` benchmarks default-constructing by metatype id.
  - `createCoreTypeCopy()` benchmarks copy-construction from raw data pointer.
- `#ifdef QT_GUI_LIB` gate for `QPixmap` benchmark.
- `QTEST_MAIN(tst_QVariant)` entrypoint.

**Dependencies**
- `QtCore` (QVariant, QMetaType, QString, QRect, etc.)
- `QtTest` (`QBENCHMARK`, data tables/fetch)
- Optional `QtGui/QPixmap` when `QT_GUI_LIB` is defined.

**Integration role**
Provides performance regression signal for QVariant internals and metatype paths in Qt’s benchmark suite, including inline vs heap-like payload behavior and generic metatype construction overhead.

**Risks**
- Uses internal detail `QVariant::Private::MaxInternalSize`; this is fragile to internal refactors.
- `ITERATION_COUNT` is a floating literal (`1e5`) compared against `int`; works via conversion but is stylistically easy to misread.
- Microbenchmark realism is limited:
  - tight loops on mostly default/empty values
  - potential optimizer/cache effects
  - conversion benchmarks ignore result values
- `createCoreType_data()` skips invalid ids (notably documented gap around id 27), so “all core types” is filtered, not absolute.
- GUI benchmark presence is build-dependent, so cross-run comparisons must account for configuration.

**Study notes**
- Useful template for Qt benchmark authoring: `QBENCHMARK` + templated helpers + `_data`/`QFETCH`.
- Clear separation between compile-time known type paths and runtime metatype-id paths.
- `fromValue` specializations indicate custom/enum metatype handling differs from direct QVariant constructors.

