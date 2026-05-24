# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-resources/main.cpp

Source group: `group-014337-c9a39f93a78d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-resources/main.cpp`

### Purpose
Demonstration snippet for `QTextDocument` resource handling: registering an in-memory image and inserting it into rich text both via `QTextCursor` and via HTML `<img>`.

### Important symbols / configuration
- `QApplication app(argc, argv);` initializes GUI app runtime.
- `QTextEdit *editor` is the visible widget.
- `QTextDocument *document = new QTextDocument(editor);` creates a document parented to `editor`.
- `QTextCursor cursor(document);` edits document content.
- `QImage image(64, 64, QImage::Format_RGB32); image.fill(qRgb(...));` builds the image payload.
- `document->addResource(QTextDocument::ImageResource, QUrl("mydata://image.png"), QVariant(image));`
  - Key config: resource type `ImageResource` and URL key `mydata://image.png`.
- `QTextImageFormat imageFormat; imageFormat.setName("mydata://image.png"); cursor.insertImage(imageFormat);`
  - Image insertion depends on exact URL/name match.
- `editor->append("<img src=\"mydata://image.png\" />");`
  - HTML path resolves through the same document resource map.
- Local `tr(const char *text)` helper calls `QApplication::translate(text, text)`; used only for window title in this snippet.

### Dependencies
- Qt GUI/text classes: `QApplication`, `QTextEdit`, `QTextDocument`, `QTextCursor`, `QTextImageFormat`, `QImage`, `QUrl`, `QVariant`.
- Event loop dependency: `return app.exec();`.

### Integration role
- This is a doc example under Qt’s snippet tree (`doc/snippets/...`), not core runtime logic.
- Marker comments (`//! [ ... ]`) indicate extraction boundaries for documentation tooling.

### Risks / caveats
- Resource lookup is string/URL-keyed; mismatched URL in `setName`/`src` breaks image rendering.
- Custom scheme (`mydata://`) is illustrative; callers must ensure consistent scheme usage.
- Heap allocation of `editor` without explicit delete is acceptable in short-lived Qt examples, but not ideal as production style guidance.
- The `tr` helper is non-standard for real apps (context/source both set to input text), so translation behavior here is example-only.

### Study notes
- `QTextDocument::addResource` enables image embedding without filesystem/network fetch.
- Same registered image is reusable from both cursor APIs and HTML APIs.
- Good reference for how `QTextDocument` resource cache and rich-text insertion paths converge.

