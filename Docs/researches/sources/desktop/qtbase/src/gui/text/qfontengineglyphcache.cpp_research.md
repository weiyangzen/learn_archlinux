# Research: sources/desktop/qtbase/src/gui/text/qfontengineglyphcache.cpp

Source group: `group-014397-7118ad8c4c7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/text/qfontengine.cpp`
- **Purpose:** Core implementation of `QFontEngine` plus `QFontEngineBox` and `QFontEngineMulti`; handles glyph lookup, shaping support hooks, metrics, kerning, cmap parsing, glyph caching, fallback font routing, and bitmap/path conversion.
- **Important symbols/config:** `QFontEngine::getGlyphPositions`, `initializeHeightMetrics`, `processHheaTable`, `processOS2Table`, `loadKerningPairs`, `getCMap`, `getTrueTypeGlyphIndex`, `QFontEngineMulti::stringToCMap`; env toggles `QT_USE_SYSTEM_LINE_METRICS`, `QT_DISABLE_EMOJI_SEGMENTER`, `QT_MAX_CACHED_GLYPH_SIZE`.
- **Dependencies:** HarfBuzz (`hb-ot`/`qharfbuzzng_p.h`) when enabled, `QFontDatabasePrivate`, `QGuiApplicationPrivate`/platform integration, `QFontEngineGlyphCache`, text layout structs (`QGlyphLayout`, `QTextItem`), SFNT table data from backend engines.
- **Integration role:** This is the polymorphic center for platform font backends (DirectWrite/Freetype/etc.) and higher text APIs (`QTextLayout`, `QFontMetrics`, PDF subset/export paths). `QFontEngineMulti` is critical for font fallback and emoji/variation-selector behavior.
- **Risks:** Security-sensitive parser paths (`cmap`, `kern`, `maxp`, `hhea`, `OS/2`) are manually decoded; many bounds checks exist (`qSafeFromBigEndian`) but malformed font edge cases remain high-risk. Also mutable glyph arrays are temporarily rewritten in multi-engine run splitting, so correctness depends on careful restore paths.
- **Study notes:** Follow call chain from `stringToCMap` → `recalcAdvances`/`doKerning` → `boundingBox`/`tightBoundingBox`; separately trace fallback encoding in high-byte glyph tagging (`glyph |= x << 24`).

### `sources/desktop/qtbase/src/gui/text/qfontengine_p.h`
- **Purpose:** Private contract for font engines; defines virtual surface for glyph mapping, metrics, raster/path generation, sfnt access, kerning, caching, fallback behavior, and variable-axis exposure.
- **Important symbols/config:** `QFontEngine::Type`, `GlyphFormat`, `ShaperFlags`, `FaceId`, `Properties`, `Glyph` struct, `isIgnorableChar`, `disableEmojiSegmenter`, glyph cache API (`setGlyphCache`/`glyphCache`), static sfnt helpers.
- **Dependencies:** `qtextengine_p.h`, `qfont_p.h`, `QFontVariableAxis`, `QTransform`, `QPainterPath`, shared-data wrappers.
- **Integration role:** Base ABI used by all concrete backend engines and by wrappers (`QFontEngineMulti`, `QFontEngineBox`), and consumed by text metrics/layout/public APIs.
- **Risks:** Private API instability (explicit warning). Thread-safety/ownership concerns around mutable caches and ref-counted engine lifetime must be respected by consumers.
- **Study notes:** Treat this file as the behavioral spec; implementation details in `qfontengine.cpp` map almost one-to-one to these virtuals.

### `sources/desktop/qtbase/src/gui/text/qfontengineglyphcache.cpp`
- **Purpose:** Out-of-line destructor definition for `QFontEngineGlyphCache` to avoid duplicated vtables/RTTI issues.
- **Important symbols/config:** `QFontEngineGlyphCache::~QFontEngineGlyphCache()`.
- **Dependencies:** `qfontengineglyphcache_p.h`.
- **Integration role:** Required link-time anchor for glyph cache polymorphism.
- **Risks:** None beyond standard virtual destruction correctness.
- **Study notes:** Tiny file; real behavior lives in the header and concrete cache subclasses elsewhere.

### `sources/desktop/qtbase/src/gui/text/qfontengineglyphcache_p.h`
- **Purpose:** Private shared-data base object for per-context glyph caches.
- **Important symbols/config:** Constructor enforces `m_format != Format_None`; stores `m_format`, `m_transform`, `m_color`; typedefs `GlyphPointerHash`/`GlyphIntHash`.
- **Dependencies:** `QSharedData`, `QFontEngine` enums/types, `QTransform`, `QColor`.
- **Integration role:** Objects are managed inside `QFontEngine::m_glyphCaches`; lookup key includes format/color/transform.
- **Risks:** Cache-key mismatch bugs (especially transform/color) can cause wrong glyph reuse; shared-data lifetime must match engine context lifetime.
- **Study notes:** Pair with `QFontEngine::glyphCache()` matching logic (`qtransform_equals_no_translate`).

### `sources/desktop/qtbase/src/gui/text/qfontinfo.h`
- **Purpose:** Public lightweight query object exposing resolved font attributes.
- **Important symbols/config:** `family`, `styleName`, `pixelSize`, `weight`, `fixedPitch`, `exactMatch`, `variableAxes`.
- **Dependencies:** `QFont`, `QFontPrivate` shared pointer, `QFontVariableAxis`.
- **Integration role:** User-facing inspector for selected font resolution results after fallback/style matching.
- **Risks:** Snapshot semantics can surprise users (not auto-updated after font changes).
- **Study notes:** Variable-axis surfacing here connects to backend support via `QFontEngine::variableAxes()`.

### `sources/desktop/qtbase/src/gui/text/qfontmetrics.cpp`
- **Purpose:** Implementation of `QFontMetrics` and `QFontMetricsF` (integer/float text metrics and bounds APIs).
- **Important symbols/config:** `horizontalAdvance`, `boundingRect`, `tightBoundingRect`, `elidedText`, `inFontUcs4`, separator `'\x9c'` for variable-length string variants.
- **Dependencies:** `QFontPrivate` engine selection (`engineForScript`, `engineForCharacter`), `QStackTextEngine`, `qt_format_text`, `QFontEngine`.
- **Integration role:** Main public text-measurement bridge used by widgets/painters/layout code, delegating nearly all real metric work to `QFontEngine`.
- **Risks:** API caveats around single-char advance for complex scripts/marks; integer rounding in `QFontMetrics` can hide fractional layout differences.
- **Study notes:** Compare `QFontMetrics` vs `QFontMetricsF` paths; both share logic but differ in rounding and script-engine selection details.

### `sources/desktop/qtbase/src/gui/text/qfontmetrics.h`
- **Purpose:** Public declarations for metric query APIs (`QFontMetrics`, `QFontMetricsF`).
- **Important symbols/config:** Overload set for advance/bounds/elision; compatibility constructor with `QPaintDevice`; equality and shared semantics.
- **Dependencies:** `QFont`, `QRect/QRectF`, `QTextOption`, `QFontPrivate` pointer.
- **Integration role:** Stable API surface consumed widely in Qt GUI apps.
- **Risks:** None in header itself; behavior depends on backend engines and text shaper correctness.
- **Study notes:** Read together with cpp docs for nuanced behavioral differences (`boundingRect` vs `tightBoundingRect`, layout flags effects).

### `sources/desktop/qtbase/src/gui/text/qfontsubset.cpp`
- **Purpose:** Generates font subsets/embeddings for PDF and builds synthetic TrueType data (tables/glyph outlines) from `QFontEngine`.
- **Important symbols/config:** `QFontSubset::toTruetype`, `widthArray`, `createToUnicodeMap`, `symbol_map`, `QTtfStream`, table generators (`head/hhea/maxp/name`), path-to-TTF conversion pipeline.
- **Dependencies:** `QFontEngine` properties/glyph outlines/SFNT tables, `QPdf::ByteStream`, `QPainterPath`, autogenerated AGL map (`qfontsubset_agl.cpp`).
- **Integration role:** Core of text/font embedding in Qt PDF output path; maps runtime glyph usage to embedded subset tables and Unicode maps.
- **Risks:** Marked security-critical parser/generator area; manual binary table assembly/parsing is error-prone (bounds, numeric conversions, malformed input font tables, truncation).
- **Study notes:** Pipeline is: collect glyph IDs → get outlines/metrics → build glyf/loca/hmtx/maxp/hhea/head/name(+OS/2) → checksum bind; inspect `noEmbed` path for licensing/fallback behavior.

### `sources/desktop/qtbase/src/gui/text/qfontsubset_agl.cpp`
- **Purpose:** Autogenerated Adobe Glyph List mapping for Unicode↔glyph-name resolution.
- **Important symbols/config:** `glyph_names` blob, `AGLEntry`, `unicode_to_agl_map`, `unicode_to_agl_map_size`.
- **Dependencies:** Used by `QFontSubset::glyphName`.
- **Integration role:** Supplies canonical PostScript glyph names when generating PDF/font subsets.
- **Risks:** Data integrity/version drift only; logic is simple lookup.
- **Study notes:** Do not hand-edit; regenerated from AGL database.

### `sources/desktop/qtbase/src/gui/text/qfontsubset_p.h`
- **Purpose:** Private holder for subset state and API used by PDF/font embedding.
- **Important symbols/config:** Members `glyph_indices`, `downloaded_glyphs`, `standard_font`, `noEmbed`, `emSquare`, `widths`; ctor refs engine and pre-adds glyph 0 when PDF enabled.
- **Dependencies:** `QFontEngine` lifetime/refcount, PDF-specific methods behind `#ifndef QT_NO_PDF`.
- **Integration role:** Mutable state object passed through subset generation/export flow.
- **Risks:** Ownership correctness is crucial (`ref.ref()` / `deref()` delete); mutable members used in `const` methods require discipline.
- **Study notes:** `glyph_indices` order defines subset glyph IDs; this directly affects output cmap/width arrays.

### `sources/desktop/qtbase/src/gui/text/qfontvariableaxis.cpp`
- **Purpose:** Implements shared-data value type describing one variable-font axis.
- **Important symbols/config:** Properties `tag`, `name`, `minimumValue`, `maximumValue`, `defaultValue`; `detach()` copy-on-write; debug stream operator.
- **Dependencies:** `QFont::Tag`, `QSharedData`, optional debug stream.
- **Integration role:** Public metadata object surfaced by `QFontInfo::variableAxes()` and used with `QFont::setVariableAxis`.
- **Risks:** Minimal; mostly data container semantics.
- **Study notes:** Backend support is platform-dependent (notably GDI backend caveat on Windows in docs).

### `sources/desktop/qtbase/src/gui/text/qfontvariableaxis.h`
- **Purpose:** Public class declaration and Qt meta-object properties for variable axis metadata.
- **Important symbols/config:** `Q_GADGET`, `Q_PROPERTY` exports, move/copy/shared semantics, `tagString()` helper.
- **Dependencies:** `QFont`, `QSharedData`, Qt meta system.
- **Integration role:** API surface for exposing and introspecting variable axes in C++/QML-like property contexts.
- **Risks:** None significant.
- **Study notes:** Property set is read-only (`CONSTANT`) from meta-object perspective; setters are for manual object construction/manipulation.

### `sources/desktop/qtbase/src/gui/text/qfragmentmap.cpp`
- **Purpose:** Translation unit includes for `qfragmentmap_p.h` and `qtools_p.h`; no implementation in shown chunk.
- **Important symbols/config:** None in this excerpt.
- **Dependencies:** Private utility/header linkage.
- **Integration role:** Likely build anchor for fragment map internals defined inline or elsewhere.
- **Risks:** No functional logic visible here.
- **Study notes:** Need corresponding `qfragmentmap_p.h`/other TU to understand behavior.

