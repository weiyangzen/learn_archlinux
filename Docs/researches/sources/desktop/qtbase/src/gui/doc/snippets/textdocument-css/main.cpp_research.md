# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-css/main.cpp

Source group: `group-014323-e976d5be136e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-css/main.cpp`

**Purpose**
- Minimal Qt Widgets snippet demonstrating how to apply a default CSS stylesheet to a `QTextDocument` via `QTextBrowser`.
- Specifically styles hyperlink (`a`) elements before loading an HTML source document.

**Important symbols / configuration**
- `QApplication app(argc, argv)`: initializes Qt GUI app lifecycle.
- `QTextBrowser browser`: rich-text/HTML viewer widget backed by a `QTextDocument`.
- `QColor linkColor(Qt::red)`: picks link color.
- `QString sheet = ... "a { text-decoration: underline; color: %1 }"`: builds CSS rule dynamically with `linkColor.name()` (hex color string).
- `browser.document()->setDefaultStyleSheet(sheet)`: key API; sets stylesheet for document rendering defaults.
- `browser.setSource(QUrl("../../../html/index.html"))`: loads example HTML file via relative path.
- `browser.resize(800, 600)`, `browser.show()`, `return app.exec()`: window setup and event loop.

**Dependencies**
- Qt Widgets: `QApplication`, `QTextBrowser`.
- Qt GUI/Core types: `QColor`, `QString`, `QUrl`, `QTextDocument` (via `browser.document()`).
- Runtime dependency on `../../../html/index.html` existing relative to execution context.

**Integration role**
- Documentation snippet (`//! [0]` markers) intended for extraction into Qt docs/examples.
- Serves as a focused reference for styling rich text documents in widget-based apps using CSS defaults.

**Risks / caveats**
- Relative `setSource` path is fragile outside expected working directory.
- Stylesheet targets only anchor tags (`a`); broader document styling is not covered.
- If loaded HTML contains inline styles or more specific rules, effective link appearance may differ due to CSS precedence.
- Visual behavior can depend on platform/theme/font defaults not explicitly configured here.

**Study notes**
- Compare `setDefaultStyleSheet()` vs per-document HTML inline styling for precedence behavior.
- Trace `QTextBrowser` + `QTextDocument` CSS support scope (subset of full web CSS).
- Verify how `QUrl` resolution behaves with different current working directories and resource schemes (`qrc`, absolute paths).

