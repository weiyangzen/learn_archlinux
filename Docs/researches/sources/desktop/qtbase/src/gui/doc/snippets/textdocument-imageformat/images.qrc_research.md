# Research: sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images.qrc

Source group: `group-014329-cf35025fbb0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/images.qrc`

### Purpose
Defines Qt Resource System entries for image assets used by the text document image-format snippet.

### Important symbols / configuration
- `<!DOCTYPE RCC><RCC version="1.0">`: Qt resource collection format.
- `<qresource>`: default (empty) prefix; files become available via `:/...` paths.
- Registered resources:
  - `images/advert.png`
  - `images/newimage.png`

### Dependencies
- Qt resource compiler (`rcc`) during build.
- Runtime code must reference exact resource URLs (`:/images/advert.png`, `:/images/newimage.png`).

### Integration role
This file is the asset manifest that enables `main.cpp` to load/replace images through `QTextImageFormat::setName(...)`.

### Risks
- Path mismatch between `.qrc` entries and code strings breaks image rendering silently or yields missing image placeholders.
- Missing files in source tree would fail resource compilation.

### Study notes
- Empty `<qresource>` prefix means the runtime path is rooted at `:/`.
- Good example of minimal resource packaging for documentation snippets.

---

## FILE: `sources/desktop/qtbase/src/gui/doc/snippets/textdocument-imageformat/main.cpp`

### Purpose
Demonstrates how to insert an image into a `QTextDocument`, locate the corresponding `QTextFragment`, convert its char format to `QTextImageFormat`, and replace the image source.

### Important symbols / configuration
- `QApplication app(argc, argv);`: GUI app bootstrap.
- `QTextEdit`, `QTextDocument`, `QTextCursor`: editor + document editing pipeline.
- `QTextImageFormat imageFormat; imageFormat.setName(":/images/advert.png");`
- Fragment traversal:
  - `QTextBlock block = cursor.block();`
  - `for (it = block.begin(); !it.atEnd(); ++it) ...`
  - `fragment.contains(cursor.position())`
- Replacement flow:
  - `fragment.charFormat().toImageFormat()`
  - `newImageFormat.setName(":/images/newimage.png")`
  - helper cursor selects fragment range and `setCharFormat(newImageFormat)`.
- Snippet markers `//! [0]`, `//! [1]`, `//! [2]` indicate doc extraction regions.

### Dependencies
- Qt GUI/text classes: `QApplication`, `QTextEdit`, `QTextDocument`, `QTextCursor`, `QTextBlock`, `QTextFragment`, `QTextImageFormat`.
- Resource URLs provided by `images.qrc`.

### Integration role
Acts as a documentation sample in QtBase (`doc/snippets`) showing text-engine image formatting/editing patterns and resource-backed image swapping.

### Risks
- Memory ownership style is old-school (`new QTextEdit`); safe here due to app lifetime but not modern RAII.
- `tr(const char *text)` helper uses `QApplication::translate(text, text)` with source text as context and key; unusual and weak for real i18n patterns.
- Fragment search assumes relevant fragment exists in current block at current cursor position; robust enough for snippet, but brittle in generalized editors.

### Study notes
- Key technique: image replacement is done by applying a new char format to the selected fragment range, not by deleting/reinserting content.
- Demonstrates resource-path-based image indirection (`:/...`) inside rich-text documents.

