# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcmapc.h

Source group: `group-013943-8b320d647f8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcmap.c`
- **Purpose:** Implements TrueType/OpenType `cmap` parsing, validation, lookup, and iteration for formats 0, 2, 4, 6, 8, 10, 12, 13, 14, plus optional synthetic Unicode cmap from PostScript names.
- **Important symbols/config:** `tt_face_build_cmaps`, `tt_get_cmap_info`, per-format `tt_cmap*_validate/char_index/char_next/get_info`, `TT_CONFIG_CMAP_FORMAT_*`, `FT_CONFIG_OPTION_POSTSCRIPT_NAMES`, `TT_CMAP_FLAG_UNSORTED`, `TT_CMAP_FLAG_OVERLAPPING`.
- **Dependencies:** `ftvalid` validator framework (`setjmp`-based), `ftstream` byte readers, `ttload.h`/`ttpost.h`, service `svpscmap`, class list from `ttcmapc.h`.
- **Integration role:** Central cmap factory for `TT_Face`; validates subtable, instantiates `FT_CMap` objects, stores format-4 behavior flags for lookup strategy, exposes cmap metadata via `tt_get_cmap_info`.
- **Risks:** Many malformed-font compatibility paths (length fixes, overlapping segments, bad final segments) can hide subtle edge cases; heavy pointer arithmetic and format-specific semantics make bounds/overflow mistakes high-impact.
- **Study notes:** Start with format 4/12/13/14 lookup flows and validation levels (`DEFAULT/TIGHT/PARANOID`), then review how `tt_face_build_cmaps` tolerates partial corruption while keeping usable subtables.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcmap.h`
- **Purpose:** Declares TT cmap class model and shared validation structures/macros.
- **Important symbols/config:** `TT_CMapRec`, `TT_CMap_ClassRec`, `TT_ValidatorRec`, `FT_DEFINE_TT_CMAP`, `TT_VALID_GLYPH_COUNT`, format-4 flags.
- **Dependencies:** `tttypes.h`, `ftvalid.h`, `svttcmap.h`, generated class declarations via `ttcmapc.h`.
- **Integration role:** Contract between cmap implementations (`ttcmap.c`) and SFNT/charmap service layers.
- **Risks:** Macro-heavy class declaration style can obscure ABI/field ordering if modified.
- **Study notes:** Map this header’s class layout directly to each `FT_DEFINE_TT_CMAP` instance in `ttcmap.c`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcmapc.h`
- **Purpose:** Compile-time registry list of enabled cmap class records.
- **Important symbols/config:** `TTCMAPCITEM(tt_cmap*_class_rec)` entries gated by `TT_CONFIG_CMAP_FORMAT_*`.
- **Dependencies:** Included multiple times with different `TTCMAPCITEM` definitions (X-macro pattern).
- **Integration role:** Drives supported cmap formats in `tt_cmap_classes[]`.
- **Risks:** Missing/incorrect format macro toggles silently drop support.
- **Study notes:** Treat as a build-configuration manifest, not logic-bearing code.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcolr.c`
- **Purpose:** Loads and serves OpenType `COLR` v0/v1 color glyph data, including paint graph traversal, layer iteration, clip boxes, and optional variable-font deltas.
- **Important symbols/config:** `tt_face_load_colr`, `tt_face_get_colr_layer`, `tt_face_get_colr_glyph_paint`, `tt_face_get_paint`, `tt_face_get_colorline_stops`, `tt_face_colr_blend_layer`, `read_paint`, `TT_CONFIG_OPTION_COLOR_LAYERS`, `TT_CONFIG_OPTION_GX_VAR_SUPPORT`.
- **Dependencies:** Requires `CPAL` (`face->cpal`), uses `ftstream`, `ftcalc`, `ftcolor`, `TTAG_COLR`; variable path depends on MM service (`svmm`) and item variation store loaders.
- **Integration role:** Backend for FreeType COLR API objects (`FT_OpaquePaint`, `FT_COLR_Paint`, iterators), plus legacy bitmap compositing path for layered glyph rendering.
- **Risks:** Complex pointer/offset validation in nested paint tables; variable-delta application has TODOs/overflow concerns; composite/transform recursion correctness depends on strict bounds checks.
- **Study notes:** Follow data lifecycle: table load -> binary search base glyph record -> opaque paint cursor -> `read_paint` decoding; then inspect how root transform insertion preserves client rendering semantics.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcolr.h`
- **Purpose:** Declares COLR load/free/access APIs exposed inside SFNT module.
- **Important symbols/config:** Entry points for layer iteration, paint retrieval, clipbox retrieval, colorline stops, and blending.
- **Dependencies:** `ttload.h` for `TT_Face` and stream types.
- **Integration role:** Interface consumed by face loader and higher-level color APIs.
- **Risks:** API correctness relies on iterator state discipline (`FT_LayerIterator`, `FT_ColorStopIterator`).
- **Study notes:** Pair each declaration with implementation branch for v0 vs v1 behavior.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcpal.c`
- **Purpose:** Loads/parses `CPAL` palette table, stores palette metadata, and activates palette colors into `face->palette`.
- **Important symbols/config:** `tt_face_load_cpal`, `tt_face_free_cpal`, `tt_face_palette_set`, internal `Cpal` struct, `TT_CONFIG_OPTION_COLOR_LAYERS`.
- **Dependencies:** `tttags` (`TTAG_CPAL`), `ftstream`, `ftcolor`; shares state with `face->palette_data` and COLR loader.
- **Integration role:** Prerequisite for COLR rendering (`tt_face_load_colr` rejects missing CPAL), and runtime palette switching source.
- **Risks:** Multiple optional v1 offset tables (types/labels) require careful bounds checks; partial allocation failures can leave mixed optional metadata pointers.
- **Study notes:** Verify palette index math (`color_index + num_entries <= num_colors`) and how v1 name/flag arrays are optional.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttcpal.h`
- **Purpose:** Declares CPAL load/free/palette-select functions.
- **Important symbols/config:** `tt_face_load_cpal`, `tt_face_free_cpal`, `tt_face_palette_set`.
- **Dependencies:** `ttload.h`.
- **Integration role:** Small internal API layer connecting SFNT face init and color consumers.
- **Risks:** None in header itself; semantic risk is callers assuming CPAL always exists.
- **Study notes:** Read with `ttcolr.c` to understand strict CPAL-before-COLR ordering.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttgpos.c`
- **Purpose:** Implements constrained GPOS parser/accessor for simple kerning extraction from `kern` features in `GPOS` pair positioning subtables.
- **Important symbols/config:** `tt_face_load_gpos`, `tt_face_done_gpos`, `tt_face_get_gpos_kerning`; validators for Coverage/ClassDef/Feature/Lookup/PairPos1/PairPos2; `TT_CONFIG_OPTION_GPOS_KERNING`.
- **Dependencies:** `ftstream`, `tttags` (`TTAG_GPOS`, `TTAG_kern`), face table loader; internal allocated `face->gpos_table` plus subtable offset list.
- **Integration role:** Alternative/additional kerning source beyond legacy `kern` table, but intentionally limited to valueFormat1=`xAdvance` and valueFormat2 empty.
- **Risks:** Deliberately ignores script/langsys and most lookup types; strict validation may reject fonts with non-minimal but valid shaping data for broader engines; assumes sorted data for binary searches.
- **Study notes:** Understand design scope: “simple kerning only,” not full shaping. Trace two-phase load: discover used lookups via features, then validate/filter and collect usable subtable offsets.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttgpos.h`
- **Purpose:** Declares optional GPOS kerning load/query API.
- **Important symbols/config:** Functions guarded by `TT_CONFIG_OPTION_GPOS_KERNING`.
- **Dependencies:** `ftstream.h`, `tttypes.h`.
- **Integration role:** Internal boundary for SFNT loader and kerning query call sites.
- **Risks:** Build-flag dependent API presence can create conditional call-path complexity.
- **Study notes:** Check caller compile guards match this header guard.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttkern.c`
- **Purpose:** Parses legacy TrueType `kern` table and provides pair kerning lookup.
- **Important symbols/config:** `tt_face_load_kern`, `tt_face_done_kern`, `tt_face_get_kerning`, `TT_KERN_INDEX`, face bitmasks `kern_avail_bits`/`kern_order_bits`.
- **Dependencies:** `ftstream`, `tttags` (`TTAG_kern`), `sferrors`; uses extracted raw table memory and in-place scanning.
- **Integration role:** Fast legacy kerning path with support for multiple subtables (up to 32), format-0 horizontal only, binary search when ordered.
- **Risks:** Legacy format quirks and partial-corruption handling; unsupported formats silently skipped; additive vs override behavior depends on coverage bit 3.
- **Study notes:** Focus on load-time precomputation of availability/order bits, which directly controls runtime lookup performance.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttkern.h`
- **Purpose:** Declares legacy `kern` table load/free/query functions.
- **Important symbols/config:** `tt_face_load_kern`, `tt_face_done_kern`, `tt_face_get_kerning`.
- **Dependencies:** `ftstream.h`, `tttypes.h`.
- **Integration role:** Shared internal interface for SFNT face lifecycle and kerning retrieval.
- **Risks:** None in declaration-only file.
- **Study notes:** Compare with `ttgpos.h` to see dual kerning sources (legacy `kern` vs simplified `GPOS`).

