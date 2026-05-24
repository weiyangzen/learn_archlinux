# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/tst_qtextdocument.cpp

Source group: `group-016291-b08809e020a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/.gitignore](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/.gitignore)
- **Purpose:** Ignores the local test executable `tst_qtextdocument`.
- **Important symbols/config:** Single ignore entry: `tst_qtextdocument`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of VCS for in-tree/local builds.
- **Risks:** If a real source file were ever named the same, it would be silently ignored.
- **Study notes:** Minimal housekeeping file; no runtime impact.

## [sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/CMakeLists.txt)
- **Purpose:** Declares and wires the `tst_qtextdocument` auto-test target.
- **Important symbols/config:** `qt_internal_add_test(tst_qtextdocument ...)`; standalone guard with `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`; minimum CMake `3.16` in standalone mode.
- **Dependencies:** `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Xml`; sources are `common.h` and `tst_qtextdocument.cpp`.
- **Integration role:** Connects this test into Qt’s internal test infrastructure and allows standalone execution.
- **Risks:** Private libs (`CorePrivate`, `GuiPrivate`) couple the test to internal APIs and can break with internal refactors.
- **Study notes:** No explicit `TESTDATA` declaration shown for `test.css`, so runtime path assumptions matter.

## [sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/common.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/common.h)
- **Purpose:** Provides `QTestDocumentLayout`, a test layout spy for `QTextDocument` layout/change behavior.
- **Important symbols/config:** `QTestDocumentLayout::documentChanged()`, `expect(from, oldLength, length)`, flags `called`/`error`, and `lastDocumentLengths`.
- **Dependencies:** `QAbstractTextDocumentLayout`; private header `qtextdocument_p.h` for `QTextDocumentPrivate::get(document())->length()`.
- **Integration role:** Used by tests that validate callback timing/arguments and non-zero document length behavior during mutations/clear.
- **Risks:** Uses private Qt internals; sensitive to internal structure/API changes.
- **Study notes:** Useful pattern for asserting signal/callback semantics without full rendering logic.

## [sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/test.css](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/test.css)
- **Purpose:** External stylesheet fixture for HTML/CSS inheritance tests.
- **Important symbols/config:** `body { font: normal 400 14px/1.2 Arial; }`.
- **Dependencies:** Referenced via `<link rel="stylesheet" href="test.css">` in tests.
- **Integration role:** Verifies external CSS loading path and interaction with inline markup/style handling.
- **Risks:** Relies on test runtime resolving relative file paths correctly.
- **Study notes:** Small but important for coverage of non-inline CSS loading.

## [sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/tst_qtextdocument.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/tests/auto/gui/text/qtextdocument/tst_qtextdocument.cpp)
- **Purpose:** Comprehensive regression and behavior suite for `QTextDocument` editing, layout, import/export, styling, resources, undo/redo, and signals.
- **Important symbols/config:**
  - Main fixture: `tst_QTextDocument` with many `private slots` test cases.
  - Helper classes: `MyAbstractTextDocumentLayout`, `CursorPosSignalSpy`, `TestSyntaxHighlighter`, `Receiver`, `TestDocument`, `BaseDocument`, `ContentsChangeHandler`.
  - Macro: `CREATE_DOC_AND_CURSOR()` for local doc/cursor setup.
  - HTML expectation scaffolding: `htmlHead`/`htmlTail` + placeholder replacement (`DEFAULTBLOCKSTYLE`, `EMPTYBLOCK`, etc.).
  - Known expected failures: `QEXPECT_FAIL` in specific legacy/problematic cases.
- **Dependencies:** Qt Test (`QTest`, `QSignalSpy`), Qt GUI/Text classes (`QTextDocument`, `QTextCursor`, formats/tables/layout), `QDomDocument` for XML validation, `common.h` test layout helper.
- **Integration role:** Acts as a high-value guardrail for Qt text engine behavior, including many bug-regression scenarios (`QTBUG...` tests).
- **Risks:**
  - Brittle exact-string HTML assertions (style ordering/whitespace/default formatting changes can break tests).
  - Global/shared state touches (e.g., app palette, default resource provider) can leak if cleanup regresses.
  - Filesystem side effects (`foo.png`, external `test.css`) depend on execution environment and working directory behavior.
  - Internal API dependency via `common.h` raises maintenance cost across Qt internals changes.
- **Study notes:**
  - Coverage is strongly data-driven (`*_data()` + `QFETCH`), good model for adding variants.
  - Test clusters are easy to reason about by theme: find/search, modified/undo semantics, HTML/CSS roundtrip, cloning/resource semantics, layout/signal ordering.
  - If extending, prefer adding focused rows to existing data tables before creating new standalone tests.

