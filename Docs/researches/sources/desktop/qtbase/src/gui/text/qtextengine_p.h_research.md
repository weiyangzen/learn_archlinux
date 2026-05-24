# Research: sources/desktop/qtbase/src/gui/text/qtextengine_p.h

Source group: `group-014402-ba6ffdc026ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qtextengine.cpp`

**Purpose**
- Core implementation of Qt GUI text layout/shaping engine (`QTextEngine`), including script itemization, Unicode BiDi resolution, glyph shaping, justification, tab handling, elision, cursor movement, and decoration drawing.
- Handles both `QTextDocument`-backed layout and standalone `QTextLayout`/raw-font paths.

**Important symbols / configuration**
- `Itemizer`: splits text into `QScriptItem`s based on script/flags/capitalization (`SmallCaps`, `Capitalize`, upper/lower transforms).
- `QBidiAlgorithm`: in-file Unicode BiDi implementation (explicit/implicit levels, isolates, bracket pairing, reorder prep).
- `QTextEngine::bidiReorder()`: L2 visual reordering by levels.
- Shaping paths:
  - `shapeText()` generic path and spacing/visibility handling.
  - `shapeTextWithHarfbuzzNG()` (guarded by `QT_CONFIG(harfbuzz)`) for OpenType shaping/features/kerning/ligature policy.
- Emoji segmentation: optional (`!QT_NO_EMOJISEGMENTER`) via bundled scanner, can be disabled with engine/option flags.
- Layout memory model: `LayoutData` + `ensureSpace()`/`reallocate()` + stack-backed variant (`QStackTextEngine`).
- Formatting/preedit integration: `setFormats()`, `resolveFormats()`, `setPreeditArea()`.
- Line services: `shapeLine()`, `justify()`, `alignLine()`, width/bounding box queries, visual cursor movement helpers.

**Dependencies**
- Qt internals: `qtextformat_p`, `qtextdocument_p`, `qunicodetables_p`, `qunicodetools_p`, `qfontengine_p`, `qrawfont_p`, `qabstracttextdocumentlayout_p`.
- HarfBuzz (`qharfbuzzng_p.h`) when enabled.
- Emoji segmenter C scanner under `3rdparty/emoji-segmenter`.
- Input method/direction via `QGuiApplication::inputMethod()`.

**Integration role**
- Central low-level engine beneath `QTextLayout`/`QTextLine` and document layout; bridges Unicode analysis + font engine shaping + render metrics.
- Supplies reusable primitives used across painting, selection, cursor nav, and truncation behavior.

**Risks / sharp edges**
- Complex parser-like Unicode logic (BiDi + emoji + grapheme/cluster handling) is high-risk for correctness and security hardening.
- Heavy pointer/index arithmetic around surrogate pairs, clusters, and reallocating glyph buffers; off-by-one or stale-pointer bugs are plausible.
- Multiple conditional paths (`harfbuzz`, `rawfont`, document/non-document, emoji on/off) increase behavior divergence and test surface.
- OOM/error paths mostly return failure/placeholder glyphs; callers must tolerate degraded shaping.
- Visual/logical cursor transitions in mixed-direction text are subtle and regression-prone.

**Study notes**
- Trace execution in this order: `validate()` -> `itemize()` -> `shape(item)`/`shapeLine()` -> line metrics/paint helpers.
- For BiDi debugging, focus on `QBidiAlgorithm::process()` and run generation + isolated sequence resolution (`W*`, `N*`, `I*`, `L1` phases).
- For shaping issues, compare HarfBuzz vs non-HarfBuzz branches and inspect `logClusters` monotonicity guarantees.
- For layout bugs, inspect `LayoutData::reallocate()` invariants and how `glyph_data_offset`/`used` move.

---

## `sources/desktop/qtbase/src/gui/text/qtextengine_p.h`

**Purpose**
- Private header defining `QTextEngine` internals, data structures, and APIs used by Qt GUI text layout implementation.

**Important symbols / configuration**
- Core structs:
  - `glyph_metrics_t`: fixed-point glyph bounds/advance utilities.
  - `QScriptAnalysis`: per-char script, case/space/object flags, BiDi state.
  - `QGlyphLayout`: packed SoA glyph buffers (`offsets/glyphs/advances/justifications/attributes`) with `mid`, `clear`, `grow`.
  - `QScriptItem`, `QScriptLine`: item/run and laid-out line metadata.
- `QTextEngine::LayoutData`: mutable storage for items, glyph/log-cluster buffers, char attributes, allocation state.
- `QTextEngine` API surface for itemization, shaping, justification, width/bounds, elision, cursor movement, decorations, and format/preedit management.
- Compile-time gates:
  - `QT_CONFIG(harfbuzz)` shaping entrypoint declaration.
  - `QT_NO_RAWFONT`-guarded raw font path fields.
  - Private API warning: not stable across Qt versions.

**Dependencies**
- Private Qt headers: fixed-point math, font/document internals, Unicode tools.
- Public GUI types: `QTextLayout`, `QTextOption`, `QTextCursor`, `QPainter`, etc.
- HarfBuzz forward decl (`hb_buffer_t`) for optional shaping backend.
- STL `std::vector` used for insertion-point helpers.

**Integration role**
- Contract between higher-level text layout components and `qtextengine.cpp` implementation.
- Encapsulates memory layout/performance choices (contiguous glyph storage, cache fields, bitfields) critical to rendering throughput.

**Risks / sharp edges**
- Private ABI/API: downstream code must not rely on stability.
- Bitfields and packed data structures are efficient but easy to misuse across platforms/compilers.
- Manual memory/reallocation logic in `LayoutData`/`QGlyphLayout` requires strict invariants.
- Many mutable members in `const` methods (lazy caches) imply reentrancy/thread-safety concerns if misused outside expected single-thread GUI usage.

**Study notes**
- Read this file first to map data ownership (`layoutData`, `specialData`, font-engine cache), then map each method to `.cpp` implementation.
- Pay attention to `ensureSpace()` and `logClusters()/shapedGlyphs()` helpers; they are central to almost every text metric/path operation.
- Treat `QTextLineItemIterator` as the bridge from shaped items to per-line visual traversal/selection geometry.

