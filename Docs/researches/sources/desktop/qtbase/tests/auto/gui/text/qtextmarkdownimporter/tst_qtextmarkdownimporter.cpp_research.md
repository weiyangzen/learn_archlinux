# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextmarkdownimporter/tst_qtextmarkdownimporter.cpp

Source group: `group-016299-e14675acdbe2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextmarkdownimporter/CMakeLists.txt`

**Purpose**
- Declares and wires the `tst_qtextmarkdownimporter` auto-test target for QtGui text/markdown import behavior.

**Important symbols/configuration**
- Standalone gate:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test data collection:
  - `file(GLOB_RECURSE test_data RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} data/*)`.
- Test target:
  - `qt_internal_add_test(tst_qtextmarkdownimporter ...)`.
  - `SOURCES`: `tst_qtextmarkdownimporter.cpp`.
  - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
  - `TESTDATA`: globbed `data/*`.

**Dependencies**
- Qt internal test infra (`Qt6BuildInternals`, `qt_internal_add_test`).
- Private Qt modules (`CorePrivate`, `GuiPrivate`), indicating internal API coverage.

**Integration role**
- Registers this test in Qt’s auto-test pipeline and packages markdown fixture files with the test binary.

**Risks**
- `GLOB_RECURSE` can make test inputs implicitly change as files are added/removed.
- Private library linkage can break with internal refactors even if public API is stable.

**Study notes**
- Data-driven behavior is heavily fixture-dependent; `data/` content is part of the effective test spec.
- Standalone-vs-in-tree branch is important when reproducing locally.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextmarkdownimporter/tst_qtextmarkdownimporter.cpp`

**Purpose**
- End-to-end regression/behavior test suite for markdown import into `QTextDocument`, with emphasis on block structure, spans, list semantics, fenced code metadata, front matter, pathological inputs, and raw-text conversion correctness.

**Important symbols/configuration**
- `Q_LOGGING_CATEGORY(lcTests, "qt.text.tests")` for per-test diagnostics.
- `tst_QTextMarkdownImporter` test class with many `private slots` test cases.
- `CharFormat` enum + flags (`Normal`, `Italic`, `Bold`, `Underlined`, `Strikeout`, `Mono`, `Link`) used to verify nested span formatting.
- `isMainFontFixed()` detects monospaced default font and conditionally applies `QEXPECT_FAIL` for known rewrite instability (`QTBUG-103484`).
- Uses both:
  - `QTextMarkdownImporter(&doc, QTextMarkdownImporter::DialectGitHub).import(...)`
  - `QTextDocument::setMarkdown(...)`
- `QTEST_MAIN(...)` registers test entry point.

**Dependencies**
- Qt Test (`QTest`, `QCOMPARE`, `QFETCH`, data tables).
- Qt GUI/Text stack (`QTextDocument`, `QTextBlock`, `QTextCursor`, `QTextList`, `QTextFormat`).
- Private importer header: `<private/qtextmarkdownimporter_p.h>`.
- Fixture files under `data/*.md` via `QFINDTESTDATA(...)`.

**Integration role**
- Acts as a regression barrier for parser/importer behavior and markdown round-trip expectations (`toMarkdown`, `toRawText`), including historical bug references (`QTBUG-*`, `oss-fuzz`).

**Key coverage areas**
- Paragraph/line-separator handling (`paragraphs`).
- Heading + bullet continuation indentation behavior (`headingBulletsContinuations`).
- Thematic breaks via `BlockTrailingHorizontalRulerWidth`.
- Ordered/unordered/nested list starts, empties, rewrite canonicalization (`lists_data/lists`).
- Nested emphasis/link/code-span precedence and restoration (`nestedSpans`).
- No spurious leading blank block (`avoidBlankLineAtBeginning`).
- Fragment properties and HTML entity handling (`fragmentsAndProperties`).
- Crash-resistance for fuzz/pathological inputs (`pathological`).
- Fenced code metadata (`BlockCodeFence`, `BlockCodeLanguage`, `nonBreakableLines`).
- YAML front matter extraction into `QTextDocument::FrontMatter`.
- `toRawText()` behavior against CommonMark escape examples.

**Risks**
- Assertions depend on font environment; known monospaced-font sensitivity can alter markdown rewrite outputs.
- Private importer API usage can require test updates on internal changes.
- Canonical markdown rewrite expectations are intentionally brittle to detect subtle behavior drift.
- Some data rows explicitly document “odd behavior subject to change,” so expected outputs may churn as parser/writer evolves.

**Study notes**
- Bug IDs in comments provide traceability for why each case exists; useful for change-impact analysis.
- `toRawText` section is partly parser-conformance-focused (“testing md4c more than Qt”), so failures may indicate upstream parser behavior shifts rather than Qt glue logic alone.
- Optional `DEBUG_WRITE_HTML` blocks are useful for visual diffing when investigating failures.

