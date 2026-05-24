# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-find/main.cpp

Source group: `group-014326-0dcfa56a746d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-find/main.cpp`

**Purpose**
- Qt documentation snippet showing how to search a `QTextDocument` and apply formatting to matches via `QTextCursor`.
- Builds a minimal `QTextEdit` demo window, inserts sample text, then iterates `document->find(...)` results.

**Important symbols / configuration**
- `QApplication app(argc, argv);`: required Qt event loop for widget app.
- `QTextEdit *editor = new QTextEdit();`: editable rich-text widget and document owner.
- `QTextCharFormat plainFormat`, `colorFormat`: formatting presets; `colorFormat.setForeground(Qt::red)`.
- `QString searchString = tr("text");`: search token.
- `QTextDocument *document = editor->document();`
- Loop core:
  - `newCursor = document->find(searchString, newCursor);`
  - If found: `newCursor.movePosition(QTextCursor::WordRight, QTextCursor::KeepAnchor);`
  - `newCursor.mergeCharFormat(colorFormat);`
- Snippet markers `//! [0]` / `//! [1]`: indicate doc-extracted regions for Qt docs tooling.

**Dependencies**
- Qt Widgets/GUI classes: `QApplication`, `QTextEdit`, `QTextDocument`, `QTextCursor`, `QTextCharFormat`.
- Uses global `Qt::red` color constant.
- No external project-local dependencies.

**Integration role**
- Documentation/example asset under QtBase snippet tree; intended for teaching API usage, not application logic.
- Demonstrates document search + format merge workflow that can be reused in editors/search-highlighting features.

**Risks / caveats**
- Custom `tr(const char *text)` calls `QApplication::translate(text, text)` (same string as context and source); unusual i18n pattern and likely poor for real translation catalogs.
- `document->find` default behavior is case-sensitive unless flags are provided; `"text"` will not match `"Text"` at sentence start.
- Post-find `WordRight + KeepAnchor` extends selection beyond found token, so formatting may affect more than the exact match.
- `editor` allocated with `new` and no parent; acceptable for short-lived snippet, but not ideal ownership style in production code.

**Study notes**
- Compare this with `QTextDocument::find` overloads that accept `FindFlags` (`FindCaseSensitively`, `FindWholeWords`, backward search).
- Verify cursor-selection semantics when moving with `KeepAnchor` after `find` (selection start/end behavior is key to exact highlighting).
- For production search highlighting, consider non-destructive highlighting APIs (e.g., extra selections) vs modifying document char format directly.

