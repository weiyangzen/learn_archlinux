# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfdriver.h

Source group: `group-013942-fe281db1d4d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/module.mk`
- **Purpose:** Registers the SFNT module in FreeType’s module list generation.
- **Important symbols/config:** `FTMODULE_H_COMMANDS += SFNT_MODULE`; `SFNT_MODULE` macro emits `sfnt_module_class` registration text.
- **Dependencies:** Build-system macros like `OPEN_DRIVER`, `ECHO_DRIVER`, `ECHO_DRIVER_DESC`.
- **Integration role:** Makes the SFNT helper module discoverable at runtime via generated `ftmodule.h`.
- **Risks:** Mis-edited macro text can silently break module registration in generated files.
- **Study notes:** Cross-check with other `module.mk` files to understand module declaration conventions.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/pngshim.c`
- **Purpose:** Loads PNG-encoded embedded bitmap glyphs (sbits), converting decoded data to FreeType BGRA format.
- **Important symbols/config:** Compiled only with `TT_CONFIG_OPTION_EMBEDDED_BITMAPS` and `FT_CONFIG_OPTION_USE_PNG`; key API `Load_SBit_Png`; transforms via `premultiply_data` / `convert_bytes_to_data`.
- **Dependencies:** `libpng`, FreeType stream/frame APIs (`FT_FRAME_ENTER`, `FT_Stream_OpenMemory`), error system (`FT_THROW`), bitmap allocation (`ft_glyphslot_alloc_bitmap`).
- **Integration role:** Used by SFNT embedded bitmap pipeline (`EBDT`/PNG strikes) to populate glyph slot bitmap and metrics.
- **Risks:** Complex `setjmp`/`longjmp` flow; must keep cleanup correct. SIMD path is compiler/arch-conditional and easy to regress. Warnings are ignored intentionally, which may hide malformed-file signals.
- **Study notes:** Trace callers in `ttsbit.c` and confirm expected pixel format assumptions (`FT_PIXEL_MODE_BGRA`, premultiplied alpha).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/pngshim.h`
- **Purpose:** Declares PNG glyph loader interface.
- **Important symbols/config:** `Load_SBit_Png(...)` under `#ifdef FT_CONFIG_OPTION_USE_PNG`.
- **Dependencies:** `ttload.h` types (`TT_SBit_Metrics`, `FT_GlyphSlot`, etc.).
- **Integration role:** Shared declaration for sfnt/ttsbit code paths.
- **Risks:** Signature drift vs implementation can break optional PNG builds.
- **Study notes:** Keep this header and `pngshim.c` compile guards aligned.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/rules.mk`
- **Purpose:** Build rules for SFNT sources/objects.
- **Important symbols/config:** `SFNT_DRV_SRC` list, `SFNT_DRV_OBJ_M` (multi-object), `SFNT_DRV_OBJ_S` (single-object via `sfnt.c`).
- **Dependencies:** Global build vars (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags).
- **Integration role:** Defines how SFNT code enters both normal and single-object FreeType builds.
- **Risks:** Missing a new source here causes link/feature gaps in some build modes.
- **Study notes:** Verify source list consistency with `sfnt.c` include list.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfdriver.c`
- **Purpose:** SFNT module’s high-level driver/service implementation and exported interface table.
- **Important symbols/config:** Service callbacks (`sfnt_load_table`, `get_sfnt_table`, `sfnt_table_info`, PS name/glyph dict/BDF services), `FT_DEFINE_SFNT_INTERFACE`, `FT_DEFINE_MODULE(sfnt_module_class)`, feature gates (`TT_CONFIG_OPTION_*`, `FT_CONFIG_OPTION_SVG`).
- **Dependencies:** Many SFNT submodules (`ttload`, `ttcmap`, `ttkern`, `ttgpos`, `ttsvg`, `ttcolr`, etc.) plus FreeType service infrastructure.
- **Integration role:** Central dispatch layer connecting FreeType core to SFNT table loaders and optional capabilities.
- **Risks:** Heavy compile-time variability; incorrect macro gating can yield NULL function pointers or missing services. Variation PS-name path is complex and hash-fallback dependent.
- **Study notes:** Map each `PUT_*` macro to enabled/disabled behavior for a given config matrix.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfdriver.h`
- **Purpose:** Declares SFNT module class symbol.
- **Important symbols/config:** `FT_DECLARE_MODULE( sfnt_module_class )`.
- **Dependencies:** `ftmodapi.h`.
- **Integration role:** Header-level bridge for module registration/use.
- **Risks:** Minimal; mostly ABI declaration consistency.
- **Study notes:** Compare with other module headers (e.g., truetype/cff) for uniform module API pattern.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sferrors.h`
- **Purpose:** Defines SFNT-specific error namespace.
- **Important symbols/config:** `FT_ERR_PREFIX SFNT_Err_`; `FT_ERR_BASE FT_Mod_Err_SFNT`; includes `fterrors.h`.
- **Dependencies:** FreeType module error framework (`ftmoderr.h`).
- **Integration role:** Ensures SFNT code emits module-scoped error codes.
- **Risks:** Prefix/base mismatches would scramble error mapping.
- **Study notes:** Understand how `FT_THROW` resolves through this header in SFNT source files.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfnt.c`
- **Purpose:** Single-object compilation unit aggregating SFNT subcomponents.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`; direct inclusion of `.c` files.
- **Dependencies:** All listed SFNT implementation files.
- **Integration role:** Used by single-object build mode to compile SFNT as one translation unit.
- **Risks:** Include order issues can create subtle macro/definition interactions.
- **Study notes:** Keep include list synchronized with `rules.mk` source list.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfobjs.c`
- **Purpose:** SFNT face lifecycle logic: open/init/load/teardown; table parsing; metadata/charmap/style flags setup.
- **Important symbols/config:** `sfnt_open_font`, `sfnt_init_face`, `sfnt_load_face`, `sfnt_done_face`, `tt_face_get_name`; optional WOFF/WOFF2, GX variations, BDF, GPOS handling.
- **Dependencies:** SFNT service (`face->sfnt`), table loaders, stream APIs, WOFF/WOFF2 helpers, charmap builders.
- **Integration role:** Core orchestration layer that turns raw stream data into populated `TT_Face`/`FT_Face`.
- **Risks:** High complexity and many conditional paths; malformed-font defense relies on many boundary checks. Variation/TTC/WOFF interactions are easy regression points.
- **Study notes:** Read alongside `ttload.c` and `ttcmap.c`; follow `face_flags` derivation and name-selection precedence carefully.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfobjs.h`
- **Purpose:** Declares SFNT object-management entry points.
- **Important symbols/config:** Prototypes for `sfnt_init_face`, `sfnt_load_face`, `sfnt_done_face`, `tt_face_get_name`.
- **Dependencies:** Internal SFNT and object headers.
- **Integration role:** Shared contract for SFNT lifecycle functions.
- **Risks:** Prototype mismatch would break module wiring.
- **Study notes:** Use as map of sfobjs public surface.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfwoff.c`
- **Purpose:** WOFF1-to-SFNT reconstruction (when zlib is enabled).
- **Important symbols/config:** `#ifdef FT_CONFIG_OPTION_USE_ZLIB`; `woff_open_font`; table sorting via `compare_offsets`; zlib inflate via `FT_Gzip_Uncompress`.
- **Dependencies:** `ftgzip`, stream/frame utilities, SFNT table structures.
- **Integration role:** Called from `sfnt_open_font` to replace face stream with synthesized SFNT memory stream.
- **Risks:** Security-sensitive parsing/decompression path; correctness depends on strict offset/length validation and memory sizing.
- **Study notes:** Compare implemented checks to WOFF MUST requirements; note checksum validation is intentionally not exhaustive.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfwoff.h`
- **Purpose:** Declares WOFF1 loader entry.
- **Important symbols/config:** `woff_open_font(...)` under `FT_CONFIG_OPTION_USE_ZLIB`.
- **Dependencies:** internal SFNT/FT object types.
- **Integration role:** Header glue for `sfobjs.c` WOFF handling.
- **Risks:** Low; mostly compile-guard consistency.
- **Study notes:** Confirm guard matches implementation guard in `sfwoff.c`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfwoff2.c`
- **Purpose:** WOFF2-to-SFNT reconstruction, including transformed table decoding (`glyf`/`loca`/`hmtx`) and TTC support.
- **Important symbols/config:** `#ifdef FT_CONFIG_OPTION_USE_BROTLI`; `woff2_open_font`; `Read255UShort`, `ReadBase128`, `reconstruct_glyf`, `reconstruct_hmtx`, `reconstruct_font`.
- **Dependencies:** Brotli decoder, WOFF2 tag mapping (`woff2tags.h`), extensive stream and memory helpers, SFNT checksum logic.
- **Integration role:** Invoked by `sfnt_open_font`; emits normalized SFNT stream consumed by standard SFNT loaders.
- **Risks:** Most complex parsing surface in this group; many overflow/consistency checks are critical. Transformed glyph reconstruction is error-prone and security-sensitive.
- **Study notes:** Focus review on bounds arithmetic, transform flag semantics, and TTC table-index validation.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/sfwoff2.h`
- **Purpose:** WOFF2 constants/types interface and loader declaration.
- **Important symbols/config:** transform flag constants, glyph reconstruction flags, size heuristics (`WOFF2_DEFAULT_MAX_SIZE`, `WOFF2_DEFAULT_GLYPH_BUF`), `woff2_open_font`.
- **Dependencies:** internal SFNT and object types; active only with Brotli support.
- **Integration role:** Shared constants for `sfwoff2.c` logic and compile-time feature visibility.
- **Risks:** Heuristic limits impact acceptance of large fonts.
- **Study notes:** Validate assumptions behind max-size constants in constrained environments.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttbdf.c`
- **Purpose:** Parses and queries embedded `'BDF '` properties for bitmap strikes.
- **Important symbols/config:** `TT_CONFIG_OPTION_BDF`; `tt_face_load_bdf_props`, `tt_face_find_bdf_prop`, `tt_face_free_bdf_props`.
- **Dependencies:** SFNT table access (`tt_face_goto_table`), stream/frame APIs, BDF property structures.
- **Integration role:** Enables BDF service in SFNT driver (`sfdriver.c`) for charset and custom property lookup.
- **Risks:** Table is non-standard; parser must reject malformed offsets and unterminated strings to avoid invalid reads.
- **Study notes:** Behavior is strike-size dependent (`size->metrics.y_ppem`), so property lookup changes with selected bitmap size.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/sfnt/ttbdf.h`
- **Purpose:** Declares embedded BDF property APIs.
- **Important symbols/config:** declarations gated by `TT_CONFIG_OPTION_BDF`.
- **Dependencies:** `ttload.h`, public `ftbdf.h`.
- **Integration role:** Connects SFNT internals and BDF service exposure.
- **Risks:** Low; guard/prototype drift is the main concern.
- **Study notes:** Pair with BDF service wiring in `sfdriver.c` for full call chain.

