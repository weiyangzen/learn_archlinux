# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetaobject/tst_bench_qmetaobject.cpp

Source group: `group-016894-750bcd7ec770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetaobject/CMakeLists.txt`

**Purpose**
Defines the benchmark test target `tst_bench_qmetaobject` for Qt meta-object performance measurements.

**Important symbols/configuration**
- `qt_internal_add_benchmark(tst_bench_qmetaobject ...)`
- `SOURCES`: `tst_bench_qmetaobject.cpp`
- `LIBRARIES`: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`

**Dependencies**
- Build-time: Qt internal CMake benchmark helper.
- Link-time: Qt GUI/Widgets/Test modules, matching use of `QTreeView` and QTest benchmarking APIs.

**Integration role**
- Registers this benchmark in QtBase’s benchmark suite under `corelib/kernel/qmetaobject`.
- Ensures the benchmark is built with widget/meta-object-capable modules.

**Risks**
- If module link list changes (for example dropping `Qt::Widgets`), benchmark source will fail due to `QTreeView` dependency.
- Internal macro usage (`qt_internal_add_benchmark`) ties it to Qt’s internal build system conventions.

**Study notes**
- This file is minimal but confirms benchmark classification and module coupling.
- Useful anchor for locating all qmetaobject benchmark binaries in QtBase.

---

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetaobject/tst_bench_qmetaobject.cpp`

**Purpose**
Implements microbenchmarks for `QMetaObject` lookup and normalization paths:
- `indexOfProperty`
- `indexOfMethod`
- `indexOfSignal`
- `indexOfSlot`
- unconnected signal dispatch via `QMetaObject::metacall`
- `QMetaObject::normalizedSignature`

**Important symbols/configuration**
- `class LotsOfSignals : public QObject` with many declared signals to stress method-index lookup/dispatch.
- `class tst_QMetaObject : public QObject` with QTest data-driven benchmark slots.
- `QBENCHMARK` blocks wrap measured operations.
- `QTreeView::staticMetaObject` is the source metaobject for property/method/signal/slot lookup datasets.
- `unconnected_data()` uses selected indices (`9, 32, 33, 64, 65, 70`) to probe different positions.
- Hard assertion: `QCOMPARE(obj->metaObject()->methodCount(), 74)`.
- `QMetaObject::metacall(obj, QMetaObject::InvokeMetaMethod, signal_index + 2, &v)` offsets by 2 for QObject members.
- `normalizedSignature_data()` includes complex const/ref/rvalue/template signatures.
- `QTEST_MAIN(tst_QMetaObject)` + MOC include.

**Dependencies**
- `QtCore` meta-object system (`QObject`, `QMetaObject`, `QMetaMethod`, `QMetaProperty`).
- `QtWidgets/QTreeView` for a real, nontrivial metaobject.
- `qtest.h` for data tables, benchmarks, and test harness.
- Qt string literal helpers (`using namespace Qt::StringLiterals;`, `_ba`).

**Integration role**
- Acts as a regression/perf sentinel for core metaobject operations likely used broadly across signals/slots/property introspection in Qt applications.
- Data-driven approach gives per-member coverage rather than one synthetic lookup.

**Risks**
- `methodCount()==74` expectation is brittle across Qt internals/ABI evolution; method layout changes could fail test independent of performance behavior.
- Index arithmetic in `unconnected()` (`signal_index + 2`) assumes stable QObject method ordering semantics.
- Benchmark realism depends on `QTreeView` metaobject shape; results may drift with upstream API changes.
- `void *v;` is uninitialized before `metacall`; acceptable for this invocation pattern but easy to misread during maintenance.

**Study notes**
- Good reference for how Qt benchmarks metaobject APIs with `QTest` data tables.
- Highlights distinction between generic method lookup vs signal-only/slot-only lookup costs.
- The `normalizedSignature` cases are useful examples of normalization edge patterns (const placement, templates, rvalue refs).

