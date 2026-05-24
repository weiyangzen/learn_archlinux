# Research: sources/desktop/qtbase/tests/benchmarks/gui/text/qtextdocument/CMakeLists.txt

Source group: `group-016987-fce980f21101`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/gui/text/qtextdocument/CMakeLists.txt`

- **Purpose**: Declares a Qt benchmark target for `QTextDocument`-related performance testing.
- **Important symbols/configuration**:
  - `qt_internal_add_benchmark(tst_bench_QTextDocument ...)`: internal Qt build macro creating a benchmark executable.
  - `SOURCES main.cpp`: single source file drives the benchmark.
  - `LIBRARIES Qt::Gui Qt::GuiPrivate Qt::Test`: links public GUI API, private GUI internals, and Qt test/benchmark framework.
- **Dependencies**:
  - Qt build system internals (`qt_internal_add_benchmark`).
  - Modules: `Gui`, `GuiPrivate`, `Test`.
- **Integration role**:
  - Registers this benchmark in Qt’s benchmark suite under GUI/text area.
  - Ensures the test binary is built with access needed for text-richness heuristics and benchmarking APIs.
- **Risks**:
  - Use of `Qt::GuiPrivate` couples benchmark to private API packaging/build details.
  - Internal macro implies this is not a standalone CMake pattern outside Qt’s superbuild.
- **Study notes**:
  - Good entry point for understanding how Qt benchmark binaries are wired.
  - Compare with other benchmark `CMakeLists.txt` files to identify common benchmark target conventions.

### `sources/desktop/qtbase/tests/benchmarks/gui/text/qtextdocument/main.cpp`

- **Purpose**: Benchmarks `Qt::mightBeRichText(QString)` across representative input patterns and validates expected boolean outcomes while timing execution.
- **Important symbols/configuration**:
  - `class tst_QTextDocument : public QObject` with Qt test private slots.
  - `mightBeRichText_data()`: table-driven test data setup using `QTest::addColumn` + `QTest::newRow`.
  - `mightBeRichText()`: fetches row data via `QFETCH`, runs assertion inside `QBENCHMARK`.
  - `QCOMPARE(isMaybeRichText, Qt::mightBeRichText(source))`: correctness check embedded in benchmark loop.
  - `QTEST_MAIN(tst_QTextDocument)`: generates main entry for Qt test runner.
  - `#include "main.moc"`: enables Qt meta-object compilation for signals/slots metadata.
- **Dependencies**:
  - Headers: `QTextDocument`, `qtest.h`, `QDebug` (included but not used in shown file).
  - Runtime/framework: Qt Testlib benchmarking harness (`QBENCHMARK`) and data-driven testing APIs.
- **Integration role**:
  - Serves as a micro-benchmark in QtBase to track cost of rich-text detection heuristics.
  - Also guards behavior expectations for edge cases (`<br/>`, malformed tags, plain text, XML/DOCTYPE header).
- **Risks**:
  - Benchmark includes `QCOMPARE`; assertion overhead is part of measured block, so pure function timing is not isolated.
  - Data set is small and handcrafted; may miss pathological real-world strings or Unicode-heavy cases.
  - “Might be rich text” is heuristic by design; expected outcomes may shift if parser heuristics evolve, causing benchmark/test churn.
- **Study notes**:
  - Case matrix reveals intended heuristic boundaries: valid tag forms accepted, malformed spacing/tag closures rejected.
  - Useful for regression tracking when changing text parser heuristics or fast-path scanning logic.
  - If extending, keep deterministic expected booleans and add representative long-input cases to study scaling behavior.

