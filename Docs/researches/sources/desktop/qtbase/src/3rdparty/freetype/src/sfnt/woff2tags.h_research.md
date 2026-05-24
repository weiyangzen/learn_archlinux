# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/woff2tags.h

Source group: `group-013944-bf9c7f82700b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttload.c`
- **Purpose**: Core SFNT table-directory and base-table loaders for TrueType/OpenType (`head`, `maxp`, `name`, `cmap`, `OS/2`, `post`, `PCLT`, `gasp`), plus raw table access.
- **Important symbols/config**
  - Lookup/seek: `tt_face_lookup_table`, `tt_face_goto_table`.
  - Directory validation/loading: `check_table_dir`, `tt_face_load_font_dir`.
  - Generic raw read: `tt_face_load_any` (`tag==0` whole font, `tag==1` current table directory).
  - Table-specific loaders: `tt_face_load_head`, `tt_face_load_bhed` (guarded by `TT_CONFIG_OPTION_EMBEDDED_BITMAPS`), `tt_face_load_maxp`, `tt_face_load_name`, `tt_face_load_cmap`, `tt_face_load_os2`, `tt_face_load_post`, `tt_face_load_pclt`, `tt_face_load_gasp`.
  - Cleanup: `tt_face_free_name`.
- **Dependencies / integration role**
  - Uses FreeType stream/frame macros heavily (`FT_STREAM_*`, `FT_FRAME_*`, `FT_GET_*`).
  - Central producer of `TT_Face` state consumed by later modules (`ttmtx`, glyph loaders, name/post/svg/sbit code).
  - Error model via `sferrors.h` (`Table_Missing`, `Unknown_File_Format`, etc.).
- **Risks**
  - Intentional leniency (sanitizing clipped `hmtx`/`vmtx`, tolerating malformed `name` offsets) improves compatibility but may hide malformed-font issues.
  - Many “optional table” paths return table-missing errors that callers must normalize correctly.
  - `tt_face_load_any` trusts caller buffer/length contract; misuse can cause out-of-range reads if higher layers pass bad offsets.
- **Study notes**
  - Good reference for FreeType’s defensive parsing style: validate bounds first, keep partial functionality on broken fonts.
  - Track how `face->num_tables` is adjusted after duplicate/invalid filtering; later logic depends on sanitized directory entries.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttload.h`
- **Purpose**: Internal API contract for base SFNT loading in `ttload.c`.
- **Important symbols/config**
  - Declares all loaders and helpers used across SFNT subsystem.
  - `tt_face_load_bhed` only under `TT_CONFIG_OPTION_EMBEDDED_BITMAPS`.
- **Dependencies / integration role**
  - Includes `ftstream.h` + `tttypes.h`; provides `FT_LOCAL` linkage declarations for sibling modules.
- **Risks / study notes**
  - Header itself is straightforward; correctness depends on call order in higher-level face init code (directory before per-table loaders).

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttmtx.c`
- **Purpose**: Loads metric headers/tables (`hhea`/`vhea`, `hmtx`/`vmtx`) and serves per-glyph bearings/advances.
- **Important symbols/config**
  - Loaders: `tt_face_load_hhea`, `tt_face_load_hmtx`.
  - Query: `tt_face_get_metrics`.
  - Variation adjustment path under `TT_CONFIG_OPTION_GX_VAR_SUPPORT` via `FT_Service_MetricsVariations`.
- **Dependencies / integration role**
  - Consumes offsets/sizes set by table loaders and reads metrics lazily from stream.
  - Used by glyph loaders and sbix path (in `ttsbit.c`) for advance computation.
- **Risks**
  - Out-of-range metric data falls back to zeros; safe but can degrade layout silently.
  - Assumes header structure compatibility between horizontal and vertical structs (documented in comment).
- **Study notes**
  - Shows canonical TrueType metric rule: glyphs beyond `number_Of_HMetrics` reuse last advance and read extra side bearings.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttmtx.h`
- **Purpose**: Internal declarations for metrics loading/query.
- **Important symbols/config**
  - Exposes `tt_face_load_hhea`, `tt_face_load_hmtx`, `tt_face_get_metrics`.
- **Dependencies / integration role**
  - Shared by SFNT loaders and embedded bitmap code that needs outline metrics fallback.
- **Risks / study notes**
  - Minimal surface; main caution is consistent `vertical` flag usage by callers.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttpost.c`
- **Purpose**: Loads/serves PostScript glyph names from `post` table (formats 1.0/2.0/2.5/3.0 behavior).
- **Important symbols/config**
  - Feature gating: whole file under `TT_CONFIG_OPTION_POSTSCRIPT_NAMES`.
  - If `FT_CONFIG_OPTION_POSTSCRIPT_NAMES` exists, delegates Mac names to `psnames` service; else uses built-in 258-name table.
  - Parsing helpers: `load_format_20`, `load_format_25`, `load_post_names`.
  - Public internals: `tt_face_get_ps_name`, `tt_face_free_ps_names`.
- **Dependencies / integration role**
  - Depends on `post` already loaded (`face->postscript.FormatType`) and on `maxp.numGlyphs`.
  - Supplies glyph-name API backing for consumers expecting PS glyph names.
- **Risks**
  - Lazy-load marks `loaded=1` even on failure to avoid repeated attempts; callers get default `.notdef` behavior.
  - Format 2.0 string pool parsing is robust but truncated name data is tolerated (empty-tail fallback).
- **Study notes**
  - Important distinction: this file loads names only; base `post` header parsing is in `ttload.c`.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttpost.h`
- **Purpose**: Internal interface for PS name retrieval/cleanup.
- **Important symbols/config**
  - Declares `tt_face_get_ps_name`, `tt_face_free_ps_names`.
- **Dependencies / integration role**
  - Included by SFNT driver internals where glyph-name access is needed.
- **Risks / study notes**
  - No guards for postscript-name feature in header; compile gating occurs in implementation.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttsbit.c`
- **Purpose**: Embedded bitmap subsystem for TrueType/OpenType (`EBLC/CBLC` + `EBDT/CBDT/bdat`, and `sbix`).
- **Important symbols/config**
  - Feature gated by `TT_CONFIG_OPTION_EMBEDDED_BITMAPS`.
  - Table load/free: `tt_face_load_sbit`, `tt_face_free_sbit`.
  - Strike selection/metrics: `tt_face_set_sbit_strike`, `tt_face_load_strike_metrics`.
  - Glyph image load: `tt_face_load_sbit_image` with internal `TT_SBitDecoder` pipeline.
  - PNG support conditional via `FT_CONFIG_OPTION_USE_PNG` (`Load_SBit_Png`).
- **Dependencies / integration role**
  - Integrates with `ttmtx` for fallback/advance metrics and with glyphslot bitmap allocation/conversion (`ft_glyphslot_alloc_bitmap`, `FT_Bitmap_Convert`).
  - Sets face flags (e.g., `FT_FACE_FLAG_SBIX_OVERLAY`) and produces bitmap glyph output.
- **Risks**
  - Complex parser with many format/index variants; correctness depends on thorough bounds checks (mostly present).
  - Recursive composite glyph decoding has hard limit (`>100`) to prevent runaway recursion.
  - `sbix` supports `dupe`/`flip` indirection with max depth 4; malformed chains can still trigger failures.
  - If color not requested, BGRA is flattened to grayscale; potential visual mismatch vs expected color rendering.
- **Study notes**
  - Good map of Apple vs Microsoft bitmap ecosystems (`sbix` vs `CBDT/CBLC`/`EBDT/EBLC`).
  - Includes real-world compatibility heuristics (e.g., byte/bit aligned mismatch fallback for known fonts).

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttsbit.h`
- **Purpose**: Internal API for embedded bitmap loading and strike operations.
- **Important symbols/config**
  - Declares sbit table load/free, strike matching, strike metrics, and bitmap glyph loading.
- **Dependencies / integration role**
  - Includes `ttload.h`; forms bridge from SFNT driver to bitmap-specific implementation.
- **Risks / study notes**
  - Callers must pass consistent strike index mapping (`sbit_strike_map`) and load flags.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttsvg.c`
- **Purpose**: Parses OpenType `SVG ` table and extracts per-glyph SVG documents (optionally gzip-compressed).
- **Important symbols/config**
  - Feature gated by `FT_CONFIG_OPTION_SVG`.
  - Entry points: `tt_face_load_svg`, `tt_face_free_svg`, `tt_face_load_svg_doc`.
  - Helpers: `extract_svg_doc`, `compare_svg_doc`, `find_doc`.
  - Gzip path under `FT_CONFIG_OPTION_USE_ZLIB` using `FT_Gzip_Uncompress`; size cap via `MAX_SVG_SIZE`.
- **Dependencies / integration role**
  - Sets `FT_FACE_FLAG_SVG`, stores parsed table blob in `face->svg`.
  - Populates `FT_SVG_Document` attached to glyph slot (`glyph->other`) for downstream SVG renderer service.
- **Risks**
  - `find_doc` binary search updates use `* 4` byte stride for records after initially using 12-byte records; this is suspicious and likely a bug source in edge searches.
  - Assumes caller has initialized `glyph->other` as `FT_SVG_Document`.
  - Compressed SVG handling allocates uncompressed buffer based on gzip trailer size; guarded by cap but still memory-sensitive.
- **Study notes**
  - Clear example of “load table once, resolve glyph document lazily”.
  - Verify binary-search record stepping carefully if debugging missing-SVG glyph reports.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttsvg.h`
- **Purpose**: Internal interface for SVG table lifecycle and glyph-doc loading.
- **Important symbols/config**
  - Declares `tt_face_load_svg`, `tt_face_free_svg`, `tt_face_load_svg_doc`.
- **Dependencies / integration role**
  - Used by SFNT driver and glyph loading path when SVG color glyphs are enabled.
- **Risks / study notes**
  - Straightforward; runtime behavior controlled entirely by compile-time SVG/zlib options and caller setup.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/woff2tags.c`
- **Purpose**: Maps WOFF2 known-table indices (0..62) to 4-byte SFNT tags.
- **Important symbols/config**
  - Compiled only with `FT_CONFIG_OPTION_USE_BROTLI`.
  - Function: `woff2_known_tags(FT_Byte index)`.
- **Dependencies / integration role**
  - Used by WOFF2 decoding path to interpret compact directory entries per WOFF2 spec.
- **Risks**
  - Out-of-range indices return `0` tag; caller must validate and error out appropriately.
- **Study notes**
  - Pure lookup table; useful for quick cross-check against WOFF2 spec ordering.

---

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/woff2tags.h`
- **Purpose**: Header for WOFF2 known-tag lookup.
- **Important symbols/config**
  - Declares `woff2_known_tags` only under `FT_CONFIG_OPTION_USE_BROTLI`.
- **Dependencies / integration role**
  - Shared by WOFF2 parser internals; no runtime logic.
- **Risks / study notes**
  - Ensure build-time feature alignment (`brotli` enabled in both parser and this helper).

