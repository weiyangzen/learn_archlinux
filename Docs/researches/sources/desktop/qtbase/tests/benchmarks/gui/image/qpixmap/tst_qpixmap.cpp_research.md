# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmap/tst_qpixmap.cpp

Source group: `group-016965-5f337b68faa1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmap/CMakeLists.txt`

- **Purpose**: Declares a Qt benchmark target `tst_bench_qpixmap` for pixmap performance tests.
- **Important symbols/config**:
  - `qt_internal_add_benchmark(...)`: Qt internal CMake macro for benchmark binaries.
  - `SOURCES`: `tst_qpixmap.cpp`.
  - `LIBRARIES`: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`.
- **Dependencies**:
  - Public GUI/test APIs plus **private** GUI internals via `Qt::GuiPrivate`.
- **Integration role**:
  - Hooks this benchmark into QtBase’s benchmark suite; enables test runner integration through Qt Test.
- **Risks**:
  - Private API linkage (`Qt::GuiPrivate`) can be brittle across internal refactors.
- **Study notes**:
  - Build setup is minimal; behavior and benchmark coverage are entirely in `tst_qpixmap.cpp`.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qpixmap/tst_qpixmap.cpp`

- **Purpose**: Microbenchmark suite for `QPixmap` operations: fill, scale, transform, alpha-mask extraction, and decode path via `QImageReader`.
- **Important symbols/config**:
  - Test class: `tst_QPixmap : QObject` with `_data()` + test slot pattern.
  - Benchmark macro: `QBENCHMARK` (Qt Test benchmark harness).
  - Raster helpers: `rasterPixmap(...)` overloads constructing `QPixmap` from `QRasterPlatformPixmap`.
  - Meta-type registrations: `Q_DECLARE_METATYPE(QImage::Format)`, `Qt::AspectRatioMode`, `Qt::TransformationMode`.
  - Entry point: `QTEST_MAIN(tst_QPixmap)`.
- **Dependencies**:
  - Qt test framework (`<qtest.h>`, `QBENCHMARK`, `QFETCH`).
  - GUI/image stack (`QPixmap`, `QImage`, `QImageReader`, `QPainter`, gradients).
  - Private header: `<private/qpixmap_raster_p.h>` for direct raster platform pixmap construction.
- **Integration role**:
  - Benchmarks raster pixmap paths under controlled inputs, helping detect performance regressions in GUI/image code.
  - Exercises both opaque and transparent content in scaling/transform benchmarks.
- **Risks / caveats**:
  - Uses private raster internals (`QRasterPlatformPixmap`), so portability to non-raster backends is limited.
  - `fromImageReader_data()` writes `test.png` in current working directory (`image.save("test.png")`) but never uses/removes it; possible artifact leak.
  - Temporary files in `QDir::tempPath()` use fixed names (`rgb32.jpg`, etc.); concurrent runs could collide.
  - In `scaled_data()`, one row label (`"100x100 => 200x200"`) appears duplicated, which can reduce clarity of result attribution.
- **Study notes**:
  - `fill()` isolates `QPixmap::fill` cost with alpha/no-alpha color cases.
  - `scaled()` and `transformed()` benchmark both opaque and transparent pixmaps per iteration, capturing alpha-path overhead.
  - `mask()` benchmarks `QPixmap::mask()` after drawing a simple diagonal on transparent content; includes size sanity check.
  - `fromImageReader()` does a warmup call before timing decode-to-pixmap conversion, then deletes the generated input file per row.

