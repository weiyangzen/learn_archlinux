# Research: sources/desktop/qtbase/tests/manual/textrendering/glyphshaping/glyphshaping_data.xml

Source group: `group-017329-2b0be4c3469b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/glyphshaping/CMakeLists.txt`

- **Purpose:** Defines a Qt manual test executable named `glyphshaping`.
- **Important config/symbols:** `qt_internal_add_manual_test(glyphshaping ...)` with `GUI`, source `main.cpp`, and link deps `Qt::Gui` + `Qt::Widgets`.
- **Dependencies:** Qt internal CMake API for tests, GUI stack (`QApplication`, painting, fonts).
- **Integration role:** CMake-side build entry for the manual text-rendering probe; mirrors the qmake `.pro` setup.
- **Risks:** No explicit install/deploy step for `glyphshaping_data.xml` here; runtime assumes data file exists in working directory.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/glyphshaping/glyphshaping.pro`

- **Purpose:** qmake project definition for the same manual test.
- **Important config/symbols:** `QT += widgets`, `SOURCES = main.cpp`, deploy stanza for `glyphshaping_data.xml`.
- **Dependencies:** qmake deployment mechanism (`DEPLOYMENT += glyphshaping_data`).
- **Integration role:** Legacy/parallel build system support; ensures test data is packaged alongside binary in qmake flows.
- **Risks:** Behavior differs from CMake unless equivalent data-file staging is handled externally.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/glyphshaping/glyphshaping_data.xml`

- **Purpose:** Declarative shaping corpus for manual inspection, grouped by language (`Vietnamese`, `Tamil`).
- **Important symbols/configuration:** `<test>` entries with `inpututf16`, and expected `outpututf16` or `outputglyphids`; `name` labels encode spec-case intent.
- **Dependencies:** Parsed by `QXmlStreamReader` in `main.cpp`; hex CSV values converted to strings.
- **Integration role:** Primary source of test vectors used to generate HTML+PNG comparison output.
- **Risks:**  
  - Some tests omit expected output and are skipped by parser logic.  
  - `outputglyphids` are informational only in current code (not programmatically validated).  
  - Data correctness is font/platform-sensitive (glyph IDs tied to `"Series 60 Sans"` assumptions).  
  - Contains `0x8205` where ZWJ is typically `0x200D`; may be intentional legacy data or an encoding issue.
- **Study notes:** Vietnamese cases emphasize composition/reordering; Tamil cases emphasize script shaping forms and ligature behavior.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/glyphshaping/main.cpp`

- **Purpose:** Runs a GUI app that reads XML shaping cases and emits an `index.html` report with rendered input/output images.
- **Important symbols/configuration:**  
  - `fontPixelSize = 25`, `fontFamily = "Series 60 Sans"`.  
  - `testDataSet` struct captures parsed case metadata.  
  - `charHexCsv2String()` converts hex code-unit CSV to `QString`.  
  - `testDataSetList()` parses XML and filters tests lacking expected output fields.  
  - `renderedText()`, `dumpImageHtml()`, `dumpHtml()` build PNG artifacts and XHTML table.
- **Dependencies:** `QApplication`, `QXmlStreamReader`, `QPainter`, `QFontMetrics`, filesystem IO (`QFile`, `QDir`).
- **Integration role:** Manual diagnostics harness for text shaping regressions; output is meant for visual/browser comparison, not automated pass/fail assertions.
- **Risks:**  
  - `charHexCsv2String()` uses `charUInt >= SHRT_MAX ? 2 : 1`, which is not a correct UTF-16 length rule and can append extra null code units for BMP values above `0x7FFF`.  
  - Cast from `uint*` to `ushort*` is fragile (endianness/aliasing assumptions).  
  - Heavy reliance on `Q_ASSERT`; release builds may silently continue on invalid input/state.  
  - Expected glyph IDs are displayed only, never checked against shaped output.  
  - Fixed font may be unavailable, causing fallback rendering and misleading comparisons.
- **Study notes:** This is a **manual visualization tool**, not a strict unit test; best used to inspect shaping behavior changes across platforms/fonts/builds.

