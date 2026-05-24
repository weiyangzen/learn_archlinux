# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextodfwriter/tst_qtextodfwriter.cpp

Source group: `group-016304-389a4195e399`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/text/qtextodfwriter/.gitignore`

**Purpose**
- Ignores the built test binary `tst_qtextodfwriter` in this test directory.

**Important symbols/config**
- Single entry: `tst_qtextodfwriter`.

**Dependencies**
- None at runtime; affects Git working tree hygiene only.

**Integration role**
- Keeps local/build artifacts out of version control for this specific auto-test.

**Risks**
- Minimal. If build output name changes, stale binaries may stop being ignored.

**Study notes**
- Confirms this directory is expected to produce a standalone test executable with this exact name.

---

## `sources/desktop/qtbase/tests/auto/gui/text/qtextodfwriter/CMakeLists.txt`

**Purpose**
- Defines the `tst_qtextodfwriter` Qt auto-test target and standalone test bootstrapping path.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qtextodfwriter ...)`
  - Source: `tst_qtextodfwriter.cpp`
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Requires Qt internal build machinery and private modules (`CorePrivate`, `GuiPrivate`), indicating testing of non-public internals.

**Integration role**
- Hooks this test into Qt’s internal test framework, enabling both in-tree and standalone execution modes.

**Risks**
- Private-module coupling can break with internal API changes even when public API remains stable.

**Study notes**
- Presence of private libs matches use of private ODF writer header in the test source.

---

## `sources/desktop/qtbase/tests/auto/gui/text/qtextodfwriter/tst_qtextodfwriter.cpp`

**Purpose**
- Verifies `QTextOdfWriter` XML/ODF serialization behavior for paragraphs, character/block styles, lists, sections, tables, frame formats, and archive output.

**Important symbols/configuration**
- Test class: `tst_QTextOdfWriter` with lifecycle `init()`/`cleanup()`.
- Core fixtures:
  - `QTextDocument *document`
  - `QXmlStreamWriter *xmlWriter`
  - `QTextOdfWriter *odfWriter`
  - `QBuffer *buffer`
- Private API include: `<private/qtextodfwriter_p.h>`.
- Helper: `getContentFromXml()` extracts content inside `<dummy>` root for string comparison.
- Main test coverage:
  - `testWriteParagraph[_data]`: spacing/tab/line-break encoding (`<text:s>`, `<text:tab/>`, `<text:line-break/>`)
  - `testWriteStyle1[_data]`: bold/italic/color style emission
  - `testWriteDefaultFont[_data]`: default font vs char format precedence
  - `testWriteStyle2`: tab-stop serialization in paragraph properties
  - `testWriteList`, `testWriteList2`: nested/unrelated list structure serialization
  - `createArchive`, `testWriteAll`: zipped ODT archive and full document output checks
  - `testWriteSection`, `testWriteTable`, `testWriteFrameFormat`: frame/section/table/margins output
- Entry point: `QTEST_MAIN(tst_QTextOdfWriter)`.

**Dependencies**
- Qt Test (`QTest`), Qt GUI/Text classes (`QTextDocument`, `QTextCursor`, `QTextTable`, etc.), XML stream writer, private ODF writer internals.
- Uses namespace constants from `QTextOdfWriter` (`officeNS`, `textNS`, `styleNS`, `foNS`, `tableNS`).

**Integration role**
- Acts as regression guard for low-level ODF writer behavior, especially exact XML tokenization and style/property mapping from Qt text model.

**Risks**
- Assertions are exact-string comparisons of full XML fragments; brittle to benign formatting/order/name changes (e.g., generated style IDs like `c4`, `p1`, `L2`).
- `getContentFromXml()` relies on hardcoded trimming logic (`-10` for `</dummy>`), fragile if wrapper changes.
- Data row naming has duplicate `"spaces"` labels in `testWriteParagraph_data()`, which can reduce clarity in test output diagnostics.
- Tests depend on private APIs and internal conversion behavior (e.g., pixel-to-point assumptions in frame margin test), increasing maintenance burden.

**Study notes**
- Good source for understanding Qt’s expected ODF mapping rules:
  - whitespace/tab handling in inline text
  - precedence of `QTextCharFormat` over document default font
  - table span serialization (`number-columns-spanned`, `number-rows-spanned`)
  - archive mode (`createArchive`) vs plain XML mode (`setCreateArchive(false)`).


