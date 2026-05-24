# Research: sources/desktop/qtbase/src/gui/text/qtextdocumentlayout_p.h

Source group: `group-014401-af5e455b9250`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qtextdocumentlayout.cpp`

**Purpose**
- Core implementation of `QTextDocumentLayout` for rich-text layout, pagination, painting, and hit-testing.
- Handles frames, blocks, tables, floating objects, list markers, inline objects, lazy/incremental relayout, and geometry queries.

**Important symbols/configuration**
- Data structs/classes:
  - `QTextFrameData`, `QTextTableData`: per-frame/table cached geometry, margins, widths/heights, dirty flags, floats.
  - `QTextLayoutStruct`: transient state during layout pass (x/y bounds, page metrics, pending floats, update rects).
  - `QCheckPoint`: checkpoints for lazy layout resume/jump.
- Private engine:
  - `QTextDocumentLayoutPrivate` methods: `layoutFrame`, `layoutFlow`, `layoutBlock`, `layoutTable`, `layoutCell`, `drawFrame`, `drawFlow`, `drawBlock`, `hitTest`, `positionFloat`, `ensureLayouted*`.
- Feature toggles/macros:
  - `QT_NO_CSSPARSER`: disables CSS-border-collapse logic.
  - `QT_NO_TEXT...` related behavior via included modules.
  - Logging categories: `qt.text.drawing`, `qt.text.hittest`, `qt.text.layout`, `qt.text.layout.table`.
- Table border-collapse logic:
  - `EdgeData`, `axisEdgeData`, `drawCellBorder`, anchor-priority calculations for merged border painting across adjacent cells and page breaks.

**Dependencies**
- Internal/private Qt text engine types: `qtextdocument_p.h`, `qabstracttextdocumentlayout_p.h`, `qtextengine_p.h`, CSS parser internals, GUI app internals.
- Rendering and geometry: `QPainter`, `QTextLayout`, `QTextLine`, `QBrush`, `QFixed`, timers.
- Table/list/frame model APIs: `QTextTable`, `QTextTableCell`, `QTextList`, `QTextFrame`.

**Integration role**
- This is the concrete layout backend used by `QTextDocument`/widgets (e.g., text edit rendering/editing behavior).
- Drives:
  - Document size/page count reporting.
  - Cursor hit-test mapping point -> text position.
  - Paint pipeline including selections, backgrounds, borders, tables, repeated header rows, floats.
  - Incremental updates via `documentChanged`, timers, checkpoints.

**Risks**
- Very high complexity and state coupling (dirty flags, lazy layout position, checkpoints, page transitions).
- Border-collapse/page-break behavior is intricate; small changes can regress rendering correctness.
- Uses `goto` for table width recalculation and row relayout; harder to reason about control flow.
- Mixed coordinate spaces (`frameY`, relative `y`, device scaling via DPI) increase off-by-one/pixel-rounding risk.
- Performance sensitivity in table layout (full cell relayout for min/max width and spanning logic).

**Study notes**
- Trace lifecycle first: `documentChanged()` -> `doLayout()` -> `layoutFrame/root` -> `layoutFlow` -> `layoutBlock/table`.
- Then map paint path: `draw()` -> `drawFrame` -> `drawFlow`/`drawTableCell`.
- For debugging, enable logging categories and focus on `checkPoints`, `currentLazyLayoutPosition`, and table border-collapse helpers.
- Keep an eye on conversions between logical units and device-scaled `QFixed`.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentlayout_p.h`

**Purpose**
- Private header declaring `QTextDocumentLayout` API surface and internal hooks.
- Defines the class contract implemented in `qtextdocumentlayout.cpp`.

**Important symbols/configuration**
- `QTextDocumentLayout` inherits `QAbstractTextDocumentLayout`.
- Properties:
  - `cursorWidth`
  - `idealWidth` (read-only)
  - `contentHasAlignment` (read-only)
- Core overrides: `draw`, `hitTest`, `pageCount`, `documentSize`, `documentChanged`, inline object handlers, `timerEvent`.
- Internal helpers exposed on class:
  - `setFixedColumnWidth`, `setViewport`, `layoutStatus`, `dynamicPageCount`, `dynamicDocumentSize`, `ensureLayouted`.
- `Q_DECLARE_LOGGING_CATEGORY(lcLayout)` links to cpp logging category definition.
- Explicit private API warning: not stable across Qt versions.

**Dependencies**
- Qt GUI/Core text abstractions (`QAbstractTextDocumentLayout`, `QTextOption`, `QTextObject`) and private GUI global header.

**Integration role**
- Bridge between public text layout abstraction and Qt’s private rich text layout engine.
- Used by higher-level document/editor code; intentionally semi-internal despite export macro.

**Risks**
- Being private API, downstream code relying on this header is fragile to Qt upgrades.
- Exposes internal controls (`setFixedColumnWidth`, `setViewport`) tied to specific widget behaviors.

**Study notes**
- Use this file to identify entry points before deep-diving into cpp.
- Treat as class map: public/protected methods correspond closely to major layout and repaint workflows.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentwriter.cpp`

**Purpose**
- Implements format-agnostic writing of `QTextDocument` / `QTextDocumentFragment` to a `QIODevice` or file.

**Important symbols/configuration**
- `QTextDocumentWriterPrivate` stores `format`, `device`, ownership flag `deleteDevice`.
- `write(const QTextDocument*)` dispatches by normalized format (explicit or inferred from file suffix):
  - ODF (`odf`, `opendocumentformat`, `odt`) via `QTextOdfWriter` (if enabled).
  - Markdown (`md`, `mkd`, `markdown`) via `QTextMarkdownWriter` (if enabled).
  - HTML (`html`, `htm`) via `document->toHtml()`.
  - Plain text (`txt`, `plaintext`) via `document->toPlainText()`.
- Compile-time gates:
  - `QT_NO_TEXTODFWRITER`
  - `QT_CONFIG(textmarkdownwriter)`
  - `QT_NO_TEXTHTMLPARSER`
- `supportedDocumentFormats()` returns sorted capability list based on those gates.

**Dependencies**
- Core I/O (`QIODevice`, `QFile`, `QFileInfo`, `QTextStream`), document APIs, private ODF/Markdown writers, fragment private data (`qtextdocumentfragment_p.h`).

**Integration role**
- Serialization utility layer for saving rich text documents in editor apps/tools.
- Keeps format-specific writer logic centralized behind one API.

**Risks**
- `write(fragment)` only succeeds when fragment has backing doc pointer; detached/invalid fragments fail.
- Device handling is simple: auto-open in `WriteOnly`, then close for HTML/txt paths; caller expectations about device lifetime/state can be mismatched.
- Format detection by file suffix if format omitted can surprise users when extension is missing/unusual.

**Study notes**
- Check compile flags when testing “missing format” behavior.
- Review ownership semantics carefully: `setDevice()` may delete previous owned file device; `setFileName()` always transfers ownership to writer.

---

## `sources/desktop/qtbase/src/gui/text/qtextdocumentwriter.h`

**Purpose**
- Public declaration of `QTextDocumentWriter` API.

**Important symbols/configuration**
- Constructors for empty writer, device+format writer, filename+optional format writer.
- Mutators/accessors: `setFormat`, `setDevice`, `setFileName`, and getters.
- Write overloads: `write(const QTextDocument*)`, `write(const QTextDocumentFragment&)`.
- Static capability query: `supportedDocumentFormats()`.
- `Q_DISABLE_COPY` prevents accidental copying of writer owning a device pointer.

**Dependencies**
- Forward declarations for `QIODevice`, `QTextDocument`, `QTextDocumentFragment`; uses Qt GUI export macro.

**Integration role**
- Small public façade over cpp dispatch logic; used directly by applications for save/export operations.

**Risks**
- Raw pointer API (`QIODevice*`) requires careful lifetime management by caller unless filename constructor/path is used.
- Copy-disabled object can affect container usage patterns.

**Study notes**
- Pair with cpp for behavioral details (auto-open, close policy, format inference).
- API is intentionally minimal; most nuanced behavior lives in `write()`.

