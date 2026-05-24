# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentfragment/tst_qtextdocumentfragment.cpp

Source group: `group-016292-7b7329a19a22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentfragment/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qtextdocumentfragment`.
- **Important config:** Single entry matches the target name used in CMake.
- **Integration role:** Keeps local build artifacts from polluting source control for this test directory.
- **Risk:** If target name changes but `.gitignore` is not updated, new binaries may show up as untracked files.
- **Study note:** Treat as build-hygiene metadata tied directly to the test target name.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentfragment/CMakeLists.txt`
- **Purpose:** Declares and wires the `tst_qtextdocumentfragment` Qt auto-test.
- **Important symbols/config:**
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qtextdocumentfragment ...)`.
  - Sources: `tst_qtextdocumentfragment.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies:** Qt internal test infrastructure plus private Qt modules (not just public API).
- **Integration role:** Registers this as part of QtBase GUI text regression coverage, runnable both in-tree and standalone modes.
- **Risk:** Use of private libs means tighter coupling to Qt internals and potential breakage when internals shift.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextdocumentfragment/tst_qtextdocumentfragment.cpp`
- **Purpose:** Large regression suite validating `QTextDocumentFragment` behavior across HTML/CSS/plain-text import/export, copy/paste semantics, and document structure correctness.
- **Important symbols/configuration:**
  - Test class `tst_QTextDocumentFragment` with extensive `private slots` (hundreds of focused cases).
  - Lifecycle:
    - `init()` creates `QTextDocument` + `QTextCursor`.
    - `cleanup()` resets cursor and deletes doc.
    - ctor writes `foo.png` into `QTemporaryDir` for background-image/resource tests.
  - Helpers:
    - `setHtml(...)` intentionally avoids `QTextDocument::setHtml` shortcut by `clear()` + `insertFragment(fromHtml(...))`.
    - `appendHtml(...)` appends HTML at end cursor.
  - Data-driven tests via `QTest::addColumn`/`QTest::newRow` for whitespace, selectors, entities, etc.
  - Custom `TestDocument::loadResource(...)` override for resource-loading/background-image behavior.
  - Static tables:
    - `windowsLatin1ExtendedCharacters` for Windows-1252 numeric entity mapping checks.
    - `entities[]` (`MAX_ENTITY`) for named HTML entity coverage.
  - Entry point: `QTEST_MAIN(tst_QTextDocumentFragment)`.
- **Dependencies:**
  - Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`, `QFETCH`, `QTEST`).
  - Qt rich text stack: `QTextDocument`, `QTextDocumentFragment`, `QTextCursor`, `QTextTable`, `QTextList`, frame/format classes.
  - `private/qtextdocument_p.h` and private Qt linkage from CMake.
- **Integration role:** Acts as a compatibility/regression safety net for Qt rich-text parser/importer/serializer behavior, especially around malformed HTML, CSS interpretation, layout inheritance, and fragment boundary semantics used by editor/clipboard flows.
- **Risks:**
  - Monolithic size and dense case mix increase maintenance/debug cost.
  - Assertions may be sensitive to parser normalization details (format inheritance, whitespace collapsing, implicit block creation).
  - Some checks depend on environment-ish defaults (palette link color, font defaults) though generally controlled.
  - Private API reliance can require synchronized updates with internal refactors.
- **Study notes:**
  - Read by feature clusters: list/table handling, whitespace modes, CSS mapping, anchors/entities, frame/background/image behavior.
  - `setHtml()` vs direct `doc->setHtml()` is intentional and changes code path coverage.
  - Many cases document historical bugs (`QTBUG-*` comments, “used to crash/assert”) and should be treated as behavior contracts, not incidental tests.

