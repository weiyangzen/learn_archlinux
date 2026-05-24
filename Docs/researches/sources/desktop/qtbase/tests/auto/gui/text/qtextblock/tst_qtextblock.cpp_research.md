# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextblock/tst_qtextblock.cpp

Source group: `group-016289-fd2aea44e3c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextblock/.gitignore`

**Purpose**
- Ignores the local test executable `tst_qtextblock`.

**Important symbols/config**
- Single ignore entry: `tst_qtextblock`.

**Dependencies**
- None directly; tied to build artifact naming from the test target.

**Integration role**
- Keeps generated test binaries out of version control for this test directory.

**Risks**
- If output binary name changes, ignore rule may go stale and artifacts could be accidentally tracked.

**Study notes**
- Confirms expected target/output name used by this subtest is `tst_qtextblock`.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextblock/CMakeLists.txt`

**Purpose**
- Defines the `tst_qtextblock` auto-test target for Qt text block behavior.

**Important symbols/configuration**
- Standalone test bootstrap guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test registration:
  - `qt_internal_add_test(tst_qtextblock ...)`
  - source: `tst_qtextblock.cpp`
  - linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.

**Dependencies**
- Qt internal test infrastructure and private modules (`CorePrivate`, `GuiPrivate`), not just public GUI APIs.

**Integration role**
- Hooks this test into QtBase’s auto-test system and allows running both in-tree and standalone contexts.

**Risks**
- Private module dependencies can break with internal refactors.
- Build behavior differs by standalone/in-tree flags, so CI coverage across both modes matters.

**Study notes**
- Private linkage aligns with test cases that inspect internal document fragment structures.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextblock/tst_qtextblock.cpp`

**Purpose**
- Regression and behavior tests for `QTextBlock`/`QTextDocument` block-fragment semantics and iterator correctness.

**Important symbols/configuration**
- Test class: `tst_QTextBlock : QObject` with slots:
  - `init`, `cleanup`
  - `fragmentOverBlockBoundaries`
  - `excludeParagraphSeparatorFragment`
  - `backwardsBlockIterator`
  - `previousBlock_qtbug18026`
  - `removedBlock_qtbug18500`
- Fixture state:
  - `QTextDocument *doc`
  - `QTextCursor cursor`
- Platform-guarded private API use:
  - `#ifndef Q_OS_WIN` include `<private/qtextdocument_p.h>`
  - internal node-count assertion via `QTextDocumentPrivate::get(doc)->fragmentMap().numNodes()`.
- Entry point: `QTEST_MAIN(tst_QTextBlock)`.

**Dependencies**
- Qt Test framework (`QTest`).
- Public text APIs: `QTextDocument`, `QTextCursor`, `QTextBlock`, `QTextFragment`, `QTextCharFormat`.
- Internal Qt document private API on non-Windows for structure-level assertion.

**Integration role**
- Protects against regressions in text piece-table/block separator handling and known bug fixes (`qtbug18026`, `qtbug18500`) in Qt GUI text engine.

**Risks**
- Internal-fragment-count assertion is brittle to implementation changes (even if external behavior remains correct).
- Windows path skips private check, so cross-platform assertion parity is partial.
- Bug-regression tests are narrow and may miss adjacent behaviors (e.g., more complex selection/removal patterns).

**Study notes**
- `fragmentOverBlockBoundaries` validates paragraph separators are isolated fragments and block texts remain `Hello`/`World`.
- `excludeParagraphSeparatorFragment` verifies block iterator excludes trailing paragraph separator as a user fragment.
- `backwardsBlockIterator` checks bidirectional iterator stability across multiple differently formatted single-char fragments.
- `removedBlock_qtbug18500` specifically ensures a block handle becomes invalid after selected text removal spanning blocks.

