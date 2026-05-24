# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffgload.h

Source group: `group-013923-d79ee3fb3c10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cff.c`
- **Purpose:** Single-object build aggregation unit for the CFF driver.
- **Important symbols/config:** `FT_MAKE_OPTION_SINGLE_OBJECT`; directly includes `cffcmap.c`, `cffdrivr.c`, `cffgload.c`, `cffparse.c`, `cffload.c`, `cffobjs.c`.
- **Dependencies:** Build-time inclusion model; no runtime logic.
- **Integration role:** Produces one compiled CFF object when FreeType is built in “single object” mode.
- **Risks / study notes:** Inclusion order matters; symbol collisions or macro side effects are easier to introduce in this pattern.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffcmap.c`
- **Purpose:** Implements CFF cmap classes for standard/expert encodings and synthetic Unicode mapping.
- **Important symbols/config:** `cff_cmap_encoding_*`, `cff_cmap_unicode_*`, `cff_sid_to_glyph_name`, `cff_cmap_encoding_class_rec`, `cff_cmap_unicode_class_rec`.
- **Dependencies:** `TT_Face->extra.data` as `CFF_Font`; `FT_Service_PsCMaps` (`unicodes_init`, `unicodes_char_index`, `unicodes_char_next`); charset SID tables.
- **Integration role:** Supplies charmap behavior used by `cff_face_init` when building/adding CFF charmaps.
- **Risks:** Unicode synthesis unavailable for CID-keyed fonts or missing `psnames` service; encoding cmap only covers 0..255 byte codes.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffcmap.h`
- **Purpose:** Public internal declarations for CFF cmap structs/classes.
- **Important symbols/config:** `CFF_CMapStdRec` (`FT_CMapRec` + `gids[<=256]`), class declarations for encoding/unicode cmaps.
- **Dependencies:** `cffotypes.h` type system and FT cmap class macros.
- **Integration role:** Shared contract between cmap implementation and driver/face initialization code.
- **Risks / study notes:** Tiny header but core ABI glue for class registration.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffdrivr.c`
- **Purpose:** Main CFF driver interface implementation and FreeType service exposure.
- **Important symbols/config:** `cff_get_kerning`, `cff_glyph_load`, `cff_get_advances`, glyph dict/PS info/PS name/TT cmap/CID/property services, optional GX var + metrics variation services, `cff_get_interface`, `FT_DEFINE_DRIVER(cff_driver_class)`.
- **Dependencies:** Heavy use of SFNT services (`get_metrics`, `get_kerning`, `load_*`), psnames, module service lookup, `cff_slot_load`.
- **Integration role:** Binds CFF logic into FreeType’s driver API and cross-module service discovery.
- **Risks:** Many compile-time feature gates (`TT_CONFIG_OPTION_GX_VAR_SUPPORT`, `TT_CONFIG_OPTION_GPOS_KERNING`, embedded bitmaps); behavior changes if supporting modules/services are absent.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffdrivr.h`
- **Purpose:** Driver interface declaration header.
- **Important symbols/config:** `FT_DECLARE_DRIVER( cff_driver_class )`.
- **Dependencies:** `ftdrv.h`.
- **Integration role:** Lets core module registry reference CFF driver class.
- **Risks / study notes:** Minimal; mostly linkage contract.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cfferrs.h`
- **Purpose:** CFF-scoped error namespace definition.
- **Important symbols/config:** `FT_ERR_PREFIX CFF_Err_`, `FT_ERR_BASE FT_Mod_Err_CFF`, inclusion of `fterrors.h`.
- **Dependencies:** FreeType error macro framework.
- **Integration role:** Ensures all `FT_THROW(...)` in CFF code map to module-specific codes.
- **Risks / study notes:** Macro ordering (`FTERRORS_H_` undef) is intentional and sensitive.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffgload.c`
- **Purpose:** Glyph loading pipeline for CFF/CFF2 outlines, bitmaps, and SVG glyphs.
- **Important symbols/config:** `cff_get_glyph_data`, `cff_free_glyph_data`, `cff_slot_load`; feature gates for incremental fonts, embedded bitmaps, OT-SVG, GX var.
- **Dependencies:** CFF decoder funcs from `psaux`, SFNT metrics/bitmap/SVG loaders, charset CID↔GID mapping, outline transform helpers.
- **Integration role:** Core per-glyph execution path used by `cff_glyph_load`.
- **Risks:** Complex load-flag interactions; fallback path on `Glyph_Too_Big` switches to unhinted + forced scaling; metric synthesis varies by available tables and may diverge from explicit font data.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffgload.h`
- **Purpose:** Declarations for glyph data access and slot loading.
- **Important symbols/config:** Prototypes for `cff_get_glyph_data`, `cff_free_glyph_data`, `cff_slot_load`.
- **Dependencies:** CFF/TT face and slot types.
- **Integration role:** Interface between driver layer and glyph loader implementation.
- **Risks / study notes:** Publicly exposes key low-level entry points used across CFF module internals.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffload.c`
- **Purpose:** Parses/loads CFF/CFF2 structures: INDEXes, charsets, encodings, FDSelect, dicts, variation store, subfonts, and full font object.
- **Important symbols/config:** `cff_index_*`, `cff_charset_*`, `cff_encoding_load`, `cff_load_private_dict`, `cff_subfont_load`, `cff_font_load`, `cff_font_done`, blend helpers (`cff_blend_*`), predefined Adobe charset/encoding tables.
- **Dependencies:** FT stream/frame APIs, parser (`cff_parser_run`), psaux random helper, variation/MM structures, SFNT context via caller.
- **Integration role:** Main loader backing `cff_face_init`; constructs the in-memory model consumed by glyph loading and services.
- **Risks:** High parser complexity and malformed-font surface area (offsets/ranges/counts); many recovery paths and sanitizers reduce but don’t eliminate edge-case behavior differences.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffload.h`
- **Purpose:** Internal API surface for CFF loader/parser/glyph code.
- **Important symbols/config:** Exports index access, SID lookup, charset CID mapping, font load/done, private dict load, FDSelect query, blend vector lifecycle.
- **Dependencies:** `cfftypes.h`, `cffparse.h`, `cffotypes.h`.
- **Integration role:** Shared header connecting `cffload`, `cffparse`, `cffgload`, `cffdrivr`, `cffobjs`.
- **Risks / study notes:** Central dependency hub; signature changes ripple across most CFF source files.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffobjs.c`
- **Purpose:** Lifecycle/object manager for CFF face/size/slot/driver init and teardown.
- **Important symbols/config:** `cff_face_init/done`, `cff_size_init/done/request/select`, `cff_slot_init/done`, `cff_driver_init/done`; name cleanup helpers (`remove_subset_prefix`, `remove_style`).
- **Dependencies:** SFNT init/load helpers, CFF loader (`cff_font_load`), cmap classes, PS hinter globals, psaux/psnames/cffload services.
- **Integration role:** Entry point from FreeType core into CFF module object graph creation and configuration.
- **Risks:** Multiple mode paths (pure CFF vs SFNT/CFF vs CFF2) are intricate; charmap synthesis and flag derivation depend on service/module availability and table presence.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffobjs.h`
- **Purpose:** Declarations for object lifecycle hooks used by the driver class.
- **Important symbols/config:** Face/size/slot init/done/request/select and driver init/done prototypes.
- **Dependencies:** FreeType core types.
- **Integration role:** Contract consumed by `FT_DEFINE_DRIVER` in `cffdrivr.c`.
- **Risks / study notes:** Stable interface layer; compile-time bitmap-select hook is conditional.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffparse.c`
- **Purpose:** Generic DICT/token parser for CFF/CFF2 top/private/font dict data.
- **Important symbols/config:** Numeric parsers (`cff_parse_integer`, `cff_parse_real`, `cff_parse_num`, `cff_parse_fixed*`), operator handlers (`cff_parse_font_matrix`, `cff_parse_private_dict`, `cff_parse_blend`, `cff_parse_vsindex`, `cff_parse_maxstack`), dispatch table from `cfftoken.h`, `cff_parser_run`.
- **Dependencies:** `cffload` blend/vector helpers, FT tracing/error macros, optional old-engine Type2 handling.
- **Integration role:** Low-level parser used by loader to populate `CFF_FontRecDict` and `CFF_Private` structures.
- **Risks:** Numeric overflow/underflow handling is careful but complex; malformed operator streams lead to generic `Invalid_Argument`/format errors.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cffparse.h`
- **Purpose:** Parser constants, structures, and APIs.
- **Important symbols/config:** stack constants (`CFF_MAX_STACK_DEPTH`, `CFF2_MAX_STACK`, `CFF2_DEFAULT_STACK`), object code tags (`CFF_CODE_*`), `CFF_ParserRec`, field-kind enum and handler struct.
- **Dependencies:** core CFF and FT object types.
- **Integration role:** Defines parser contract used by loader and token table.
- **Risks / study notes:** CFF2 default=max stack intentionally disables practical impact of `maxstack`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/cfftoken.h`
- **Purpose:** Declarative opcode-to-field mapping for CFF/CFF2 parser dispatch.
- **Important symbols/config:** `CFF_FIELD_*` entries for Top DICT, Private DICT, CFF2 Top/Font/Private DICT; callback entries for special handlers (`font_matrix`, `private_dict`, `cid_ros`, `vsindex`, `blend`, `maxstack`).
- **Dependencies:** Macro contract with `cffparse.c` (`CFF_FIELD`, `CFFCODE`, `FT_STRUCTURE`).
- **Integration role:** Acts as parser schema source; included to build `cff_field_handlers`.
- **Risks:** Parser correctness depends directly on this mapping; opcode mistakes silently corrupt parsed state.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/module.mk`
- **Purpose:** Registers CFF driver in FreeType module generation.
- **Important symbols/config:** `FTMODULE_H_COMMANDS += CFF_DRIVER`, macro emitting `cff_driver_class` and description.
- **Dependencies:** FreeType build system macros (`OPEN_DRIVER`, `ECHO_DRIVER*`).
- **Integration role:** Ensures CFF driver appears in generated module list.
- **Risks / study notes:** Build-time registration only; mismatched class symbol would break module discovery.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/cff/rules.mk`
- **Purpose:** Build rules for compiling CFF sources in single-object or multi-object mode.
- **Important symbols/config:** `CFF_DRV_SRC`, `CFF_DRV_H`, `CFF_DRV_OBJ_M`, `CFF_DRV_OBJ_S`, `CFF_DRV_SRC_S`, and compile recipes.
- **Dependencies:** Make variables from FreeType build system (`SRC_DIR`, `OBJ_DIR`, flags/macros).
- **Integration role:** Adds CFF objects to global driver object lists (`DRV_OBJS_S`, `DRV_OBJS_M`).
- **Risks:** Source/header list drift can cause stale rebuild behavior or missing objects; single-object path depends on `cff.c` include aggregation correctness.

