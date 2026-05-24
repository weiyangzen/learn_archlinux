# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/generate/CMakeLists.txt

Source group: `group-016307-584c3360fa10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/generate/CMakeLists.txt`

**Purpose**
- Defines a small `generate` executable used in the `qtextscriptengine` test area, likely as a helper/inspection tool rather than production Qt code.

**Important symbols/configuration**
- `qt_internal_add_executable(generate ...)`: internal Qt build macro for test-side binary creation.
- `GUI`: links/builds as a GUI app target.
- `SOURCES main.cpp`: single translation unit.
- `INCLUDE_DIRECTORIES /usr/include/freetype2`: hardcoded system include path for FreeType headers.
- `LIBRARIES Qt::CorePrivate Qt::Gui`: explicitly depends on private core APIs and public GUI module.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- Private Qt module linkage (`Qt::CorePrivate`), indicating non-stable internal API usage.
- System FreeType include location.

**Integration role**
- Build glue for the interactive glyph-shaping generator in this test subtree; connects source code to Qt’s internal test build graph.

**Risks**
- Hardcoded `/usr/include/freetype2` is platform/packaging fragile.
- Private module dependency can break across Qt internal refactors.

**Study notes**
- If portability issues appear, inspect how other Qt tests discover FreeType includes (e.g., via imported targets instead of fixed path).
- Private linkage here is intentional for internal introspection tools.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qtextscriptengine/generate/main.cpp`

**Purpose**
- Interactive GUI utility to inspect text shaping: converts typed Unicode text into a C-style pair of arrays (input code points + shaped glyph IDs) using Qt text engine internals.

**Important symbols/configuration**
- `class MyEdit : public QTextEdit`:
  - Read-only display widget for generated output.
  - Slot `setText(const QString&)`: performs shaping and formats output.
  - Slot `changeFont()`: opens font picker and applies selected font to input line edit.
- `#define private public` before including private Qt headers:
  - Grants access to internals like `QTextLayout::d`, `QTextEngine`, `layoutData`, `glyphLayout`.
- Shaping path in `setText`:
  - `QTextLayout layout(str, lineEdit->font())`
  - `QTextEngine *e = layout.d;`
  - `e->itemize(); e->shape(0);`
  - Reads `e->layoutData->items[0]`, `num_glyphs`, and `glyphLayout.glyphs[i]`.
- Output format:
  - First array: input `QString` Unicode scalars as hex.
  - Second array: produced glyph indices as hex.
  - Includes selected font family (`fontDef.family`) for context.

**Dependencies**
- Public Qt Widgets/GUI: `QApplication`, `QLineEdit`, `QTextEdit`, `QVBoxLayout`, `QFontDialog`, `QPushButton`, `QTextLayout`.
- Private Qt internals: `qtextengine_p.h`, `qfontengine_p.h`, private access to `qfont.h`.
- Meta-object system: `Q_OBJECT`, `<main.moc>` include.

**Integration role**
- Developer/test support tool under `tests/auto/.../generate` to create/verify shaping expectations for script engine tests.
- Bridges human input and low-level glyph data extraction for test vector generation.

**Risks**
- Relies on private/internal structures (`layout.d`, `layoutData`, glyph buffers), highly version-fragile.
- Assumes at least one layout item (`items[0]`) after shaping; edge cases could break if itemization changes.
- Uses old SIGNAL/SLOT string syntax (less compile-time safety than function-pointer connects).
- Raw `new` widgets without explicit smart pointers; acceptable in Qt parent ownership model but still manual style.

**Study notes**
- This is intentionally introspective test tooling, not an API usage example.
- Useful for understanding Qt text shaping pipeline stages: itemization -> shaping -> glyph extraction.
- Output can seed regression cases when comparing Unicode input to expected glyph IDs under specific fonts.

