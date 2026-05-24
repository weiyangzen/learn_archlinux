# Research: sources/desktop/qtbase/tests/benchmarks/gui/painting/qtbench/benchmarktests.h

Source group: `group-016981-54f92e499602`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/painting/qtbench/CMakeLists.txt`
- **Purpose**: Defines one Qt benchmark executable target, `tst_bench_qtbench`, built from `tst_qtbench.cpp`.
- **Important configuration**:
  - Uses `qt_internal_add_benchmark(...)`, so this target is integrated into Qt’s internal benchmark/test infrastructure.
  - Links `Qt::Gui`, `Qt::Test`, `Qt::Widgets`, matching GUI painting + QTest runtime needs.
- **Dependencies**: CMake Qt internal macros plus GUI/Test/Widgets modules.
- **Integration role**: Build-system entry point that wires the benchmark source into the Qt test/benchmark suite.
- **Risks**: Minimal in this file; main coupling risk is reliance on Qt internal CMake API (`qt_internal_add_benchmark`) rather than generic public CMake patterns.
- **Study notes**: If adding new source files or module usage, this is where target sources/libs must be updated.

## `sources/desktop/qtbase/tests/benchmarks/gui/painting/qtbench/benchmarktests.h`
- **Purpose**: Defines the benchmark abstraction (`Benchmark`) and a large catalog of concrete painting/text benchmark scenarios used by the test driver.
- **Important symbols/configuration**:
  - `Benchmark`: lifecycle contract via `begin(QPainter*, iterations)`, `draw(...)`, `end(...)`, plus `name()` and benchmark tile `size()`.
  - `PaintingRectAdjuster`: tiles benchmark rects across widget bounds and tracks when screen space is filled.
  - Concrete benchmark types include:
    - Primitive fill/draw: `FillRectBenchmark`, `DrawRectBenchmark`, `RoundRectBenchmark`, `ArcsBenchmark`, `LinesBenchmark`.
    - Image/pixmap paths: `DrawImage`, `DrawScaledImage`, `DrawTransformedImage`, `ImageFillRectBenchmark`.
    - Text paths: `DrawText` with modes (`PainterMode`, `LayoutMode`, `DocumentMode`, `PixmapMode`, `StaticText...`).
    - Clipping variants: `ClippedDrawRectBenchmark` with region/path/AA combinations.
- **Dependencies**:
  - Heavy Qt GUI stack: `QPainter`, `QImage/QPixmap`, `QTextDocument/QTextLayout/QStaticText`, `QPainterPath`, `QRegion`, `QRandomGenerator`, etc.
- **Integration role**: Provides reusable benchmark units consumed by `tst_qtbench.cpp`; each unit encapsulates painter setup + draw behavior + display name.
- **Risks / caveats**:
  - Randomized setup (`QRandomGenerator::global()` colors/image pattern size) can reduce run-to-run reproducibility.
  - Painter-state assumptions vary by class; some alter transform/clip/hints and rely on caller lifecycle discipline.
  - Raw pointer usage (`Benchmark*`) with no ownership in this header; owner must manage lifetime.
- **Study notes**:
  - `name()` strings encode test parameters and become row labels in QTest.
  - `DrawText` is the most feature-rich and likely central for text-rendering backend comparisons.

## `sources/desktop/qtbase/tests/benchmarks/gui/painting/qtbench/tst_qtbench.cpp`
- **Purpose**: Implements the executable benchmark test: instantiates benchmarks, renders repeatedly in a widget, and reports timing to QTest.
- **Important symbols/configuration**:
  - `BenchWidget`:
    - Runs drawing in `paintEvent`.
    - Performs 100 draw calls per paint pass.
    - Warmup/termination heuristic: warm up until `>=5` iterations or `>=500ms`; then collect timings, stop when `>=50` samples, or `>=5000ms`, or `>=2000ms` with stddev `<4%`.
    - Reports **minimum** observed iteration time as final result.
  - `tst_QtBench::qtBench_data()`:
    - Registers `void* benchmark` column.
    - Builds multiple `DrawText` variants (short/mid/long/super-long text × several rendering modes).
    - Adds one QTest row per benchmark instance.
  - `tst_QtBench::qtBench()`:
    - Creates/shows widget, waits for exposure, pumps event loop until done, then calls `QTest::setBenchmarkResult(..., WalltimeMilliseconds)`.
- **Dependencies**:
  - QTest framework (`QTEST_MAIN`, data-driven rows, benchmark result API).
  - QtWidgets paint pipeline (`QWidget`, `QPainter`, event loop processing).
  - Benchmark class family from `benchmarktests.h`.
- **Integration role**: Runtime harness connecting benchmark definitions to Qt’s benchmark reporting pipeline.
- **Risks / caveats**:
  - Measures wall-clock GUI painting under event-loop/window-system conditions; results can vary with compositor/display/driver load.
  - Uses min-sample reporting, favoring best-case latency over central tendency.
  - `void*` + `reinterpret_cast` in QTest row transport is type-unsafe (though controlled here).
  - Busy update/processEvents loop may still include scheduling noise.
- **Study notes**:
  - To expand coverage, append new `Benchmark` instances in `qtBench_data()` and keep ownership in `benchmarks` for cleanup.
  - Current workload focuses on text-rendering modes; many other benchmark classes in the header are available for future rows.

