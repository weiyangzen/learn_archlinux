# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagescale/tst_qimagescale.cpp

Source group: `group-016964-2aefb2d64583`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagescale/CMakeLists.txt`

- **Purpose**: Defines the Qt benchmark target for QImage scaling performance tests.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(tst_bench_imageScale ...)`: registers a benchmark executable.
  - `SOURCES`: `tst_qimagescale.cpp`.
  - `LIBRARIES`: links `Qt::Gui` (image operations) and `Qt::Test` (QTest/QBENCHMARK framework).
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_benchmark`).
  - Qt modules: Gui + Test.
- **Integration role**:
  - Hooks this benchmark into QtBase’s benchmark suite so CI/devs can run scaling perf measurements.
- **Risks / caveats**:
  - Uses internal Qt CMake helper; portability outside Qt’s build system is limited.
- **Study notes**:
  - This file is minimal glue; all behavioral details live in `tst_qimagescale.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagescale/tst_qimagescale.cpp`

- **Purpose**: Benchmarks `QImage::scaled()` with smooth transformation for two pixel formats (`RGB32`, `ARGB32_Premultiplied`) across multiple resize shapes.
- **Important symbols/configuration**:
  - Test class: `tst_QImageScale : QObject`.
  - Benchmark slots:
    - `scaleRgb32_data()` / `scaleRgb32()`
    - `scaleArgb32pm_data()` / `scaleArgb32pm()`
  - Data columns via QTest:
    - `QImage inputImage`
    - `QSize outputSize`
  - Benchmark operation:
    - `inputImage.scaled(outputSize, Qt::IgnoreAspectRatio, Qt::SmoothTransformation)`
  - Anti-optimization guard:
    - `volatile QImage output; (void)output;`
  - Image generators:
    - `generateImageRgb32(...)` fills via `qRgb(x, y, x ^ y)`.
    - `generateImageArgb32(...)` fills raw bytes via XOR pattern, then converted to premultiplied format for ARGB case.
  - Entry point: `QTEST_MAIN(tst_QImageScale)`.
- **Dependencies**:
  - `qtest.h` / Qt Test macros (`QBENCHMARK`, `QFETCH`, `QTest::newRow`, etc.).
  - `QImage`, `QSize`, `QRgb`, format conversion APIs from Qt Gui.
- **Integration role**:
  - Serves as a microbenchmark for image scaling throughput/regressions in Qt’s GUI/image pipeline.
  - Exercises both upscale/downscale and non-uniform resizing (e.g., `2000x500`, `500x2000`).
- **Risks / caveats**:
  - Benchmarks only one transformation mode (`SmoothTransformation`) and ignores aspect ratio; does not represent all real-world paths.
  - Single input base size (`1000x1000`) may miss size-dependent behavior.
  - Synthetic pixel patterns may not match natural-image cache/computation characteristics.
  - `ARGB32` path benchmarks premultiplied data after conversion, not raw `Format_ARGB32` scaling directly.
- **Study notes**:
  - Good file for understanding Qt benchmark structure: `_data()` defines matrix, slot performs measured operation.
  - Compare results across format paths to detect format-specific scaling regressions.

