# Research: sources/desktop/qtbase/src/gui/text/qplatformfontdatabase.cpp

Source group: `group-014398-b39e243bb228`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/text/qfragmentmap_p.h`
- Purpose: Private, template-based fragment container implementing an order-statistics red-black tree with array-backed node storage.
- Important symbols/config: `QFragment<N>` node shape (`parent/left/right/color`, `size_left_array`, `size_array`); `QFragmentMapData<Fragment>` for allocation/tree ops; `QFragmentMap<Fragment>` wrapper with iterators and lifecycle hooks (`initialize/free/invalidate` expected on `Fragment`).
- Dependencies: Qt private globals/tools, `qCalculateGrowingBlockSize`, `Q_ASSERT`, manual `realloc/free`.
- Integration role: Core text-internal structure for position-based fragment lookup (`findNode`), insertion/removal, and cumulative length accounting across one or more size fields.
- Risks: Complex invariant maintenance (`size_left_array` updates during rotations/erase), manual memory management, non-API private header can change without compatibility guarantees.
- Study notes: Focus on `insert_single`, `erase_single`, `rotateLeft/Right`, and how cumulative sizes are updated up ancestor chains.

## `sources/desktop/qtbase/src/gui/text/qglyphrun.cpp`
- Purpose: Implementation of `QGlyphRun` value type for passing shaped glyph IDs + positions + font metadata.
- Important symbols/config: Copy-on-write via `QExplicitlySharedDataPointer`; `setRawData()` stores non-owning pointers; flag API (`Overline`, `Underline`, `StrikeOut`, `RightToLeft`, `SplitLigature`); `stringIndexes`/`sourceString` (since 6.5).
- Dependencies: `QGlyphRunPrivate`, `QRawFont`, Qt containers/geometry.
- Integration role: Bridge between shaping/layout (`QTextLayout::glyphRuns()`) and painting (`QPainter::drawGlyphRun()`).
- Risks: `setRawData()` lifetime contract is caller-owned; thread-local validity constraints of `QRawFont`; computed `boundingRect()` can be expensive for large runs.
- Study notes: Equality checks compare raw arrays when detached; detach boundaries matter for performance and mutation semantics.

## `sources/desktop/qtbase/src/gui/text/qglyphrun.h`
- Purpose: Public API declaration for glyph-run transport object.
- Important symbols/config: `GlyphRunFlag`/`GlyphRunFlags`, raw data setters, decoration helpers, bounding rect and source-string/index metadata.
- Dependencies: `QRawFont`, `QList`, `QPointF`, shared-data infrastructure.
- Integration role: Stable public contract used by text layout and painting code.
- Risks: API exposes both owning (`QList`) and non-owning (`setRawData`) pathways; misuse can cause dangling references.
- Study notes: Private concatenation operators (`operator+`, `operator+=`) are reserved for internal collaborators (`QTextLine`, private class).

## `sources/desktop/qtbase/src/gui/text/qglyphrun_p.h`
- Purpose: Internal shared-data payload backing `QGlyphRun`.
- Important symbols/config: `QGlyphRunPrivate` stores both container-backed data (`glyphIndexes`, `glyphPositions`) and pointer-backed views (`glyphIndexData`, `glyphPositionData`), plus flags, raw font, bounding rect, source metadata.
- Dependencies: `QSharedData`, `QRawFont`, `QGlyphRun`.
- Integration role: Enables COW behavior and mixed ownership model for glyph/position arrays.
- Risks: Copy constructor preserves raw pointers; correctness depends on detach/lifetime discipline in public API.
- Study notes: `textRangeStart/end` exist for internal text-range tracking even though not surfaced in public header.

## `sources/desktop/qtbase/src/gui/text/qharfbuzzng.cpp`
- Purpose: Qt↔HarfBuzz glue for Unicode properties and font callbacks.
- Important symbols/config: Large `_qtscript_to_hbscript` mapping with `HB_VERSION_ATLEAST` guards; unicode callbacks (`combining class`, `category`, `mirroring`, `script`, `compose/decompose`); font callbacks sourcing metrics/glyphs/tables from `QFontEngine`; per-font design-metrics user data key.
- Dependencies: HarfBuzz C API, `QChar`, `QString` normalization, `QFontEngine` internals, `Q_GLOBAL_STATIC`.
- Integration role: Supplies HarfBuzz with Qt-backed Unicode/font behavior and caches `hb_face_t`/`hb_font_t` per `QFontEngine`.
- Risks: Compose/decompose path uses normalization (not cheap); variation-selector callback is TODO; manual table-buffer allocation/error paths require care.
- Study notes: `hb_qt_face_get_for_engine()` and `hb_qt_font_get_for_engine()` are the main cache entry points.

## `sources/desktop/qtbase/src/gui/text/qharfbuzzng_p.h`
- Purpose: Private declarations for HarfBuzz bridge functions.
- Important symbols/config: `QT_REQUIRE_CONFIG(harfbuzz)` gate; full HarfBuzz include in GUI build vs minimal forward declarations otherwise.
- Dependencies: QtGui private global header, `QChar`, `QFontEngine`, HarfBuzz types.
- Integration role: Shared interface used by shaping/text engine internals.
- Risks: Private header, compile-time feature gating can change build behavior across platforms/configs.
- Study notes: Unicode conversion helpers are only available when building GUI lib.

## `sources/desktop/qtbase/src/gui/text/qinputcontrol.cpp`
- Purpose: Shared input filtering/shortcut helpers for text input controls.
- Important symbols/config: `isAcceptableInput()` logic (format chars allowed, Ctrl/Ctrl+Shift rejected, printable/private-use/surrogate handling, tab acceptance for `TextEdit`), `isCommonTextEditShortcut()`, MIME selection wrapper/converter registration.
- Dependencies: `QKeyEvent`, `QInputMethodEvent`, `QMimeData`, `QMetaType`.
- Integration role: Centralizes keystroke acceptance and IME MIME extraction behavior for input widgets.
- Risks: Modifier handling is platform-sensitive; shortcut matching behind `QT_CONFIG(shortcut)`; converter registration relies on static init path.
- Study notes: `selectionWrapper()` preserves backward compatibility for code expecting plain `QString`.

## `sources/desktop/qtbase/src/gui/text/qinputcontrol_p.h`
- Purpose: Private class declaration for input-control helper.
- Important symbols/config: `Type` enum (`LineEdit`, `TextEdit`), static shortcut/mime helpers, immutable `m_type`.
- Dependencies: `QObject`, QtGui global/export/private global headers.
- Integration role: Internal base utility shared by text entry controls.
- Risks: Private API stability is not guaranteed.
- Study notes: Constructor overload with `QObjectPrivate` supports internal subclassing patterns.

## `sources/desktop/qtbase/src/gui/text/qplatformfontdatabase.cpp`
- Purpose: Base implementation for platform font database and writing-system support utilities.
- Important symbols/config: Registration helpers (`registerFont`, `registerFontFamily`, aliases), `QSupportedWritingSystems` COW container, default virtual behavior (mostly stubs/warnings), OS/2/TrueType bit parsing (`writingSystemsFromOS2Table`, `writingSystemsFromTrueTypeBits`), standard sizes list.
- Dependencies: `QFontEngine`, `QFontDatabasePrivate`, `QGuiApplication`, `QLibraryInfo`, endian helpers, QPA screen/integration stack.
- Integration role: Extension point for platform plugins to discover fonts, create engines, and expose capabilities.
- Risks: Default methods intentionally return unsupported behavior; OS/2 bit heuristics can be incomplete; typo-like external symbol name (`hanlde`) is part of internal linkage contract.
- Study notes: `repopulateFontDatabase()` invalidates global cache; app fonts survive repopulation flow.

## `sources/desktop/qtbase/src/gui/text/qplatformfontdatabase.h`
- Purpose: QPA-facing interface for custom platform font backends.
- Important symbols/config: `QPlatformFontDatabase` virtual API (populate, fallback lists, font engine creation, alias resolution, capability flags); `QSupportedWritingSystems` wrapper type; logging category export.
- Dependencies: QtGui/QtCore types, private font engine/database headers.
- Integration role: Contract implemented by platform integration plugins.
- Risks: QPA API is explicitly not for application use and may break source/binary compatibility.
- Study notes: Includes static helper/callback methods used by implementations to register discovered fonts.

## `sources/desktop/qtbase/src/gui/text/qrawfont.cpp`
- Purpose: Implementation of low-level physical font handle API (`QRawFont`).
- Important symbols/config: Loading from file/data, glyph lookup (`glyphIndexesForString/chars`), advances (with `KernedAdvances`/`UseDesignMetrics`), raster/path extraction, table access, writing-system probing from OS/2, engine selection via `fromFont`.
- Dependencies: `QRawFontPrivate`, `QPlatformFontDatabase`, `QFontEngine`, `QGuiApplication` platform integration, endian/file/path support.
- Integration role: Supplies glyph/metric primitives used by shaping, custom text rendering, and `QGlyphRun`.
- Risks: Thread-local validity constraints; `fromFont()` can be expensive; kerning path only covers `KERN` table and not full shaping behavior.
- Study notes: Equality/hash are engine-pointer based; pixel-size changes clone underlying engine.

## `sources/desktop/qtbase/src/gui/text/qrawfont.h`
- Purpose: Public API declaration for low-level raw font access.
- Important symbols/config: `AntialiasingType`, `LayoutFlag` bitflags, glyph metrics/query APIs, table extraction, font loading, static `fromFont`.
- Dependencies: Qt font/geometry/image/path primitives.
- Integration role: Public entry point for advanced glyph-level workflows outside high-level `QFont` abstraction.
- Risks: Caller must understand shaping limits and thread-local behavior documented in implementation/docs.
- Study notes: Overloads provide both container-based and pointer-based bulk glyph operations.

## `sources/desktop/qtbase/src/gui/text/qrawfont_p.h`
- Purpose: Private storage/lifecycle management for `QRawFont`.
- Important symbols/config: Holds `QFontEngine*`, hinting preference, atomic ref, debug-only owning thread tracking; `setFontEngine()` manages manual ref/deref.
- Dependencies: Qt private globals, `qfontengine_p.h`, threading APIs.
- Integration role: Enforces internal ownership and thread-affinity assertions for raw font instances.
- Risks: Refcount/thread invariants are correctness-critical; mostly guarded in debug builds.
- Study notes: `loadFromData()` delegates engine creation to platform font database.

## `sources/desktop/qtbase/src/gui/text/qstatictext.cpp`
- Purpose: Implementation of `QStaticText` caching pipeline for repeated text drawing.
- Important symbols/config: COW `QStaticTextPrivate`; `prepare()` pre-layout; `paintText()` chooses plain `QTextLayout` vs rich `QTextDocument`; custom recorder/device (`DrawTextItemRecorder/Device`) captures glyphs/positions/items into pools.
- Dependencies: `QTextLayout`, `QTextDocument`, `QPaintEngine`, `QFontEngine`, fixed-point glyph structures.
- Integration role: Converts text into reusable glyph draw items to reduce repeated layout overhead.
- Risks: Cache invalidates on text/font/transform option changes; projected transforms are slower; manual array allocation/copies in `init()`.
- Study notes: Affine/static usage benefits most; rich text layout supported but only text-affecting HTML semantics.

## `sources/desktop/qtbase/src/gui/text/qstatictext.h`
- Purpose: Public API for cached static text drawing.
- Important symbols/config: `PerformanceHint` (`ModerateCaching`, `AggressiveCaching`), text/content/width/options APIs, `prepare()`, size query, equality.
- Dependencies: `QFont`, `QTransform`, `QTextOption`, shared-data pointer.
- Integration role: User-facing optimization type consumed by `QPainter::drawStaticText()`.
- Risks: Performance gains depend on stable painter state; frequent mutations negate caching.
- Study notes: Declared as metatype for QVariant-style usage.

## `sources/desktop/qtbase/src/gui/text/qstatictext_p.h`
- Purpose: Internal data structures for static text cached draw items.
- Important symbols/config: `QStaticTextUserData` extensible backend payload; `QStaticTextItem` with shared `QFontEngine`, optional backend user data, pooled glyph/position offsets; `QStaticTextPrivate` owning pools/layout metadata/flags.
- Dependencies: texture glyph cache internals, color/font engine shared-data types.
- Integration role: Memory layout optimized for replaying glyph draws across paint calls.
- Risks: Tight manual memory/bitfield packing and pointer-offset unions are error-prone if invariants drift.
- Study notes: Comments document approximate per-item/per-text memory footprint.

## `sources/desktop/qtbase/src/gui/text/qsyntaxhighlighter.cpp`
- Purpose: Implementation of incremental syntax highlighting framework over `QTextDocument`.
- Important symbols/config: `QSyntaxHighlighterPrivate` tracks document, pending/full rehighlight state, per-block formatting buffer; block reformat propagation when block state changes; preedit-area-safe format application.
- Dependencies: `QTextDocument`, `QTextLayout`, `QTextBlock`, QObject private slots/signals, `QTimer`.
- Integration role: Core engine calling subclass `highlightBlock()` and applying formatting ranges without mutating document text.
- Risks: Full rehighlight can be costly on large docs; recursive reformat guard is essential; correctness depends on subclass block-state discipline.
- Study notes: `setDocument()` clears existing block formats and rehooks `contentsChange` for incremental updates.

## `sources/desktop/qtbase/src/gui/text/qsyntaxhighlighter.h`
- Purpose: Public abstract base class for document syntax highlighters.
- Important symbols/config: virtual `highlightBlock()`, formatting helpers (`setFormat` overloads), block state/user-data APIs, `rehighlight` slots.
- Dependencies: QObject, text object/block APIs.
- Integration role: Extension point used by editors and tools for syntax coloring/stateful parsing.
- Risks: API correctness depends on subclass implementation quality; `Q_DISABLE_COPY` enforces non-copyable QObject semantics.
- Study notes: Private slots route document change events into internal incremental formatting logic.

## `sources/desktop/qtbase/src/gui/text/qt_attribution.json`
- Purpose: Third-party attribution manifest for text-related embedded data.
- Important symbols/config: Entry for Adobe Glyph List For New Fonts (`aglfn`), version `1.7`, BSD-3-Clause, mapped source file `qfontsubset_agl.cpp`.
- Dependencies: Qt attribution tooling and compliance docs generation.
- Integration role: Licensing/compliance metadata, not runtime text logic.
- Risks: Compliance risk if version/license/file mapping drifts from actual bundled data.
- Study notes: Declares usage for PDF text export glyph-name standardization.

