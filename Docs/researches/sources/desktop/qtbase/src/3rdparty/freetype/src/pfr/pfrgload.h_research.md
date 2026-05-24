# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrgload.h

Source group: `group-013934-2513a9292f2e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/module.mk`
- Purpose: Registers the PFR driver in FreeType’s module-generation step.
- Important symbols/configuration: `FTMODULE_H_COMMANDS += PFR_DRIVER`; `PFR_DRIVER` macro emits `pfr_driver_class` registration and human-readable description (`*.pfr`).
- Dependencies: Build system macros like `OPEN_DRIVER`, `ECHO_DRIVER`, `CLOSE_DRIVER`.
- Integration role: Ensures the generated module table knows about the PFR backend.
- Risks/study notes: If macro wiring changes upstream, PFR may silently disappear from module registry even if sources compile.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfr.c`
- Purpose: Single-object amalgamation unit for the PFR driver.
- Important symbols/configuration: `FT_MAKE_OPTION_SINGLE_OBJECT`; includes all implementation `.c` files.
- Dependencies: `pfrcmap.c`, `pfrdrivr.c`, `pfrgload.c`, `pfrload.c`, `pfrobjs.c`, `pfrsbit.c`.
- Integration role: Used by “single build” mode to compile PFR as one object.
- Risks/study notes: Inclusion order can matter for static symbols/macros; keep consistent with upstream.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrcmap.c`
- Purpose: Implements Unicode charmap lookup for PFR faces.
- Important symbols/configuration: `pfr_cmap_init`, `pfr_cmap_done`, `pfr_cmap_char_index`, `pfr_cmap_char_next`, `pfr_cmap_class_rec`.
- Dependencies: `PFR_Face`/`PFR_Char` data from `pfrobjs.h`/`pfrtypes.h`; FreeType cmap callback ABI.
- Integration role: Bridges `FT_Get_Char_Index`/iteration APIs to `phy_font.chars`.
- Risks/study notes: Assumes sorted `char_code` table; init validates strict monotonicity and returns `Invalid_Table` if malformed.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrcmap.h`
- Purpose: Declares PFR cmap record/class.
- Important symbols/configuration: `PFR_CMapRec` with `num_chars` and `chars`; `pfr_cmap_class_rec`.
- Dependencies: `ftobjs.h`, `pfrtypes.h`.
- Integration role: Shared contract between cmap implementation and face setup (`FT_CMap_New` call site).
- Risks/study notes: Lifetime of `chars` pointer is tied to loaded physical font data.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrdrivr.c`
- Purpose: Driver-facing API glue and service exposure.
- Important symbols/configuration: `pfr_get_kerning`, `pfr_get_advance`, `pfr_get_metrics`; `pfr_metrics_service_rec`; `pfr_services`; `pfr_driver_class`.
- Dependencies: FreeType service IDs (`svpfr`, `svfntfmt`), object methods from `pfrobjs`.
- Integration role: Defines module metadata and callbacks used by core FreeType driver dispatch.
- Risks/study notes: Kerning conversion rescales from metrics to outline resolution; mismatch handling is easy regression area.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrdrivr.h`
- Purpose: Public internal declaration of the PFR driver class record.
- Important symbols/configuration: `FT_EXPORT_VAR( const FT_Driver_ClassRec ) pfr_driver_class`.
- Dependencies: `ftdrv.h`.
- Integration role: Referenced by module registration/build glue.
- Risks/study notes: Signature must match FreeType driver ABI exactly.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrerror.h`
- Purpose: Namespaces FreeType error codes for the PFR module.
- Important symbols/configuration: `FT_ERR_PREFIX PFR_Err_`; `FT_ERR_BASE FT_Mod_Err_PFR`; includes `fterrors.h`.
- Dependencies: FreeType error framework (`ftmoderr.h`/`fterrors.h`).
- Integration role: Lets PFR code use `FT_THROW(...)` with module-specific domain.
- Risks/study notes: Preprocessor-based pattern is fragile if include-order assumptions break.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrgload.c`
- Purpose: Parses and builds outline glyphs from PFR glyph program strings (simple and compound).
- Important symbols/configuration: glyph builder helpers (`pfr_glyph_move_to/line_to/curve_to`), loaders (`pfr_glyph_load_simple`, `pfr_glyph_load_compound`, recursive `pfr_glyph_load_rec`), public `pfr_glyph_load`.
- Dependencies: `FT_GlyphLoader`, parsing macros from `pfrload.h`, PFR flags from `pfrtypes.h`, stream/frame APIs.
- Integration role: Core outline path generation used by `pfr_slot_load`.
- Risks/study notes: Recursive compound loading is capped (`max_subs <= 64`) to limit malformed-font recursion; many `Invalid_Table` exits indicate hardened parsing path.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrgload.h`
- Purpose: Declares glyph loader lifecycle and load entry points.
- Important symbols/configuration: `pfr_glyph_init`, `pfr_glyph_done`, `pfr_glyph_load`.
- Dependencies: `pfrtypes.h`, FreeType stream/glyph loader types.
- Integration role: API consumed by slot object methods.
- Risks/study notes: Caller must ensure loader/stream validity and cleanup symmetry.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrload.c`
- Purpose: Parses PFR file structure: header, logical font, physical font, extra items, names, kerning metadata.
- Important symbols/configuration: `pfr_header_load/check`, `pfr_log_font_count/load`, `pfr_phy_font_load/done`, `pfr_extra_items_parse/skip`, extra item parsers (bitmap info/font id/stem snaps/kerning pairs).
- Dependencies: `pfrload.h` parsing macros, stream/frame IO, structures in `pfrtypes.h`.
- Integration role: Supplies validated font metadata/tables for face init, cmap, kerning, outlines, and bitmap strike loading.
- Risks/study notes: Extensive bounds checks and heuristic parsing of undocumented aux fields; malformed data handling is central and should be fuzz-tested.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrload.h`
- Purpose: Loader declarations plus low-level parsing macros.
- Important symbols/configuration: `PFR_CHECK_SIZE`, optional `PFR_CHECK` behavior gated by `PFR_CONFIG_NO_CHECKS`; `PFR_NEXT_*` readers; `PFR_ExtraItemRec`.
- Dependencies: `pfrobjs.h`, `ftstream.h`.
- Integration role: Shared parsing contract across `pfrload.c`, `pfrgload.c`, `pfrsbit.c`.
- Risks/study notes: Macro-heavy API depends on local variable names (`p`, `limit`), so refactors can break parsing subtly.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrobjs.c`
- Purpose: Implements face/slot object lifecycle, glyph load path orchestration, and kerning lookup.
- Important symbols/configuration: `pfr_face_init/done`, `pfr_slot_init/done/load`, `pfr_face_get_kerning`.
- Dependencies: Loader modules (`pfrload`, `pfrgload`, `pfrsbit`, `pfrcmap`), FreeType outline/calc/name-id APIs.
- Integration role: Central runtime bridge between parsed PFR data and FreeType face/slot interfaces.
- Risks/study notes: Uses glyph-index offset convention (`.notdef` at index 0); kerning search uses custom binary probing over packed table entries.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrobjs.h`
- Purpose: Declares PFR face/size/slot structures and object method prototypes.
- Important symbols/configuration: `PFR_FaceRec`, `PFR_SizeRec`, `PFR_SlotRec`; init/load/done and kerning APIs.
- Dependencies: `pfrtypes.h`, FreeType core object types.
- Integration role: Internal type backbone connecting driver class callbacks to implementation.
- Risks/study notes: Struct layout must stay compatible with FreeType expectations for embedded `FT_*Rec` roots.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrsbit.c`
- Purpose: Loads and decodes embedded bitmap glyphs for PFR strikes.
- Important symbols/configuration: bitwriter helpers, decoders (`packed`, `RLE1`, `RLE2`), `pfr_lookup_bitmap_data`, `pfr_load_bitmap_metrics`, `pfr_slot_load_bitmap`.
- Dependencies: Strike/bitmap metadata from `PFR_PhyFont`, stream/frame IO, load macros from `pfrload.h`.
- Integration role: Optional bitmap path used before outline loading in `pfr_slot_load`.
- Risks/study notes: Validates sorted bitmap records and dimension-vs-encoded-size constraints to defend against corrupt tables.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrsbit.h`
- Purpose: Declares bitmap slot loader entry point.
- Important symbols/configuration: `pfr_slot_load_bitmap`.
- Dependencies: `pfrobjs.h`.
- Integration role: Called by slot loader to serve size-matched strikes.
- Risks/study notes: Caller controls `metrics_only`, affecting allocation and decode path.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/pfrtypes.h`
- Purpose: Defines all core PFR on-disk/in-memory data structures and flag constants.
- Important symbols/configuration: `PFR_HeaderRec`, `PFR_LogFontRec`, `PFR_PhyFontRec`, `PFR_CharRec`, `PFR_StrikeRec`, `PFR_GlyphRec`, kerning/bitmap/glyph flag macros.
- Dependencies: FreeType core types (`ftobjs.h`).
- Integration role: Shared schema used by every PFR compilation unit.
- Risks/study notes: Many bitflag combinations drive parser layout decisions; incorrect flag interpretation causes cascading mis-parse.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/pfr/rules.mk`
- Purpose: Build rules for compiling the PFR driver in multi-object and single-object modes.
- Important symbols/configuration: `PFR_DIR`, `PFR_COMPILE`, `PFR_DRV_SRC`, `PFR_DRV_OBJ_M`, `PFR_DRV_OBJ_S`, `PFR_DRV_SRC_S`; appends to `DRV_OBJS_S/M`.
- Dependencies: FreeType make variables (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags).
- Integration role: Ensures PFR sources/headers are built and linked into FreeType library targets.
- Risks/study notes: Source/header list drift can cause stale builds or missing dependencies; single-object mode depends on `pfr.c` include aggregation.

