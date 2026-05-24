# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/blendbench/CMakeLists.txt

Source group: `group-016956-d735dc9cc8ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE 1: [sources/desktop/qtbase/tests/benchmarks/gui/image/blendbench/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/gui/image/blendbench/CMakeLists.txt)
- **Purpose**: Declares a Qt benchmark executable `tst_bench_blendbench` with a single source file (`main.cpp`).
- **Important configuration**:
  - Uses `qt_internal_add_benchmark(...)`, so this target is integrated into Qt’s internal benchmark/test infrastructure.
  - Links only `Qt::Gui` and `Qt::Test`, matching painting + benchmark APIs used in the source.
- **Dependencies**: CMake Qt internal macros, Qt GUI module, Qt Test module.
- **Integration role**: Build-system entry point that makes this benchmark discoverable/runnable as part of QtBase benchmark suites.
- **Risks / notes**:
  - Internal macro (`qt_internal_add_benchmark`) implies this is not standalone consumer CMake style; it depends on Qt’s in-repo build conventions.
  - No per-platform options here; performance behavior is delegated entirely to runtime/backend.

### FILE 2: [sources/desktop/qtbase/tests/benchmarks/gui/image/blendbench/main.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/gui/image/blendbench/main.cpp)
- **Purpose**: Microbenchmark suite for `QPainter` blending/composition performance across composition modes, brush types, alpha opacity, and source-memory alignment.
- **Important symbols/configuration**:
  - `paint(QPaintDevice*)`: prepares a gradient ellipse source image used for image-brush blending tests.
  - `compositionModes[]`: names for 24 tested blend/composition modes (core + SVG-like blend modes).
  - `BrushType` + `brushTypes[]`: test matrix dimension (`ImageBrush`, `SolidBrush`).
  - `BlendBench` test slots:
    - `blendBench_data()` / `blendBench()`: baseline composition benchmark.
    - `blendBenchAlpha_data()` / `blendBenchAlpha()`: same but with painter opacity `0.7f`.
    - `unalignedBlendArgb32_data()` / `unalignedBlendArgb32()`: measures alignment impact (`0/4/8/12` byte offset) for ARGB32 source image.
  - `QBENCHMARK` blocks: timing scope for draw calls.
  - `--extended` runtime arg: switches tested composition modes from `[0..11]` to `[12..23]`.
- **Dependencies**:
  - Qt GUI: `QImage`, `QPainter`, `QBrush`, gradients, composition modes.
  - Qt Test: data-driven benchmarks (`QTest::addColumn`, `QTest::newRow`, `QFETCH`, `QBENCHMARK`, `QTEST_MAIN`).
  - Aligned allocation helpers: `qMallocAligned` / `qFreeAligned`.
- **Integration role**:
  - Provides repeatable low-level rendering benchmarks used to track regressions/improvements in Qt raster paint engine and SIMD-sensitive code paths.
  - Parameterized rows give comparable performance slices by mode/brush/alignment.
- **Risks / caveats**:
  - `compositionMode` is passed as `int` then cast to `QPainter::CompositionMode`; this assumes enum numeric stability/order.
  - In `paint()`, `g.setColorAt(0, ...)` is called twice (magenta then white) at the same stop; earlier value is effectively overridden, which may be accidental or intentional simplification.
  - Benchmark reflects this exact workload (512/1024 sizes, ARGB32 premultiplied, single draw op); results may not generalize to other formats/backends/hardware.
  - Alignment benchmark isolates source misalignment while keeping destination aligned; it intentionally does not cover full src/dst alignment matrix.
- **Study notes**:
  - Compare `blendBench` vs `blendBenchAlpha` deltas to estimate extra cost of global opacity in composition.
  - Use `--extended` to examine less-common blend modes separately from default core modes.
  - `unalignedBlendArgb32` is a useful probe for SIMD path sensitivity and potential alignment regressions.

