# Research: sources/desktop/qtbase/src/gui/text/qtextimagehandler.cpp

Source group: `group-014403-380f0709663d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qtextformat.cpp`
- **Purpose:** Implements rich-text format value types (`QTextLength`, `QTextFormat`, `QTextCharFormat`, block/list/frame/table/image/cell formats) plus private storage, hashing, font resolution, and stream/debug operators.
- **Important symbols/configuration:**  
  - `QTextFormatPrivate` stores `QList<Property>` and caches `hashValue` + resolved `QFont` (`hashDirty`, `fontDirty`).  
  - `variantHash()` is a fast type-biased hash; equality still falls back to full property comparison.  
  - `resolveFont()` applies format properties onto default font and handles `FontSizeAdjustment` scale table.  
  - `QDataStream` compatibility gates (`< Qt_6_0`, `< Qt_6_11`) remap/remove properties for old formats.
  - `QTextFormatCollection` deduplicates formats via `QMultiHash<size_t,int>` and maintains object-index→format-index mapping.
- **Dependencies:** `QVariant`, `QDataStream`, `QMap`, `QFontPrivate`, `QBrush/QPen/QColor`, and public declarations in `qtextformat.h`.
- **Integration role:** Core bridge between document model and rendering: parser/importer/layout code sets properties here; layout/paint reads typed properties and resolved fonts.
- **Risks:**  
  - Hash collisions are expected; correctness depends on the second-stage equality check.  
  - Serialization compatibility is delicate due to overlapping legacy IDs and version remapping.  
  - Font behavior changes can ripple into HTML/Markdown import and layout regressions.
- **Study notes:** Track property lifecycle through `setProperty` → `insertProperty` → `fontDirty/hashDirty`; inspect stream-version branches when debugging document interchange issues.

## `sources/desktop/qtbase/src/gui/text/qtextformat.h`
- **Purpose:** Public API surface for all text format classes and property enums.
- **Important symbols/configuration:**  
  - `QTextFormat::Property` numeric ID space defines cross-component contract.  
  - Legacy/compat aliases (`Old*`) and value overlap (`FontFeatures` / `OldTextUnderlineColor`) are intentional for stream compatibility.  
  - Many behaviors are inline defaults (e.g., list start/indent, alignment fallback, span defaults).  
  - Qt-version conditional signatures (`fontFamilies()`/`fontStyleName()` QVariant in Qt6, planned QStringList in Qt7).
- **Dependencies:** QtGui primitives (`QFont`, `QBrush`, `QPen`, `QTextOption`) and QtCore container/value types.
- **Integration role:** Canonical typed API consumed by parser, document model, layout engine, and user code.
- **Risks:** Property ID changes or semantic drift break binary/text serialization and downstream assumptions.
- **Study notes:** Keep enum/property IDs synchronized with serialization logic in `qtextformat.cpp`.

## `sources/desktop/qtbase/src/gui/text/qtextformat_p.h`
- **Purpose:** Private container API (`QTextFormatCollection`) for format interning and object-format mapping.
- **Important symbols/configuration:** `formats`, `objFormats`, `hashes`, `defaultFnt`, `defaultFormat`; copy/move disabled.
- **Dependencies:** Private GUI global header, public `qtextformat.h`, Qt hash/list containers.
- **Integration role:** Internal shared format pool used by document internals for memory efficiency and stable indices.
- **Risks:** Private ABI; any format equality/hash behavioral change impacts cache hits and document memory/perf.
- **Study notes:** Follow `indexForFormat()` and `setDefaultFont()` interactions to understand cache invalidation and font re-resolution cost.

## `sources/desktop/qtbase/src/gui/text/qtexthtmlparser.cpp`
- **Purpose:** HTML/CSS-to-Qt-rich-text parser building a tolerant node tree and mapped `QText*Format` state.
- **Important symbols/configuration:**  
  - `entities[]` (`MAX_ENTITY=258`) + binary-search `resolveEntity()`.  
  - `elements[]` maps tag names to `QTextHTMLElements` + display mode.  
  - `QTextHtmlParserNode` carries inherited/computed formatting, table/list/image metadata, margins/padding, whitespace mode.  
  - Parser is permissive: auto-inserts missing `table/tr` for broken HTML, handles non-self-nesting rules (`p`, `li`), and context constraints.  
  - CSS path (`QT_CONFIG(cssparser)`): selector matching, style import resolution, declaration application, Qt-specific CSS extensions (`-qt-*` properties).  
  - Thread-aware image/texture application checks GUI thread before pixmap use.
- **Dependencies:** `qtextformat(_p)`, `qtextdocument(_p)`, `qcssparser_p` (optional), `QFontPrivate`, resource loading via `QTextDocument::resource`.
- **Integration role:** Main ingestion path for HTML fragments/documents into internal format/tree representation used later by document/layout code.
- **Risks:**  
  - Marked as security-critical data parser; malformed input, deep nesting, or huge style/entity payloads are attack surfaces.  
  - Behavior differs by CSS parser availability and resource provider content.  
  - Legacy HTML compatibility heuristics can produce surprising structure/format outcomes.
- **Study notes:** For bug triage, inspect sequence: tokenization (`parseTag/parseWord`) → parent resolution (`resolveParent`) → style inheritance (`initializeProperties`) → attribute/CSS application.

## `sources/desktop/qtbase/src/gui/text/qtexthtmlparser_p.h`
- **Purpose:** Private declarations for HTML parser, node model, tag enum, and CSS hooks.
- **Important symbols/configuration:**  
  - `QTextHTMLElements` enum is the parser’s supported tag universe.  
  - `QTextHtmlParserNode` bitfields encode parser/layout flags efficiently.  
  - `allowedInContext()`, `mayNotHaveChildren()`, `isNotSelfNesting()` define grammar tolerances.
- **Dependencies:** Private/public text document and format headers; optional CSS parser private header.
- **Integration role:** Structural contract consumed by parser implementation and downstream document construction code.
- **Risks:** Private header churn across Qt versions; code using internal assumptions is brittle.
- **Study notes:** Use this header as the schema reference when reading parser behavior in `.cpp`.

## `sources/desktop/qtbase/src/gui/text/qtextimagehandler.cpp`
- **Purpose:** Implements inline image object handling for rich text (size calculation, loading, caching, painting).
- **Important symbols/configuration:**  
  - `findAtNxFileOrResource()` resolves DPR-aware `@Nx` assets for file/qrc URLs.  
  - `getImage()` fetches `ImageResource`, reads from `QImage/QPixmap/QByteArray/path`, caches scalable outputs in `QPixmapCache` with size+DPR key.  
  - Thread-aware pixmap cache usage (`main thread` or `ThreadedPixmaps` capability).  
  - `getSize()` respects `ImageWidth`, `ImageHeight`, `ImageMaxWidth` (`QTextLength`, including percentage of page width minus margins), preserves aspect ratio, scales by paint-device DPI.
- **Dependencies:** `QTextDocument`, `QTextImageFormat`, `QImageReader`, `QPixmapCache`, platform integration, text engine DPI helpers.
- **Integration role:** Registered `QTextObjectInterface` implementation used by document layout/paint to render U+FFFC image objects.
- **Risks:**  
  - Large/untrusted image resources can impact memory/CPU.  
  - Thread constraints around pixmaps; wrong-thread usage guarded but can degrade behavior.  
  - Subtle sizing differences across DPI/page-size contexts.
- **Study notes:** Debug rendering with focus on `ImageMaxWidth` handling and DPR-specific resource resolution path.

## `sources/desktop/qtbase/src/gui/text/qtextimagehandler_p.h`
- **Purpose:** Private class declaration for `QTextImageHandler` (`QObject` + `QTextObjectInterface`).
- **Important symbols/configuration:** `intrinsicSize()` and `drawObject()` overrides define integration contract with text layout.
- **Dependencies:** private GUI globals, `QAbstractTextDocumentLayout`.
- **Integration role:** Glue declaration enabling runtime handler registration/use for image text objects.
- **Risks:** Private API stability only; external use is unsupported.
- **Study notes:** Pair with `.cpp` for actual behavior; header just defines interface shape.

