# Research: sources/desktop/qtbase/tests/manual/markdown/CMakeLists.txt

Source group: `group-017212-96a1875cbdd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/markdown/CMakeLists.txt`
- **Purpose:** Defines a manual test utility binary `html2md` in Qt’s test tree.
- **Important symbols/configuration:**
  - `qt_internal_add_manual_test(html2md ...)`
  - `GUI` flag enabled
  - `SOURCES: html2md.cpp`
  - `LIBRARIES: Qt::Gui`
- **Dependencies:** Qt build internals + `Qt::Gui` module.
- **Integration role:** Registers the tool in Qt’s manual-test build pipeline (not an auto unit test target).
- **Risks:**
  - Manual-test status means low CI coverage by default.
  - `GUI` linkage may be heavier than needed for a CLI converter, but aligns with `QTextDocument`/`QGuiApplication` usage.
- **Study notes:** This is the canonical CMake path; compare against `.pro` for legacy parity and possible drift.

### `sources/desktop/qtbase/tests/manual/markdown/html2md.cpp`
- **Purpose:** CLI converter from HTML input to Markdown output using `QTextDocument`.
- **Important symbols/configuration:**
  - `QGuiApplication` initialization + version setup.
  - `QCommandLineParser` with 2 positional args: `input`, `output`.
  - `QTextDocument doc; doc.setHtml(...); outFile.write(doc.toMarkdown().toUtf8());`
- **Dependencies:** `Qt::Gui` (`QGuiApplication`, `QTextDocument`) plus QtCore classes (`QFile`, parser, debug/fatal path).
- **Integration role:** Functional/manual harness to validate Qt’s HTML parsing + Markdown serialization behavior.
- **Risks:**
  - Converts only Qt-supported HTML subset (explicitly documented).
  - UTF-8 assumptions for input/output may alter non-UTF8 content.
  - `qFatal(...)` already terminates; following `exit(2)` is effectively redundant/unreachable.
  - No explicit option control for Markdown dialect/options; behavior tied to Qt defaults/version.
- **Study notes:** Useful as a minimal repro tool when investigating `QTextDocument::setHtml()` ↔ `toMarkdown()` fidelity issues across Qt versions.

### `sources/desktop/qtbase/tests/manual/markdown/html2md.pro`
- **Purpose:** Legacy qmake project file for the same `html2md` app.
- **Important symbols/configuration:**
  - `TEMPLATE = app`, `TARGET = html2md`
  - `SOURCES += html2md.cpp`
  - `#QT += gui-private` is commented out (indicates prior/possible private dependency consideration).
- **Dependencies:** Implicit Qt module linkage via qmake defaults/project context; include path adds current dir.
- **Integration role:** Backward/legacy build entry for environments still using qmake in test/manual workflows.
- **Risks:**
  - Potential CMake/qmake divergence over time.
  - Commented private module line can mislead maintainers about required APIs.
- **Study notes:** Keep behavior synced with CMake target to avoid “builds in one system, fails in another” research noise.

