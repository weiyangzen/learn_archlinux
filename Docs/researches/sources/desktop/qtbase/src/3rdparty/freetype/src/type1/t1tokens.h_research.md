# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1tokens.h

Source group: `group-013952-d3a592cd1e62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/module.mk`
- **Purpose:** Registers the Type 1 driver with FreeType’s module-generation machinery.
- **Important symbols/config:**
  - `FTMODULE_H_COMMANDS += TYPE1_DRIVER`
  - `TYPE1_DRIVER` macro emits `t1_driver_class` registration and human-readable driver description (`type1`, `.pfa/.pfb`).
- **Dependencies:** Relies on build macros like `OPEN_DRIVER`, `CLOSE_DRIVER`, `ECHO_DRIVER*` provided by top-level FreeType make system.
- **Integration role:** Ensures Type 1 appears in generated module lists so runtime can resolve `"type1"` driver class.
- **Risks:** If macro wiring breaks, driver compiles but won’t be discoverable/registered.
- **Study notes:** This file is declarative glue; no parsing/render logic.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/rules.mk`
- **Purpose:** Defines Type 1 driver build rules, sources, and object aggregation for single/multi-object FreeType builds.
- **Important symbols/config:**
  - `T1_DRV_SRC` (`t1parse.c`, `t1load.c`, `t1driver.c`, `t1afm.c`, `t1gload.c`, `t1objs.c`)
  - `T1_DRV_OBJ_M`, `T1_DRV_OBJ_S`, `T1_DRV_SRC_S=type1.c`
  - Appends to `DRV_OBJS_S` and `DRV_OBJS_M`.
- **Dependencies:** Uses core build vars (`SRC_DIR`, `OBJ_DIR`, `FT_CFLAGS`, `FREETYPE_H`, etc.).
- **Integration role:** Controls how Type 1 is compiled and linked into libfreetype.
- **Risks:** Header dependency breadth (`$(T1_DRV_H)`) can trigger frequent rebuilds; single-object mode includes all sources via aggregator file.
- **Study notes:** Useful to trace why `type1.c` exists (single-object compile path).

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1afm.c`
- **Purpose:** Implements AFM/PFM metrics attachment for Type 1 faces (kerning pairs, bbox/ascender/descender overrides, track kerning).
- **Important symbols/config:**
  - Guard: `#ifndef T1_CONFIG_OPTION_NO_AFM`
  - Entry points: `T1_Read_Metrics`, `T1_Done_Metrics`, `T1_Get_Kerning`, `T1_Get_Track_Kerning`
  - Helpers: `T1_Read_PFM`, `compare_kern_pairs`, `t1_get_index`, `KERN_INDEX`.
- **Dependencies:**
  - `PSAux_Service` AFM parser callbacks
  - `FT_Stream` frame APIs and `FT_Get_Char_Index`
  - `AFM_FontInfo` data model from internal Type1/PS headers.
- **Integration role:** Called by driver attach-file hook; sets `FT_FACE_FLAG_KERNING` and stores `face->afm_data` for runtime kerning lookups.
- **Risks:**
  - PFM parsing depends on fixed offsets; malformed files can fail with `Unknown_File_Format`.
  - Kerning lookup assumes sorted pair table; correctness relies on `ft_qsort`.
  - Track kerning loop does not `break` on match (last matching degree wins).
- **Study notes:** AFM attach modifies face metrics post-load; this is a secondary path, not core outline parsing.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1afm.h`
- **Purpose:** Declares Type 1 AFM interfaces used by driver/object code.
- **Important symbols/config:** Prototypes for `T1_Read_Metrics`, `T1_Done_Metrics`, `T1_Get_Kerning`, `T1_Get_Track_Kerning`.
- **Dependencies:** Includes `t1objs.h` and internal `t1types.h` (`AFM_FontInfo` etc.).
- **Integration role:** Shared contract between `t1afm.c` and `t1driver.c`/`t1objs.c`.
- **Risks:** Feature is compile-time optional (`T1_CONFIG_OPTION_NO_AFM` in callers).
- **Study notes:** No conditional compilation here; callers gate usage.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1driver.c`
- **Purpose:** Defines Type 1 driver services and `FT_Driver_ClassRec` entrypoints.
- **Important symbols/config:**
  - Service providers: glyph dict, PostScript name/info, kerning service, properties, multi-master.
  - `Get_Interface()` service lookup via `ft_service_list_lookup`.
  - Driver class: `t1_driver_class` sets init/done/load hooks and kerning/attach handlers.
  - Guards: `T1_CONFIG_OPTION_NO_AFM`, `T1_CONFIG_OPTION_NO_MM_SUPPORT`.
- **Dependencies:**
  - Core modules (`t1objs`, `t1gload`, `t1load`)
  - Internal services (`sv*` headers), hash lookup (`ft_hash_num_lookup`), PS property helpers.
- **Integration role:** Central runtime interface exposed to FreeType core (`FT_Face_InitFunc`, glyph load, advances, kerning, MM APIs).
- **Risks:**
  - Large `t1_ps_get_font_value` switch is error-prone for bounds/type handling.
  - Subr retrieval path depends on optional `subrs_hash` mapping consistency.
- **Study notes:** Best single file to map external FreeType API calls to Type1 internal implementations.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1driver.h`
- **Purpose:** Exports `t1_driver_class` declaration.
- **Important symbols/config:** `FT_EXPORT_VAR( const FT_Driver_ClassRec ) t1_driver_class;`
- **Dependencies:** `freetype/internal/ftdrv.h`
- **Integration role:** Included by module registration and build aggregation.
- **Risks:** Minimal; ABI-facing declaration must match definition in `t1driver.c`.
- **Study notes:** Small but essential link point for module registration.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1errors.h`
- **Purpose:** Defines Type 1 module-scoped error namespace by rebasing generic FreeType errors.
- **Important symbols/config:**
  - `FT_ERR_PREFIX  T1_Err_`
  - `FT_ERR_BASE    FT_Mod_Err_Type1`
  - Includes `<freetype/fterrors.h>` after prefix/base setup.
- **Dependencies:** FreeType error macro framework (`ftmoderr.h`, `fterrors.h`).
- **Integration role:** Gives consistent module-specific error codes used across Type1 sources.
- **Risks:** Macro-order sensitivity; incorrect include order would corrupt error mappings.
- **Study notes:** Pattern reused across other FreeType modules.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1gload.c`
- **Purpose:** Implements glyph parsing/loading, advance extraction, and max-advance scan for Type 1 charstrings.
- **Important symbols/config:**
  - `T1_Parse_Glyph_And_Get_Char_String` core parse path (incremental + normal fonts).
  - Public loaders: `T1_Parse_Glyph`, `T1_Load_Glyph`, `T1_Get_Advances`, `T1_Compute_Max_Advance`.
  - Uses `force_scaling` retry path when hinted parse returns `Glyph_Too_Big`.
  - Optional old engine path: `T1_CONFIG_OPTION_OLD_ENGINE`.
- **Dependencies:**
  - `PSAux_Service` decoder APIs, CFF subfont bridge, outline APIs, incremental font callbacks.
- **Integration role:** Main runtime glyph pipeline called from driver class `load_glyph` and `get_advances`.
- **Risks:**
  - Complex control flow around incremental data ownership; potential leak/UAF if callbacks misbehave.
  - `T1_Get_Advances` doesn’t finalize decoder (`done`) before return (possible resource lifetime concern depending on decoder impl).
  - Scaling/hinting branches can diverge in metric behavior.
- **Study notes:** High-value file for rendering correctness/performance issues.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1gload.h`
- **Purpose:** Declares Type 1 glyph loading/advance APIs.
- **Important symbols/config:** `T1_Compute_Max_Advance`, `T1_Get_Advances`, `T1_Load_Glyph`.
- **Dependencies:** `t1objs.h`
- **Integration role:** Shared interface between face init/driver and glyph loader implementation.
- **Risks:** None direct; API contract stability matters.
- **Study notes:** Matches hooks wired in `t1driver.c` and `t1objs.c`.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1load.c`
- **Purpose:** Parses Type 1 dictionaries and tables; builds font structures (encoding, subrs, charstrings, MM blend data) during face open.
- **Important symbols/config:**
  - Entry: `T1_Open_Face`.
  - Dictionary scanning: `parse_dict`, `t1_load_keyword`, keyword table `t1_keywords` (+ `t1tokens.h`).
  - Special parsers: `parse_encoding`, `parse_subrs`, `parse_charstrings`, `t1_parse_font_matrix`.
  - MM APIs: `T1_Get_MM_Var`, `T1_Set_MM_Design`, `T1_Set_MM_Blend`, `T1_*WeightVector`, `T1_Done_Blend` (guarded by `!T1_CONFIG_OPTION_NO_MM_SUPPORT`).
- **Dependencies:**
  - `T1_Parser` helpers from `t1parse.c`
  - `PSAux_Service` (`ps_table_funcs`, decrypt/parser utilities)
  - Hash map for subsetted subrs (`ft_hash_num_*`).
- **Integration role:** Core load-time constructor logic called by `T1_Face_Init`; populates `T1_FontRec` and optional MM state.
- **Risks:**
  - Heuristic parsing for malformed fonts is intentionally permissive; can hide data issues.
  - Many manual bounds/format checks; malformed input surface is broad.
  - MM support has many validity gates and fallback disabling; feature behavior depends on parsed consistency.
- **Study notes:** This is the largest logic hub; start here for load failures, encoding mismatches, or MM issues.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1load.h`
- **Purpose:** Declares loader state (`T1_LoaderRec`) and public Type1 load/MM APIs.
- **Important symbols/config:**
  - `T1_LoaderRec` fields for parser, encoding/charstring/subr tables, `subrs_hash`, keyword-state flags.
  - Flags: `T1_PRIVATE`, `T1_FONTDIR_AFTER_PRIVATE`.
  - Prototypes for `T1_Open_Face` and MM methods.
- **Dependencies:** `ftstream`, `psaux`, `ftmm`, `t1parse`.
- **Integration role:** Shared struct and API contract for loader and consumers.
- **Risks:** Loader struct is mutable/shared across parse stages; misuse can desync table ownership.
- **Study notes:** Ownership transfer of table blocks in `T1_Open_Face` is key to memory lifecycle.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1objs.c`
- **Purpose:** Implements Type1 object lifecycle for size/slot/face/driver and charmap setup.
- **Important symbols/config:**
  - Size hooks: `T1_Size_Init`, `T1_Size_Done`, `T1_Size_Request`.
  - Slot hooks: `T1_GlyphSlot_Init`, `T1_GlyphSlot_Done`.
  - Face hooks: `T1_Face_Init`, `T1_Face_Done`.
  - Driver hooks: `T1_Driver_Init`, `T1_Driver_Done`.
- **Dependencies:**
  - Loader/glyph modules (`t1load`, `t1gload`)
  - PS services: `psaux`, `pshinter`, PostScript cmap service.
- **Integration role:** Bridges FreeType core object model to Type1 internals; computes face flags/metrics/charmaps.
- **Risks:**
  - Style-name extraction is heuristic and may misclassify unusual naming.
  - Cleanup must match ownership from loader/MM/AFM paths.
  - `T1_Compute_Max_Advance` errors are intentionally swallowed (fallback behavior).
- **Study notes:** Good place to understand exposed face metadata and how root `FT_Face` fields are derived.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1objs.h`
- **Purpose:** Declares Type1-specific object types and lifecycle functions.
- **Important symbols/config:**
  - Types: `T1_SizeRec`, `T1_GlyphSlotRec` (hint/scaled flags, scales, point limits).
  - Prototypes for face/size/slot/driver init/done and size request.
- **Dependencies:** FreeType core object headers + internal `t1types`.
- **Integration role:** Shared header across Type1 implementation files.
- **Risks:** Struct layout must stay in sync with implementation assumptions.
- **Study notes:** Minimal behavioral logic; primarily type/interface surface.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1parse.c`
- **Purpose:** Low-level Type1 parser setup: validates format, loads base/private dictionaries, handles PFA/PFB extraction and eexec decryption.
- **Important symbols/config:**
  - `T1_New_Parser`, `T1_Get_Private_Dict`, `T1_Finalize_Parser`.
  - Helpers: `read_pfb_tag`, `check_type1_format`.
  - Tracks modes: `in_pfb`, `in_memory`, `single_block`.
- **Dependencies:**
  - Stream/frame APIs
  - `PSAux_Service` parser funcs (`to_bytes`, decrypt, parser init/done).
- **Integration role:** Provides parsed dictionary buffers to `t1load.c`.
- **Risks:**
  - PFA private-dict discovery around `eexec` is heuristic-sensitive.
  - Decrypt/hex decode path must be exact; malformed inputs can produce ambiguous failures.
- **Study notes:** Distinguishes transport/container parsing from semantic token parsing (`t1load.c`).

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1parse.h`
- **Purpose:** Declares `T1_ParserRec` and parser/table helper macros.
- **Important symbols/config:**
  - `T1_ParserRec` fields (`base_dict`, `private_dict`, flags).
  - Macro wrappers for parser ops (`T1_Skip_Spaces`, `T1_ToFixedArray`, `T1_Load_Field`, etc.).
  - API: `T1_New_Parser`, `T1_Get_Private_Dict`, `T1_Finalize_Parser`.
- **Dependencies:** internal `t1types`, `ftstream`.
- **Integration role:** Shared abstraction layer used heavily by `t1load.c`.
- **Risks:** Macro indirection can obscure callsites during debugging.
- **Study notes:** Understanding these macros makes `t1load.c` much easier to follow.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/t1tokens.h`
- **Purpose:** Declarative keyword-to-structure mapping for Type1 dictionary fields (consumed by `t1load.c`).
- **Important symbols/config:**
  - Repeated `FT_STRUCTURE`/`T1CODE` rebinding blocks.
  - Field macros: `T1_FIELD_STRING`, `T1_FIELD_NUM`, `T1_FIELD_FIXED`, `T1_FIELD_NUM_TABLE`, etc.
  - Includes MM-specific fields when MM support enabled (`NDV`, `CDV`, `DesignVector`).
- **Dependencies:** Parser field macro framework defined in loader/tokenizer machinery.
- **Integration role:** Drives generic keyword parsing callbacks and table loading without handwritten switch logic.
- **Risks:** Macro-heavy declarative format is brittle to typo/mismatch in field metadata.
- **Study notes:** Treat as schema: it defines what dictionary keys are recognized and where they land.

---

### FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/type1/type1.c`
- **Purpose:** Single-object build aggregator for Type1 module.
- **Important symbols/config:**
  - `#define FT_MAKE_OPTION_SINGLE_OBJECT`
  - Directly includes all major `.c` units (`t1afm`, `t1driver`, `t1gload`, `t1load`, `t1objs`, `t1parse`).
- **Dependencies:** Depends on single-object build mode from `rules.mk`.
- **Integration role:** Produces one translation unit (`type1.o`) for monolithic build configuration.
- **Risks:** Include-order and macro interactions become translation-unit global; can expose hidden coupling.
- **Study notes:** Useful when debugging build differences between multi-object and single-object FreeType builds.

