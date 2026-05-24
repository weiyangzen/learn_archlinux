# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qproperty/tst_bench_qproperty.cpp

Source group: `group-016897-1d84bf5070b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qproperty/CMakeLists.txt`
- **Purpose**: Registers a Qt benchmark target `tst_bench_qproperty` for measuring `QProperty`-related behavior.
- **Important configuration**:
  - `qt_internal_add_benchmark(...)` declares benchmark executable wiring.
  - Sources: `tst_bench_qproperty.cpp`, `propertytester.h`.
  - Linked libs: `Qt::Core`, `Qt::Test`.
- **Dependencies**: Qt internal CMake API, Core runtime/meta-object/property system, Qt Test benchmark framework.
- **Integration role**: Entry point that makes this benchmark part of the qtbase benchmark suite; without this file, tests won’t build/run in benchmark jobs.
- **Risks**:
  - Uses Qt internal macro (`qt_internal_add_benchmark`), so portability outside Qt’s own build system is limited.
  - Benchmark coverage is only what listed sources implement; no runtime guards/config toggles here.
- **Study notes**: Start here to confirm build wiring and target name used by CI or local benchmark invocation.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qproperty/propertytester.h`
- **Purpose**: Defines `PropertyTester`, a small QObject fixture exposing three property styles for benchmark comparison.
- **Important symbols/configuration**:
  - Legacy signal-based properties: `xOld`, `yOld` with manual setters and `NOTIFY`.
  - New bindable properties: `x`, `y` as `QProperty<int>` with `BINDABLE`.
  - Notifying bindable properties: `xNotified`, `yNotified` via `Q_OBJECT_BINDABLE_PROPERTY(...)` and explicit notify signals.
  - Helper bindable accessors: `xBindable()`, `yBindable()`, `xNotifiedBindable()`, `yNotifiedBindable()`.
- **Dependencies**: `QObject`, `QProperty`, Qt Meta-Object system (`Q_OBJECT`, `Q_PROPERTY`, signals).
- **Integration role**: Shared test object used by all benchmark cases to isolate overhead of:
  - string/meta-object property access vs direct C++ access
  - classic signal-slot propagation vs `QProperty` binding engine
  - notifying bindable variant behavior
- **Risks**:
  - Lambdas in benchmarks capture tester by reference; safe here due to scoped lifetime but fragile if reused asynchronously.
  - Manual old-style setters include change checks; comparison with `QProperty` semantics is close but not perfectly identical in all edge cases.
- **Study notes**: This file is the semantic baseline; understand each property family before interpreting benchmark numbers.

### `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qproperty/tst_bench_qproperty.cpp`
- **Purpose**: Implements microbenchmarks comparing old QObject property change propagation and new `QProperty` bindings across access paths and read patterns.
- **Important symbols/configuration**:
  - Test class: `tst_QProperty` with 12 benchmark slots grouped as:
    - `cppOldBinding*`
    - `cppNewBinding*`
    - `cppNotifying*`
  - Each group has variants:
    - normal loop with per-iteration validation (`...Binding`, `...Direct`, `...Notifying`, `...NotifyingDirect`)
    - write-only loop with one final validation (`...ReadOnce` variants)
  - `QBENCHMARK` macro wraps measured region.
  - Reflection path uses `setProperty/property("name")`; direct path uses typed setters/fields.
- **Dependencies**: `QScopedPointer`, `QProperty`, `qtest.h`, fixture from `propertytester.h`, Qt test runner via `QTEST_MAIN`.
- **Integration role**: Produces benchmark data used to evaluate runtime costs of property systems and API usage choices in Qt Core.
- **Risks**:
  - Microbenchmark sensitivity: tiny structural differences (validation in loop, indirect string lookup, lambda capture) can dominate results.
  - Binding setup cost is excluded from timed region; results focus on update/read cost, not end-to-end initialization.
  - `QFAIL("boo")` branches can perturb branch prediction, though only on failure path.
- **Study notes**:
  - Compare direct vs meta-object calls to isolate reflection overhead.
  - Compare `ReadOnce` vs per-iteration read to separate write/update propagation from repeated read/check cost.
  - `cppNotifying*` specifically tests `Q_OBJECT_BINDABLE_PROPERTY` + notify signal path versus plain `QProperty` bindable fields.

