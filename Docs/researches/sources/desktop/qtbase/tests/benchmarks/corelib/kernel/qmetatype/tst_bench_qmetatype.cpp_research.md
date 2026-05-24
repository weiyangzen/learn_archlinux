# Research: sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetatype/tst_bench_qmetatype.cpp

Source group: `group-016895-8949d9cd5b9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetatype/CMakeLists.txt`

- **Purpose:** Declares the `tst_bench_qmetatype` benchmark target for Qt’s benchmark test suite.
- **Important symbols/configuration:** Uses `qt_internal_add_benchmark(...)` with one source file (`tst_bench_qmetatype.cpp`) and links `Qt::Test`.
- **Dependencies:** Qt build system internals (`qt_internal_add_benchmark`) and Qt Test module.
- **Integration role:** Build-system entrypoint that wires this benchmark into `qtbase` benchmark runs under `corelib/kernel/qmetatype`.
- **Risks/observations:** Minimal file; main risk is build breakage only if source path/target naming changes.
- **Study notes:** Confirms this is a benchmark (not correctness test) and that performance measurements are expected through Qt Test’s benchmarking macros.

### FILE: `sources/desktop/qtbase/tests/benchmarks/corelib/kernel/qmetatype/tst_bench_qmetatype.cpp`

- **Purpose:** Benchmarks `QMetaType` hot paths: name lookup (`fromName`), reverse lookup (`name()`), registration checks (`isRegistered`), and in-place construction/destruction.
- **Important symbols/configuration:**  
  - Test class `tst_QMetaType` with many `private slots` benchmark cases and `_data()` providers.  
  - `QBENCHMARK` loops with high iteration counts (10k–500k) to measure steady-state cost.  
  - `Q_DECLARE_METATYPE(BigClass)` and `qRegisterMetaType<Foo>("Foo")` cover custom type behavior.  
  - Uses `QMetaType::User`, `FirstCoreType`, `LastCoreType`, `Void` boundaries for dataset generation.  
  - Memory path benchmarks use `qMallocAligned`/`qFreeAligned`, `construct`, `destruct`, `create`, `destroy`.
- **Dependencies:** `qtest.h` (Qt Test framework/macros), `QtCore/qmetatype.h`, Qt meta-type registry behavior, aligned allocation helpers from QtCore.
- **Integration role:** Performance guardrail for `QMetaType` internals in `qtbase`; helps detect regressions in meta-type lookup/registration/object lifecycle costs.
- **Risks/observations:**  
  - `constructInPlaceCopyStaticLess()` currently duplicates `constructInPlaceCopy()` logic; despite its name, no visible “static-less” variant behavior in this file.  
  - Benchmarks depend on global registration state (`qRegisterMetaType`), so ordering/shared process state could influence some timings.  
  - Includes non-normalized names with trailing spaces (`"Foo "`, `"Bar "`) to exercise normalization/failed lookup path.
- **Study notes:**  
  - Data-driven rows iterate all valid builtin types below `QMetaType::User`, so coverage tracks Qt’s builtin type table automatically.  
  - Negative-path benchmarks (`not registered`, invalid type id `-1`) are intentionally measured, indicating lookup miss cost matters.  
  - `QTEST_MAIN` + generated MOC include shows this is standard Qt autotest/benchmark harness wiring.

