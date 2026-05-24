# Research: sources/desktop/qtbase/tests/benchmarks/gui/text/qtext/CMakeLists.txt

Source group: `group-016986-db7d65e6533e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qtext/CMakeLists.txt`

- **Purpose**: Declares a Qt benchmark binary `tst_bench_QText` for text/layout/document performance tests.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(tst_bench_QText ...)`
  - Source set is only `main.cpp`.
  - Links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`.
- **Dependencies**:
  - Public GUI/text APIs (`Qt::Gui`), Qt test harness (`Qt::Test`), and private GUI internals (`Qt::GuiPrivate`).
- **Integration role**:
  - Wires this benchmark into QtBase’s benchmark suite so it runs under Qt’s test/benchmark infrastructure.
- **Risks**:
  - Dependence on `Qt::GuiPrivate` can make tests sensitive to private API/internal behavior changes.
- **Study notes**:
  - This file is minimal by design; benchmark scope and behavior are entirely in `main.cpp`.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qtext/bidi.txt`

- **Purpose**: Test data file for shaping benchmarks, especially multilingual and bidi-heavy text.
- **Important symbols/configuration**:
  - Alternating lines: a row label (`chinese`, `hebrew-bidi`) followed by paragraph content.
  - UTF-8 content with CJK and Hebrew/Yiddish-script text.
- **Dependencies**:
  - Loaded by `QFINDTESTDATA("bidi.txt")` + `QFile` + UTF-8 decode in `shaping_data()`.
- **Integration role**:
  - Supplies realistic script complexity for `QTextLayout` shaping benchmarks; each pair becomes a `QTest::newRow`.
- **Risks**:
  - Parser assumes even line count after empty-line skipping; formatting edits can break benchmark setup.
  - Encoding must remain valid UTF-8; corruption will invalidate shaping scenarios.
- **Study notes**:
  - The file is structured as lightweight table-driven input without explicit metadata; ordering directly affects row names.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qtext/main.cpp`

- **Purpose**: Implements microbenchmarks for Qt text stack: HTML parsing, shaping, layout, formatting, painting, and ODF serialization.
- **Important symbols/configuration**:
  - Test class: `tst_QText : QObject` with `Q_OBJECT`.
  - Benchmark harness: `QBENCHMARK`, row-driven data via `QTest::addColumn/newRow/QFETCH`.
  - Compile-time gating: `#ifndef QT_NO_TEXTHTMLPARSER` for HTML-related benchmarks.
  - Data registration: `Q_DECLARE_METATYPE(QList<QTextLayout::FormatRange>)`.
  - Utility: `setupTextLayout(...)` centralizes line creation/positioning and size computation.
- **Dependencies**:
  - Core Qt text/rendering classes: `QTextDocument`, `QTextLayout`, `QTextCursor`, `QTextDocumentWriter`, `QPainter`, `QPixmap`.
  - IO/data: `QFile`, `QBuffer`, `QFINDTESTDATA`.
  - Qt Test framework for benchmark execution.
- **Integration role**:
  - Provides performance regression coverage for key text paths used by Qt GUI apps, including script shaping and raster paint paths.
- **Risks / caveats**:
  - Several benchmarks allocate `QTextDocument*` without cleanup (`document()`, `paintDocToPixmap*()`), which can skew long-run measurements via memory growth.
  - `formattedLayout_data()` builds `long-many` ranges from `m_lorem.repeated(100)` but passes `m_shortLorem` to the row; range/text mismatch may weaken intended stress profile.
  - Results are environment-sensitive (font availability/loading, raster backend behavior, platform rendering differences).
  - `shaping_data()` hard-fails if `bidi.txt` missing/too short; test packaging/path correctness is required.
- **Study notes**:
  - The suite measures isolated operations, not end-to-end UI throughput.
  - First-pass warmup in `shaping()` is intentional to reduce font-load noise in timed iterations.
  - Two pixmap-clear strategies are compared (`img.fill` vs painter composition/fill), useful for paint-path cost attribution.

