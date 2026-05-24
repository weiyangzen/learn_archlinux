# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttdriver.h

Source group: `group-013949-49e298fcebc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/module.mk`
- **Purpose:** Registers the TrueType driver in FreeType’s module-generation step (`FTMODULE_H_COMMANDS`).
- **Important symbols/config:** `TRUETYPE_DRIVER` macro emits driver class binding (`FT_Driver_ClassRec, tt_driver_class`) and user-facing format description (`truetype`, `*.ttf/*.ttc`).
- **Dependencies:** Build-system macros like `OPEN_DRIVER`, `ECHO_DRIVER`, `ECHO_DRIVER_DESC`.
- **Integration role:** Makes the driver discoverable to FreeType’s module loader.
- **Risks:** If class name/descriptor diverges from actual driver symbol, build may pass but runtime module resolution can break.
- **Study notes:** This is registration metadata only; no runtime logic.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/rules.mk`
- **Purpose:** Defines how the TrueType driver is compiled in multi-object and single-object build modes.
- **Important symbols/config:**  
  - Paths/flags: `TT_DIR`, `TT_COMPILE`  
  - Sources: `TT_DRV_SRC` (`ttdriver.c`, `ttgload.c`, `ttgxvar.c`, `ttinterp.c`, `ttobjs.c`, `ttpload.c`)  
  - Build outputs: `TT_DRV_OBJ_M`, `TT_DRV_OBJ_S`, `TT_DRV_SRC_S`
- **Dependencies:** Global build vars (`SRC_DIR`, `OBJ_DIR`, `CC`, `FT_CFLAGS`, `FREETYPE_H`, etc.).
- **Integration role:** Appends output objects to global driver object lists (`DRV_OBJS_S`, `DRV_OBJS_M`).
- **Risks:** Source list drift (missing/new files) or header dependency omissions can cause stale builds or link issues.
- **Study notes:** `truetype.c` is the single-object aggregation unit.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/truetype.c`
- **Purpose:** Single-object compilation wrapper for the TrueType module.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`, then textual inclusion of component `.c` files.
- **Dependencies:** Include order of component sources (`ttdriver.c`, `ttgload.c`, `ttgxvar.c`, `ttinterp.c`, `ttobjs.c`, `ttpload.c`).
- **Integration role:** Enables “single build” mode used by `rules.mk`.
- **Risks:** Include-order coupling and macro leakage between included sources.
- **Study notes:** No standalone logic; composition-only file.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttdriver.c`
- **Purpose:** Top-level TrueType driver implementation and FreeType driver-class wiring.
- **Important symbols/config:**  
  - Property service: `tt_property_set/get` for `"interpreter-version"`  
  - Face/size/glyph callbacks: `tt_get_kerning`, `tt_get_advances`, `tt_size_request/select`, `tt_glyph_load`  
  - Service tables: TrueType engine, `TT_GLYF`, properties, optional MM/metrics-variation services  
  - Driver definition: `FT_DEFINE_DRIVER(tt_driver_class, ...)`
- **Dependencies:** SFNT service, module/service lookup (`ft_service_list_lookup`, `FT_Get_Module("sfnt")`), glyph loader (`TT_Load_Glyph`), variation APIs (when enabled).
- **Integration role:** Main bridge between FreeType core API and TrueType internals; exposes feature interfaces.
- **Risks:**  
  - Compile-time feature matrix (`TT_CONFIG_OPTION_*`) changes behavior significantly.  
  - Variation/hinting capability checks can return `Unimplemented_Feature`; callers must handle.  
  - Interpreter-version property accepts string/int paths; invalid values fail at runtime.
- **Study notes:** Start here to understand external API behavior before deep parser/hinter internals.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttdriver.h`
- **Purpose:** Public internal declaration of the driver class symbol.
- **Important symbols/config:** `FT_DECLARE_DRIVER( tt_driver_class )`.
- **Dependencies:** `<freetype/internal/ftdrv.h>`.
- **Integration role:** Header contract used where the TrueType module class is referenced.
- **Risks:** Minimal; mismatch with implementation symbol would break linking.
- **Study notes:** Thin declaration-only header.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/tterrors.h`
- **Purpose:** Defines module-specific TrueType error namespace.
- **Important symbols/config:** `FT_ERR_PREFIX TT_Err_`, `FT_ERR_BASE FT_Mod_Err_TrueType`, then includes generic `fterrors.h`.
- **Dependencies:** `<freetype/ftmoderr.h>`, error-generation macros.
- **Integration role:** Ensures all TT module errors map into FreeType’s unified error system with TT prefix/base.
- **Risks:** Include-order/macro-state sensitive (`#undef FTERRORS_H_` pattern is intentional).
- **Study notes:** Classic FreeType per-module error indirection pattern.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttgload.c`
- **Purpose:** Core TrueType glyph loading pipeline (simple + composite glyphs), hinting preparation/execution, metrics computation, embedded bitmap/SVG interactions, and recursive component handling.
- **Important symbols/config:**  
  - Metrics helpers: `TT_Get_HMetrics`, `TT_Get_VMetrics`, `tt_get_metrics`  
  - Binary glyph parsing: `TT_Load_Glyph_Header`, `TT_Load_Simple_Glyph`, `TT_Load_Composite_Glyph`  
  - Processing: `TT_Process_Simple_Glyph`, `TT_Process_Composite_Component/Glyph`, `TT_Hint_Glyph`  
  - Entrypoint: `TT_Load_Glyph`  
  - Feature gates: `TT_USE_BYTECODE_INTERPRETER`, `TT_CONFIG_OPTION_GX_VAR_SUPPORT`, `TT_CONFIG_OPTION_EMBEDDED_BITMAPS`, incremental interface, SVG
- **Dependencies:** SFNT metric/table APIs, bytecode engine (`ttinterp`), size/face objects (`ttobjs`), variation logic (`ttgxvar`), FT outline/glyph loader utilities.
- **Integration role:** Hot path for glyph rendering data generation used by `ttdriver.c`.
- **Risks:**  
  - Very high complexity: recursion, binary parsing, conditional behavior by flags/mode.  
  - Security-sensitive parsing surface; many bounds checks exist, but regressions here are critical.  
  - Metric/hinting interactions (phantom points, compatibility modes) can cause subtle rendering differences.
- **Study notes:** Trace `TT_Load_Glyph -> load_truetype_glyph -> (simple/composite branches)` first, then variation/hinting branches.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttgload.h`
- **Purpose:** Declarations for glyph-loader APIs used by other TT components.
- **Important symbols/config:** `TT_Init_Glyph_Loading`, `TT_Get_HMetrics`, `TT_Get_VMetrics`, `TT_Load_Glyph`.
- **Dependencies:** `ttobjs.h`, optionally `ttinterp.h` when bytecode interpreter is enabled.
- **Integration role:** Shared interface boundary for glyph loading/metric retrieval.
- **Risks:** Signature changes ripple broadly across TT module.
- **Study notes:** Small but central contract header for loader entrypoints.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttgxvar.c`
- **Purpose:** Implements TrueType GX/OpenType variation support: parsing variation tables (`fvar/gvar/cvar/avar/HVAR/VVAR/MVAR`), coordinate conversion, named instance handling, delta application to glyphs/CVT/metrics, and lifecycle cleanup.
- **Important symbols/config:**  
  - Parsers/utilities: `tt_var_load_item_variation_store`, `tt_var_load_delta_set_index_mapping`, `ft_var_load_gvar/avar/hvvar/mvar`  
  - Coordinate APIs: `TT_Get_MM_Var`, `TT_Set_MM_Blend`, `TT_Set_Var_Design`, `TT_Set_Named_Instance` (+ getters)  
  - Delta application: `TT_Vary_Apply_Glyph_Deltas`, `tt_face_vary_cvt`, `tt_hadvance_adjust`, `tt_vadvance_adjust`, `tt_apply_mvar`  
  - Cleanup: `tt_done_blend` and related `*_done_*` functions  
  - Entire file gated by `TT_CONFIG_OPTION_GX_VAR_SUPPORT`.
- **Dependencies:** FT stream/memory helpers, SFNT access, list iteration, TT face/size/glyph internals; optional bytecode path for CVT variation.
- **Integration role:** Supplies services referenced by `ttdriver.c` and is invoked from glyph loading (`ttgload.c`) for variable-font deltas.
- **Risks:**  
  - Large attack surface from complex binary table parsing and index arithmetic.  
  - Nonstandard return conventions (`-1` unchanged, `-2` variable marker) require careful caller handling.  
  - Performance/memory overhead from lazy table loads and per-glyph delta processing.
- **Study notes:** Study in layers: `fvar/mmvar init` -> `normalized/design transforms` -> `gvar/cvar delta application` -> `HVAR/VVAR/MVAR metric adjustments`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/truetype/ttgxvar.h`
- **Purpose:** Type definitions and function declarations for TT variation subsystem.
- **Important symbols/config:**  
  - Core structs: `GX_BlendRec`, `GX_AVarTableRec`, `GX_HVVarTableRec`, `GX_MVarTableRec`  
  - Tuple flags enums, MVAR tags, axis tag constants (`wght`, `wdth`, etc.)  
  - Public internal APIs for setting/getting blends, named instances, applying deltas, cleanup
- **Dependencies:** `ftmmtypes` and `ttobjs` internal TT types; guarded by `TT_CONFIG_OPTION_GX_VAR_SUPPORT`.
- **Integration role:** Shared contract consumed by driver (`ttdriver.c`) and loader (`ttgload.c`) for variable-font behavior.
- **Risks:** High coupling header; layout or semantic changes affect many variation code paths.
- **Study notes:** Use this file as the map of variation state ownership and API surface before reading `ttgxvar.c`.

