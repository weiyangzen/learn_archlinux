# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-texttable/main.cpp

Source group: `group-014340-fd1b2f54ad8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-texttable/main.cpp`

### Purpose
Demonstration snippet for Qt rich-text table APIs inside a `QTextEdit`, specifically showing how to create a `QTextTable`, format it, populate cells, and call `mergeCells`/`splitCell`.

### Important symbols and configuration
- `QApplication app(argc, argv);`  
  Required GUI application bootstrap.
- `QTextEdit *textEdit = new QTextEdit;` + `QTextCursor cursor(...)`  
  Uses the editor’s document cursor as the insertion point.
- Table shape config:
  - `rows = 6`, `columns = 2`
  - `cursor.insertTable(rows, columns)` creates the table.
- `QTextTableFormat tableFormat`
  - `setAlignment(Qt::AlignHCenter)`
  - `setCellPadding(2)`
  - `setCellSpacing(2)`
  Applied via `table->setFormat(tableFormat)`.
- Text formatting:
  - `QTextCharFormat boldFormat` with `QFont::Bold`
  - `QTextBlockFormat centerFormat` with centered alignment, merged into cursor block.
- Cell addressing/population:
  - `table->cellAt(r, c).firstCursorPosition()` then `cursor.insertText(...)`.
- Snippet-highlighted ops:
  - `table->mergeCells(0, 0, 1, 2);`
  - `table->splitCell(0, 0, 1, 1);`
  Marked with `//! [0]` / `//! [1]` for documentation extraction.

### Dependencies
- Qt GUI/text classes: `QApplication`, `QTextEdit`, `QTextCursor`, `QTextTable`, `QTextTableFormat`, `QTextCharFormat`, `QTextBlockFormat`, `QFont`.
- Event loop dependency: `app.exec()`.

### Integration role
- Lives under `doc/snippets`, so this is documentation/example code rather than production library logic.
- Likely consumed by Qt docs tooling that extracts regions between snippet markers (`//! [id]`).

### Risks / caveats
- `textEdit` is heap-allocated with no explicit delete; acceptable in short-lived example, but not ideal as a pattern for long-running ownership-sensitive code.
- `splitCell(0,0,1,1)` immediately after merging a `1x2` span is a minimal demonstration; it does not restore the original `1x2` layout.
- Hard-coded table coordinates assume successful creation and expected dimensions.

### Study notes
- Good minimal reference for cursor-based table editing workflow:
  1. Create editor/cursor
  2. Insert table
  3. Apply table format
  4. Navigate by cell cursor positions
  5. Perform structural operations (`mergeCells`, `splitCell`)
- Snippet markers indicate which exact lines are intended for docs/tutorial emphasis.

