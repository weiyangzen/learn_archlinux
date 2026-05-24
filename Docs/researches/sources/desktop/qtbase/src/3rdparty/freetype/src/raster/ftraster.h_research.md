# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftraster.h

Source group: `group-013940-4073d84599db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftmisc.h`
- **Purpose:** Minimal portability shim for building `ftraster.c` in `STANDALONE_` mode without full FreeType headers.
- **Important symbols/config:** Defines core scalar typedefs (`FT_Long`, `FT_F26Dot6`, `FT_Error`), memory callback ABI (`FT_MemoryRec` + alloc/free/realloc function pointers), and local linkage macro `FT_LOCAL_DEF`.
- **Math helper:** Provides `FT_MulDiv_No_Round(a,b,c)` using 64-bit intermediate (`FT_Int64`) with sign handling and divide-by-zero fallback (`0x7FFFFFFF`).
- **Dependencies:** `FT_CONFIG_STANDARD_LIBRARY_H` for C stdlib exposure and `inttypes.h` on non-Windows.
- **Risks/study notes:** File explicitly says “not portable”; standalone consumers must validate integer sizes/ABI assumptions (notably `long` width and two’s-complement behavior expected elsewhere).

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftraster.c`
- **Purpose:** Core monochrome outline rasterizer implementation (profile construction + scanline sweep + dropout control), usable in FreeType or standalone.
- **Important symbols/config:**  
  `FT_RENDER_POOL_SIZE`, `FT_MAX_BLACK_POOL`, `MaxBezier`, `Pixel_Bits`, `Flow_Up/Overshoot/Dropout` flags, `black_TWorker` state, `RAS_ARG/RAS_VAR` static-vs-worker indirection.
- **Core pipeline:**  
  `Convert_Glyph`/`Decompose_Curve` convert outline segments into profile lists and sorted Y-turns; `Draw_Sweep` pairs left/right profiles to emit spans and apply dropout rules; `Render_Glyph` runs vertical pass plus optional horizontal pass.
- **Key algorithms:**  
  Incremental line stepping (`Line_Up`/`Line_Down`), iterative Bezier subdivision (`Split_Conic`, `Split_Cubic`, `Bezier_Up/Down`), sub-banding retry on pool overflow (`Render_Single_Pass`).
- **Dependencies:**  
  Standalone uses `ftmisc.h` + `ftimage.h`; integrated build uses `ftraster.h`, `ftcalc.h`, `ftobjs.h`, `ftdebug.h`, `rasterrs.h`.
- **Integration role:** Exposes `ft_standard_raster` (`FT_Raster_Funcs`) and object lifecycle/render entrypoints consumed by renderer glue (`ftrend1.c`).
- **Risks/study notes:**  
  Assumes two’s-complement in FLOOR/CEILING/TRUNC bit tricks; fixed stack limits (`MaxBezier`, `band_stack[32]`); monochrome-only (rejects AA/direct flags); many edge-case branches around contour tags and dropouts are correctness-critical.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftraster.h`
- **Purpose:** Public spec header for raster backend symbol export.
- **Important symbols/config:** Declares `ft_standard_raster` (`FT_Raster_Funcs`), includes FreeType config/image/compiler macro headers, and documents optional `STANDALONE_`.
- **Dependencies:** `ft2build.h`, `FT_CONFIG_CONFIG_H`, `freetype/ftimage.h`, internal compiler macros.
- **Integration role:** Bridge between raster implementation and renderer/module registration.
- **Risks/study notes:** Keep `STANDALONE_` toggle consistent with build mode; mismatches can break include paths or macro expectations.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftrend1.c`
- **Purpose:** FreeType renderer-module adapter wrapping `ft_standard_raster` for glyph slot workflows.
- **Important symbols/functions:**  
  `ft_raster1_init`, `ft_raster1_set_mode`, `ft_raster1_transform`, `ft_raster1_get_cbox`, `ft_raster1_render`, and `FT_DEFINE_RENDERER(ft_raster1_renderer_class, ...)`.
- **Behavior:** Validates glyph format/mode, prepares bitmap via `ft_glyphslot_preset_bitmap`, allocates/frees slot-owned bitmap, translates outline into bitmap coordinates, calls `render->raster_render`, restores outline position.
- **Dependencies:** `ftdebug.h`, `ftobjs.h`, `ftoutln.h`, `ftrend1.h`, `ftraster.h`, `rasterrs.h`.
- **Integration role:** This is the module-facing API layer used by FreeType rendering pipeline; backend algorithm stays in `ftraster.c`.
- **Risks/study notes:** Only supports `FT_RENDER_MODE_MONO`; translation/rollback symmetry is critical to avoid mutating caller outline state on failure paths.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/ftrend1.h`
- **Purpose:** Header declaration for raster1 renderer class.
- **Important symbols/config:** `FT_DECLARE_RENDERER(ft_raster1_renderer_class)`.
- **Dependencies:** `freetype/ftrender.h`.
- **Integration role:** Allows module table/build system to reference the renderer class symbol.
- **Risks/study notes:** Thin declaration-only file; ABI depends on matching `FT_DEFINE_RENDERER` in `ftrend1.c`.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/module.mk`
- **Purpose:** Registers this renderer in FreeType module-generation step.
- **Important symbols/config:** `FTMODULE_H_COMMANDS += RASTER_MODULE`; macro emits `ft_raster1_renderer_class` entry and human-readable descriptor (“monochrome bitmap renderer”).
- **Dependencies:** FreeType build macros (`OPEN_DRIVER`, `ECHO_DRIVER*`).
- **Integration role:** Ensures raster renderer is included in generated module list.
- **Risks/study notes:** Misregistration here can silently exclude the renderer at build/link time.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/raster.c`
- **Purpose:** Single-object build aggregation unit.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`; directly includes `ftraster.c` and `ftrend1.c`.
- **Dependencies:** Source-level inclusion model used by FreeType single-object builds.
- **Integration role:** Produces one compilation unit for environments preferring unified objects.
- **Risks/study notes:** Include-order and macro-state coupling matter more in single-object mode; ODR/macro leakage bugs are easier to introduce.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/rasterrs.h`
- **Purpose:** Raster module error namespace binding.
- **Important symbols/config:** Sets `FT_ERR_PREFIX` to `Raster_Err_` and `FT_ERR_BASE` to `FT_Mod_Err_Raster`, then includes `fterrors.h`.
- **Dependencies:** `freetype/ftmoderr.h`, `freetype/fterrors.h`.
- **Integration role:** Makes raster-specific `FT_THROW(...)` codes resolve to correct module-scoped error constants.
- **Risks/study notes:** Undef/redefine pattern (`FTERRORS_H_`, prefixes) is macro-fragile; include sequencing must remain disciplined.

### `sources/desktop/qtbase/src/3rdparty/freetype/src/raster/rules.mk`
- **Purpose:** Build rules for compiling raster module in multi-object and single-object modes.
- **Important symbols/config:**  
  `RASTER_DIR`, `RASTER_COMPILE`, source lists (`RASTER_DRV_SRC`, `RASTER_DRV_SRC_S`), object lists (`RASTER_DRV_OBJ_M`, `RASTER_DRV_OBJ_S`), and registration into `DRV_OBJS_S/M`.
- **Dependencies:** Global build vars (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags/macros).
- **Integration role:** Wires source/header dependencies and compilation commands into FreeType’s make-based build graph.
- **Risks/study notes:** Header list derivation includes `%.h` from `%.c` plus `rasterrs.h`; changes to file layout/names require synchronized updates here to avoid stale or missing rebuilds.

