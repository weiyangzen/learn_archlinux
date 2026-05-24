# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdfdrivr.h

Source group: `group-013920-8fce687f1d84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/README`
- **Purpose:** Human-oriented overview of the FreeType BDF driver: format scope (Adobe BDF 2.2), encoding behavior, anti-aliased bitmap extension, known limitations, and licensing/credits.
- **Important symbols/config:** Mentions `FT_Get_BDF_Property`, `FT_Get_BDF_Charset_ID`, and historical note that `face->charmap.encoding` is exported as none/adobe-standard logic depends on charset properties.
- **Dependencies:** Adobe BDF spec; historical X11/XFree86 BDF ecosystem; Mark Leisher/xmbdfed extensions for `SIZE` fourth field (`bpp`).
- **Integration role:** Serves as design intent and behavioral contract for users/maintainers (especially encoding and grayscale bitmap support expectations).
- **Risks:** Parts are explicitly out of date; can mislead if treated as normative over current code.
- **Study notes:** Treat this as context, then validate behavior in `bdfdrivr.c` + `bdflib.c` for current truth.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdf.c`
- **Purpose:** Single-object build aggregation unit for the BDF driver.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT` then includes `bdflib.c` and `bdfdrivr.c`.
- **Dependencies:** Relies entirely on the two implementation C files.
- **Integration role:** Used by FreeType “single” build mode to compile BDF as one translation unit.
- **Risks:** Include-order and macro coupling can hide ODR/macro side effects versus multi-object builds.
- **Study notes:** Compare behavior with `rules.mk` multi-object path if debugging build-specific issues.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdf.h`
- **Purpose:** Internal BDF parser/model API definitions (font/glyph/property structs, parser flags/constants, exported local functions).
- **Important symbols/config:** `bdf_property_t`, `bdf_bbx_t`, `bdf_glyph_t`, `bdf_font_t`; format enums `BDF_ATOM/INTEGER/CARDINAL`; loader flags `BDF_CORRECT_METRICS`, `BDF_KEEP_COMMENTS`, `BDF_KEEP_UNENCODED`; API `bdf_load_font`, `bdf_free_font`, `bdf_get_font_property`.
- **Dependencies:** FreeType internals (`ftobjs.h`, `ftstream.h`, `fthash.h`) and allocator/hash abstractions.
- **Integration role:** Contract between parser core (`bdflib.c`) and driver frontend (`bdfdrivr.c`).
- **Risks:** Many raw pointers and manual lifetime ownership boundaries; misuse easily causes leaks/UAF.
- **Study notes:** Track ownership of `name/bitmap/props/comments/hash` fields before changing parsing or cleanup.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdfdrivr.c`
- **Purpose:** FreeType driver glue for BDF: face init/done, cmap, glyph loading, size requests, and BDF service exposure.
- **Important symbols/config:** `BDF_CMapRec`, `bdf_cmap_char_index/char_next`, `BDF_Face_Init`, `BDF_Glyph_Load`, `BDF_Size_Request/Select`, service funcs `bdf_get_bdf_property` + `bdf_get_charset_id`, `bdf_driver_class`.
- **Dependencies:** FreeType core/service headers, `bdf.h`, `bdfdrivr.h`, module errors from `bdferror.h`.
- **Integration role:** Converts parsed `bdf_font_t` data into `FT_Face`/`FT_GlyphSlot` semantics and registers module/service interfaces.
- **Risks:**  
  - `face->num_glyphs` is based on `glyphs_size` (allocated) not `glyphs_used` (actual), so “extra” glyph slots may exist.  
  - Default glyph fallback (`glyph_index==0`) depends on `default_glyph` validity.  
  - Charset-to-Unicode detection is heuristic (`ISO...` string checks), potentially incomplete.
- **Study notes:** If fixing behavior, audit glyph-count semantics and charmap creation first; those affect API-visible behavior.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdfdrivr.h`
- **Purpose:** Driver-private face/cmap data model declarations.
- **Important symbols/config:** `BDF_encoding_el` (encoding→glyph), `BDF_FaceRec` (adds charset strings, parsed font pointer, encoding table, default glyph), `bdf_driver_class` export.
- **Dependencies:** `ftdrv.h` and parser types from `bdf.h`.
- **Integration role:** Shared structural contract for `bdfdrivr.c` and driver registration/build.
- **Risks:** Struct layout is tightly coupled to driver code; changes require synchronized updates across face init/load/done paths.
- **Study notes:** Keep `en_table` sorted assumptions aligned with parser’s glyph sorting.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdferror.h`
- **Purpose:** Defines BDF module-scoped FreeType error namespace mapping.
- **Important symbols/config:** `FT_ERR_PREFIX BDF_Err_`, `FT_ERR_BASE FT_Mod_Err_BDF`, includes `fterrors.h`.
- **Dependencies:** FreeType global module-error infrastructure (`ftmoderr.h`/`fterrors.h`).
- **Integration role:** Enables `FT_THROW(...)` in parser/driver to emit BDF-specific error codes.
- **Risks:** Macro-based error wiring is fragile to include-order mistakes.
- **Study notes:** Useful when tracing returned errors from `bdf_load_font` and `BDF_Face_Init`.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/bdflib.c`
- **Purpose:** Core BDF parser and font object lifecycle manager.
- **Important symbols/config:**  
  - Built-in property table `bdf_properties_` and hash-based property lookup/creation.  
  - Stateful line-parser callbacks: `bdf_parse_start_`, `bdf_parse_properties_`, `bdf_parse_glyphs_`, `bdf_parse_bitmap_`, `bdf_parse_end_`.  
  - Numeric converters `bdf_atoul_/atol_/atous_/atos_`; glyph sorter `by_encoding`; public API `bdf_load_font`, `bdf_free_font`, `bdf_get_font_property`.
- **Dependencies:** FreeType memory/stream/debug/hash utilities; `bdf.h`/`bdferror.h`.
- **Integration role:** Produces populated `bdf_font_t` consumed by `bdfdrivr.c`; enforces format validation and optional metric correction.
- **Risks:**  
  - Parser assumes ASCII-like byte classes (`a2i`, bit tables); locale/encoding portability is limited.  
  - Complex state machine + manual allocation paths are error-prone.  
  - Entire font glyph dataset is retained in memory (no incremental load).
- **Study notes:** For correctness work, focus on state-flag transitions and cleanup on error exits; for performance work, focus on memory model and potential lazy glyph parsing.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/module.mk`
- **Purpose:** Registers BDF driver in FreeType’s module list generation.
- **Important symbols/config:** `FTMODULE_H_COMMANDS += BDF_DRIVER`; macro emits `bdf_driver_class` entry and descriptor string.
- **Dependencies:** Build-system macros like `OPEN_DRIVER`, `ECHO_DRIVER`.
- **Integration role:** Makes the BDF driver discoverable/compiled into module registry.
- **Risks:** Misregistration here silently removes runtime driver availability.
- **Study notes:** Check this file first when driver compiles but is not loadable.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/bdf/rules.mk`
- **Purpose:** Build rules for compiling/linking BDF driver in single and multi-object modes.
- **Important symbols/config:** `BDF_DIR`, `BDF_COMPILE`, `BDF_DRV_SRC`, `BDF_DRV_H`, `BDF_DRV_OBJ_M`, `BDF_DRV_OBJ_S`, `BDF_DRV_SRC_S`, and append to `DRV_OBJS_S/M`.
- **Dependencies:** Top-level FreeType make vars (`SRC_DIR`, `OBJ_DIR`, `FT_CFLAGS`, etc.).
- **Integration role:** Defines compilation units and dependency graph used by the FreeType build.
- **Risks:** Divergence between single-object (`bdf.c`) and multi-object (`bdflib.c` + `bdfdrivr.c`) builds can create mode-specific bugs.
- **Study notes:** Repro build issues in both modes to catch aggregation-vs-separate-compilation differences.

