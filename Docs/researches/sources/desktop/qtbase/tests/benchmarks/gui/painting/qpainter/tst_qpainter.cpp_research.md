# Research: sources/desktop/qtbase/tests/benchmarks/gui/painting/qpainter/tst_qpainter.cpp

Source group: `group-016978-74debe62f63f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/tests/benchmarks/gui/painting/qpainter/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/gui/painting/qpainter/CMakeLists.txt)

- **Purpose**
  - Declares the `tst_bench_qpainter` benchmark target for Qt’s painting benchmarks.
- **Important symbols/config**
  - `qt_internal_add_benchmark(tst_bench_qpainter ...)`
  - Single source: `tst_qpainter.cpp`
  - Linked modules: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`, `Qt::Widgets`, `Qt::WidgetsPrivate`
- **Dependencies**
  - Public + private Qt GUI/Widgets APIs, indicating this benchmark intentionally reaches internals.
- **Integration role**
  - Build-system entrypoint that registers this benchmark into Qt’s benchmark/test infrastructure.
- **Risks**
  - Private module links (`GuiPrivate`, `WidgetsPrivate`) can break across internal refactors.
  - Benchmark behavior may vary by backend/platform even with same source.
- **Study notes**
  - This file is minimal; most research value is in `tst_qpainter.cpp`.
  - If porting outside Qt’s internal tree, private-module dependency is the first blocker.

### [sources/desktop/qtbase/tests/benchmarks/gui/painting/qpainter/tst_qpainter.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/benchmarks/gui/painting/qpainter/tst_qpainter.cpp)

- **Purpose**
  - Comprehensive microbenchmark suite for `QPainter` raster painting operations: state changes, primitives, pixmap/image blits, clipping, composition, transforms, text, and rounded-rect rendering strategies.
- **Important symbols/config**
  - `tst_QPainter` (`QObject` test class) with many `private slots` benchmark cases.
  - `QBENCHMARK` blocks are the core timing mechanism.
  - `PrimitiveType`, `StateChanges`, `ClipType`, `PrimitiveSet` organize benchmark matrix.
  - `rasterPixmap(...)` helpers force `QRasterPlatformPixmap` usage via private API.
  - Data-driven benchmark generators:
    - `drawLine_data`, `drawPrimitives_data_helper`, `drawPixmapImage_data_helper`, `compositionModes_data`, etc.
  - `QTEST_MAIN(tst_QPainter)` integrates with Qt Test runner.
- **Dependencies**
  - Qt Test (`qtest.h`) for data tables and benchmark harness.
  - Qt GUI painting stack: `QPainter`, `QImage`, `QPixmap`, `QPainterPath`, `QTransform`, `QTileRules`.
  - Private header: `private/qpixmap_raster_p.h` (hard-couples to raster pixmap internals).
- **Integration role**
  - Acts as performance regression signal for painter hot paths (stroke/fill, AA/non-AA, dashed/solid, transform/no transform, format conversions, clip types).
  - Serves as a “behavioral workload catalog” of common and stress rendering patterns, not correctness tests.
- **Risks**
  - **Benchmark noise sensitivity:** many tests create/setup surfaces inside test bodies; setup cost can partially contaminate operation timing.
  - **Combinatorial explosion:** broad format/type/size matrices can increase runtime and make CI timing unstable.
  - **Private API reliance:** `QRasterPlatformPixmap` may change internally.
  - **Backend specificity:** explicitly raster-focused; results are not representative of GPU-accelerated paths.
  - **No output verification:** performance-only; rendering correctness regressions may pass unnoticed.
- **Study notes**
  - Read by scenario families: line drawing, image/pixmap transfer, primitive fill/stroke, clipping, rounded-rect alternatives, transformed image cases.
  - Compare paired cases to isolate cost drivers:
    - clipped vs unclipped
    - antialiased vs non-AA
    - source/target format combinations
    - direct rounded-rect draw vs pre-rendered image vs border-pixmap tiling
  - `syncState()` calls before some `QBENCHMARK` blocks are intentional to reduce deferred-state effects.

