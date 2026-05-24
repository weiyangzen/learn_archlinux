# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-cursors/main.cpp

Source group: `group-014324-984c518a4af5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-cursors/main.cpp`

**Purpose**
- Qt documentation snippet demonstrating multiple `QTextCursor` instances editing the same `QTextDocument` with different character formats (red/blue).

**Important symbols / configuration**
- `QApplication app(argc, argv)`: GUI app lifecycle.
- `QTextEdit *editor = new QTextEdit;`: host widget and owning document source.
- `QTextDocument *document = editor->document();`: shared target document.
- `QTextCursor redCursor(document)`, `blueCursor(document)`: independent cursors on one document.
- `QTextCharFormat` setup:
  - `redFormat.setForeground(Qt::red)`
  - `blueFormat.setForeground(Qt::blue)`
- Insert loop:
  - evens inserted by `redCursor`
  - multiples of 5 inserted by `blueCursor`
- `tr(const char *text)` helper wraps `QApplication::translate(...)` for snippet-local translation calls.

**Dependencies**
- Qt GUI/Text stack: `QApplication`, `QTextEdit`, `QTextDocument`, `QTextCursor`, `QTextCharFormat`, `Qt::GlobalColor`.
- Requires Qt event loop (`app.exec()`).

**Integration role**
- Lives under `doc/snippets`, so this is an instructional example, not production library logic.
- `//! [0]`, `//! [1]` markers indicate extraction anchors for Qt documentation tooling.

**Risks / caveats**
- Translation helper is minimal and unusual (`translate(text, text)`), fine for demo but not a typical i18n pattern.
- `new QTextEdit` without explicit parent/delete is acceptable for short-lived sample app, but not ideal ownership style for production.
- Two active cursors on one document can produce non-obvious insertion behavior; this is intentional for demonstrating cursor independence.

**Study notes**
- Good file to learn:
  - how cursor-local formatting can be applied at insertion time,
  - how multiple cursors coordinate on one `QTextDocument`,
  - doc-snippet structure used by Qt (`//! [...]` anchors).

