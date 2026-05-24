# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-lists/mainwindow.cpp

Source group: `group-014335-8e852c544c81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-lists/mainwindow.cpp`

### Purpose
Demonstrates how to create or continue a bulleted list in a `QTextEdit` using `QTextCursor` and `QTextListFormat`. This is documentation/snippet code, not a full app implementation.

### Important symbols and configuration
- `textdocument_lists::MainWindow`
  - Minimal struct with `insertList()` and `QTextEdit *editor`.
- `MainWindow::insertList()`
  - Gets active cursor: `editor->textCursor()`.
  - Detects current list context: `cursor.currentList()`.
  - Builds `QTextListFormat`:
    - If already in a list, copies existing format and increments indent (`indent + 1`) to nest.
    - Forces style to `QTextListFormat::ListDisc` (disc bullets).
  - Applies via `cursor.insertList(listFormat)`.
- Snippet markers `//! [0]` indicate this block is extracted for Qt docs.

### Dependencies
- Qt GUI/text classes:
  - `QTextEdit`
  - `QTextCursor`
  - `QTextList`
  - `QTextListFormat`
- Relies on Qt rich-text document model behavior for list insertion/nesting.

### Integration role
- Serves as a canonical example for Qt documentation about list handling in text documents.
- Likely consumed by doc generation/tests that verify snippet extraction compiles.

### Risks / caveats
- `editor` is a raw pointer initialized to `nullptr`; calling `insertList()` before assignment would crash.
- Always sets style to `ListDisc`, which may override user/editor style expectations.
- Indent increment is unconditional when inside a list, so repeated calls can deepen nesting quickly.

### Study notes
- `cursor.currentList()` is key for context-sensitive formatting.
- Pattern shown: “clone existing format → tweak indent/style → `insertList()`” is reusable for numbered lists and custom list behavior.
- Good example of how Qt treats list nesting as `QTextListFormat::indent` changes rather than separate explicit tree APIs.

