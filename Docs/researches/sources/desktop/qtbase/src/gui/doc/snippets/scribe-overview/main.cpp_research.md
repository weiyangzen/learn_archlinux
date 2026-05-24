# Research: sources/desktop/qtbase/src/gui/doc/snippets/scribe-overview/main.cpp

Source group: `group-014317-fcbe3d7f03a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/scribe-overview/main.cpp`

### Purpose
Minimal Qt documentation snippet demonstrating two Scribe/text APIs:
- Loading HTML into a `QTextEdit` (`setHtml`).
- Applying character formatting via `QTextCursor::mergeCharFormat`.

`mergeFormat()` is example code for format merging; `main()` is a runnable GUI snippet.

### Important symbols / configuration
- `mergeFormat(QTextEdit *edit)`:  
  - Gets `QTextDocument` from editor.
  - Creates `QTextCursor(document)`.
  - Selects from document start to end of first line (`Start` + `EndOfLine` with `KeepAnchor`).
  - Builds `QTextCharFormat`, sets `QFont::Bold`, merges into selection.
- `main(int argc, char *argv[])`:
  - Creates `QApplication`.
  - Creates `QTextEdit` with `parent = nullptr`.
  - Sets HTML string `"<h1>Scribe Overview</h1>"`.
  - Shows editor and enters event loop with `app.exec()`.

### Dependencies
- Qt Widgets / GUI classes:
  - `QApplication`
  - `QTextEdit`
  - `QTextDocument`, `QTextCursor`, `QTextCharFormat`, `QFont` (used implicitly via headers/transitive includes).
- Requires a Qt GUI runtime/event loop.

### Integration role
- Located under `doc/snippets`: intended primarily as instructional/example source for Qt docs, not production feature code.
- Snippet markers `//! [0]` and `//! [1]` indicate extraction regions for documentation tooling.

### Risks / caveats
- `mergeFormat()` is not called in `main()`, so formatting behavior is demonstrated but not exercised in runtime path.
- Raw heap allocation (`new QTextEdit`) without explicit delete; acceptable here because process lifetime and snippet simplicity, but not ideal as general pattern.
- Parent is `nullptr`, so window is top-level by design.
- HTML input is hardcoded and trusted; no handling for untrusted/complex HTML cases.

### Study notes
- Good reference for cursor-based selection + merge formatting semantics (`mergeCharFormat` preserves unspecified existing properties).
- Shows basic HTML-to-rich-text rendering path in Qt text engine.
- Useful starting point for comparing `setHtml` vs plain-text APIs and for understanding how doc snippets are annotated for extraction.

