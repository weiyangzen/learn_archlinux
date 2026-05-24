# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimageconversion/tst_qimageconversion.cpp

Source group: `group-016957-e29b225b4161`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimageconversion/CMakeLists.txt`

- **Purpose**
  - Declares a Qt benchmark target `tst_bench_imageConversion` for measuring `QImage` format-conversion performance.
- **Important symbols/configuration**
  - `qt_internal_add_benchmark(...)` creates the benchmark binary from `tst_qimageconversion.cpp`.
  - Links `Qt::Gui` (image types/conversion code) and `Qt::Test` (QTest/QBENCHMARK harness).
  - Conditional defines via `qt_internal_extend_target`:
    - `QT_FEATURE_gif` -> `QTEST_HAVE_GIF`
    - `QT_FEATURE_jpeg` -> `QTEST_HAVE_JPEG`
- **Dependencies**
  - Qt internal CMake macros and feature flags.
  - Qt modules: Gui + Test.
- **Integration role**
  - Build-system entrypoint wiring this benchmark into Qt’s benchmark suite; feature defines allow codec-dependent benchmark code paths when present.
- **Risks**
  - Feature defines are set here but this specific source snippet does not consume them, so they may be legacy/prep for optional test paths elsewhere.
  - Internal macros (`qt_internal_*`) are Qt build-system specific; portability outside Qt’s tree is low.
- **Study notes**
  - Confirm whether `QTEST_HAVE_GIF/JPEG` are used in this benchmark or shared headers to avoid dead configuration.
  - Check how this benchmark is scheduled/collected in CI perf dashboards.

---

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimageconversion/tst_qimageconversion.cpp`

- **Purpose**
  - Microbenchmark suite for `QImage::convertToFormat()` across many pixel formats, sizes, and round-trip scenarios.
- **Important symbols/configuration**
  - Test class: `tst_QImageConversion` with `Q_OBJECT`.
  - Benchmark slots grouped by conversion families:
    - `convertRgb888ToRgb32`, `convertRgb888ToRgbx8888`, `convertRgb32ToRgb888`
    - `convertRgb16`, `convertRgb32`
    - `convertGeneric`
    - `convertGenericInplace` (move-based two-step roundtrip)
  - `Q_DECLARE_METATYPE(QImage::Format)` enables `QImage::Format` in QTest data tables.
  - `QBENCHMARK` wraps measured code; `output.constBits()` forces materialization/use of converted image data.
  - Data generators:
    - `generateImageRgb888`, `generateImageRgb16`, `generateImageRgb32`, `generateImageArgb32`.
- **Dependencies**
  - `qtest.h` / QTest data-driven benchmark framework.
  - `QImage`, `QRgb`, `qRgb`, `qRgba`, and related QtGui pixel-format enums.
  - Implicit dependency on Qt’s architecture-specific conversion backends (e.g., comments mention SSSE3 threshold behavior).
- **Integration role**
  - Provides perf coverage for both hot-path conversions (RGB888/RGB32/RGBX8888) and broad generic conversions including premultiplied/non-premultiplied alpha and 30-bit/64-bit formats.
  - Helps detect regressions in conversion kernels and dispatch logic across common and edge-case formats.
- **Risks**
  - Benchmarks are throughput-focused; they do not assert pixel correctness, only timing.
  - Synthetic image patterns (`x ^ y`, clamped alpha) may not reflect real image distributions; branch/cache behavior could differ from production workloads.
  - `convertGenericInplace` uses move/roundtrip patterns that stress allocation/ownership semantics as much as conversion speed, which can blur root-cause attribution.
  - Fixed image sizes (often `1000x1000`, some very tall images) may bias results toward certain vectorization/cache effects.
- **Study notes**
  - Compare results by width buckets (3/8/16/etc.) to infer SIMD path thresholds and scalar fallbacks.
  - Separate “format math cost” from “allocation/copy cost” by adding/controling in-place vs out-of-place variants when extending.
  - If investigating regressions, map each row label to underlying conversion function families in QtGui image conversion internals.

