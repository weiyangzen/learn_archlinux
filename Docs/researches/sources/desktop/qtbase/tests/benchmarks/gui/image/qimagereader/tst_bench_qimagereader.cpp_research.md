# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/tst_bench_qimagereader.cpp

Source group: `group-016958-0acebb312683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/CMakeLists.txt`

**Purpose**
Defines the `tst_bench_qimagereader` benchmark target for Qt’s image reader performance tests.

**Important symbols / configuration**
- `qt_internal_add_benchmark(tst_bench_qimagereader ...)`
  - Source: `tst_bench_qimagereader.cpp`
  - Links: `Qt::CorePrivate`, `Qt::Gui`, `Qt::Test`
- Conditional feature gates:
  - `QT_FEATURE_gif` -> adds `QTEST_HAVE_GIF`
  - `QT_FEATURE_jpeg` -> adds `QTEST_HAVE_JPEG`

**Dependencies**
- Public test/runtime modules: `Qt::Gui`, `Qt::Test`
- Private API usage enabled via `Qt::CorePrivate` (needed by `QFactoryLoader` private header in test code)

**Integration role**
This is the build glue that enables/limits benchmark coverage by codec support in the current Qt build (GIF/JPEG rows appear only when features are enabled).

**Risks**
- Private module dependency (`Qt::CorePrivate`) makes this benchmark sensitive to internal API changes.
- Feature-conditional defines can make benchmark datasets differ across environments, reducing cross-machine comparability.

**Study notes**
- `QTEST_HAVE_GIF` / `QTEST_HAVE_JPEG` are compile-time switches; missing features remove rows entirely, not just runtime skips.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/tst_bench_qimagereader.cpp`

**Purpose**
Implements microbenchmarks for image I/O plugin lookup and `QImageReader` decode/transform operations across multiple image formats.

**Important symbols / configuration**
- Test class: `tst_bench_QImageReader : QObject`
- Data corpus: `images` list of `(filename, format)` pairs, expanded conditionally by `QTEST_HAVE_JPEG` / `QTEST_HAVE_GIF`.
- Test data root: `prefix = QFINDTESTDATA("images/")` in `initTestCase()`.
- Private plugin loader:  
  `QFactoryLoader m_loader{QImageIOHandlerFactoryInterface_iid, "/imageformats"}`
- Benchmarks:
  - `rawFactoryLoader_keyMap()`: cost of retrieving plugin key map
  - `rawFactoryLoader_instance()`: plugin instance creation/deletion loop
  - `readImage()`: decode full image
  - `setScaledSize()`: decode with `setScaledSize`
  - `setClipRect()`: decode clipped rect
  - `setScaledClipRect()`: scaled decode + scaled clip rect

**Dependencies**
- Qt Test framework (`QTEST_MAIN`, `QBENCHMARK`, `QFETCH`, `QTest::newRow`)
- Image stack (`QImageReader`, `QImage`)
- Qt private header: `<QtCore/private/qfactoryloader_p.h>` (requires `Qt::CorePrivate`)
- External runtime dependency on available image format plugins and test image assets

**Integration role**
Part of `qtbase/tests/benchmarks/gui/image`: provides regression/perf signal for plugin discovery and image decoding paths, including common transformations (scale/clip).

**Risks**
- Environment-sensitive outcomes:
  - If no image plugins found, loader benchmarks `QSKIP`.
  - Format coverage varies with compile-time feature flags and installed plugins.
- Potential data bug in `setScaledSize_data()`:
  - Condition checks `file == "teapot"` while dataset uses `"teapot.ppm"`, so intended size override to `(400,400)` never triggers.
- Assertions may be format/handler dependent:
  - `QCOMPARE(image.size(), newSize)` and rect equality assume exact behavior across handlers.

**Study notes**
- Good example of Qt benchmark pattern: `_data()` row generation + `QBENCHMARK` loops.
- Includes unused metatype typedefs (`QStringMap`, `QIntList`) and several includes not used by current code, suggesting legacy carryover.

