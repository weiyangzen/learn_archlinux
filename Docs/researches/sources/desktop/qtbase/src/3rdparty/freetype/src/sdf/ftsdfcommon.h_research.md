# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdfcommon.h

Source group: `group-013941-75528312936a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftbsdf.c`
- **Purpose:** Implements the `bsdf` raster backend that converts an existing glyph bitmap (mono/gray) into single-channel SDF.
- **Key symbols/config:** `BSDF_TRaster`, `ED`, `BSDF_Worker`; core stages are `bsdf_init_distance_map` -> `bsdf_approximate_edge` -> `edt8` (`first_pass`/`second_pass`) -> `finalize_sdf`; uses `ONE` (16.16 fixed-point).
- **Dependencies:** FreeType raster module interfaces (`FT_DEFINE_RASTER_FUNCS`), trig/vector math (`FT_Vector_NormLen`, `FT_Vector_Length`), and shared SDF helpers from `ftsdfcommon.h` (`VECTOR_LENGTH_16D16`, `map_fixed_to_sdf`, spread limits).
- **Integration role:** Registered as `ft_bitmap_sdf_raster`; called by `ft_bsdf_render` in `ftsdfrend.c` via `SDF_Raster_Params` with `FT_RASTER_FLAG_SDF`.
- **Risks/limitations:** Edge sign comes from alpha threshold (`alpha < 127` => outside), so low-AA or mono input can produce less accurate boundaries; algorithm is O(width*rows) with extra full-size distance map memory; only MONO/GRAY input modes supported.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdf.c`
- **Purpose:** Main outline-to-SDF engine (`sdf` raster backend), including outline decomposition, distance queries for line/conic/cubic edges, and generation strategies.
- **Key symbols/config:** Shape model (`SDF_Edge`, `SDF_Contour`, `SDF_Shape`), signed distance record (`SDF_Signed_Distance`), internal params (`SDF_Params`); `USE_NEWTON_FOR_CONIC` defaults to `1`; `MAX_NEWTON_DIVISIONS/STEPS`, `CORNER_CHECK_EPSILON`.
- **Dependencies:** `FT_Outline_Decompose`, `FT_Outline_Get_Orientation`, FreeType fixed-point/vector math; shared helpers/macros from `ftsdfcommon.h`; raster interface via `FT_DEFINE_RASTER_FUNCS(ft_sdf_raster, ...)`.
- **Integration role:** `sdf_raster_render` validates `SDF_Raster_Params`, decomposes outline, then runs `sdf_generate_subdivision` or `sdf_generate_with_overlaps`; produces final 8-bit packed SDF values through shared formatter.
- **Risks/limitations:** Overlap path is memory-heavy (temporary bitmap per contour) and explicitly not valid for self-intersecting contours; numerical stability depends on Newton iterations and fixed-point ranges; many linked-list transforms/subdivisions make ownership/lifetime paths complex and error-prone to modify.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdf.h`
- **Purpose:** Public/internal interface contract for SDF raster parameters and exported raster function tables.
- **Key symbols/config:** `SDF_Raster_Params` extends `FT_Raster_Params` with `spread`, `flip_sign`, `flip_y`, `overlaps`; exports `ft_sdf_raster` and `ft_bitmap_sdf_raster`.
- **Dependencies:** Includes `ftimage.h` and `ftsdfcommon.h`.
- **Integration role:** Bridge type used by renderer entrypoints (`ftsdfrend.c`) and raster backends (`ftsdf.c`, `ftbsdf.c`).
- **Risks/limitations:** Caller must pass this struct (not plain `FT_Raster_Params`) and set `FT_RASTER_FLAG_SDF`; `overlaps` is documented as ignored by `bsdf`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdfcommon.c`
- **Purpose:** Shared packing/sign utilities for both outline and bitmap SDF paths.
- **Key symbols/config:** `map_fixed_to_sdf` normalizes signed 16.16 distance by spread and packs to `FT_SDFFormat` (8-bit); `invert_sign` mirrors packed sign (`255 - dist`).
- **Dependencies:** Uses fixed-point helpers/macros from FreeType and `ftsdfcommon.h`.
- **Integration role:** Final output conversion step used by generators in both `ftsdf.c` and `ftbsdf.c`.
- **Risks/limitations:** Output precision is intentionally quantized to 8-bit, so large spreads lose granularity; packing convention (negative in lower half, positive in upper half) must match downstream consumers.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdfcommon.h`
- **Purpose:** Shared constants/macros/types for the SDF module.
- **Key symbols/config:** Spread bounds (`DEFAULT_SPREAD=8`, `MIN_SPREAD=2`, `MAX_SPREAD=32`), optional `USE_SQUARED_DISTANCES`, fixed-point conversion macros, `FT_CALL`, `VECTOR_LENGTH_16D16`, typedefs (`FT_16D16`, `FT_26D6`, `FT_SDFFormat`).
- **Dependencies:** FreeType core/internal headers for numeric/vector primitives.
- **Integration role:** Central configuration header included by all SDF C files; controls performance/accuracy behavior compile-time.
- **Risks/limitations:** Toggling `USE_SQUARED_DISTANCES` changes numerical behavior and overflow/artifact risk; spread bounds are global and not per-renderer configurable at compile time.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdferrs.h`
- **Purpose:** Declares SDF module-specific error namespace.
- **Key symbols/config:** Sets `FT_ERR_PREFIX` to `Sdf_Err_` and base to `FT_Mod_Err_Sdf`, then includes generic `fterrors.h`.
- **Dependencies:** FreeType module error framework (`ftmoderr.h`, `fterrors.h`).
- **Integration role:** Gives all SDF sources a consistent `FT_THROW(...)` error domain.
- **Risks/limitations:** Minimal logic; correctness depends on include ordering and macro scoping discipline.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdfrend.c`
- **Purpose:** Renderer module glue: properties service, module init, glyph-slot preparation, and dispatch to `sdf`/`bsdf` rasters.
- **Key symbols/config:** Property handlers (`sdf_property_set/get`) for `spread`, `flip_sign`, `flip_y`, `overlaps`; renderer entrypoints `ft_sdf_render` (outline source) and `ft_bsdf_render` (bitmap source); module classes `ft_sdf_renderer_class` and `ft_bitmap_sdf_renderer_class`.
- **Dependencies:** FreeType renderer/module APIs, glyph slot bitmap preset logic, outline transform APIs, and raster backends from `ftsdf.h`.
- **Integration role:** User-facing operational layer: allocates/pads target bitmap by spread, sets `SDF_Raster_Params`, invokes `raster_render`, and updates slot format/ownership flags.
- **Risks/limitations:** Memory ownership transitions are delicate (`FT_GLYPH_OWN_BITMAP` paths); `origin` translation unsupported for `bsdf`; overlap handling only meaningful in outline path.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/ftsdfrend.h`
- **Purpose:** Defines renderer module struct extension and declares renderer classes.
- **Key symbols/config:** `SDF_Renderer_Module` extends `FT_RendererRec` with runtime properties (`spread`, `flip_sign`, `flip_y`, `overlaps`); declares `ft_sdf_renderer_class` and `ft_bitmap_sdf_renderer_class`.
- **Dependencies:** FreeType renderer/module/core internal headers.
- **Integration role:** Shared type contract between renderer implementation (`ftsdfrend.c`) and module registration/build system.
- **Risks/limitations:** Field semantics must stay in sync with property service names and `SDF_Raster_Params` mapping.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/module.mk`
- **Purpose:** Registers SDF and BSDF renderer classes into FreeType module table generation.
- **Key symbols/config:** `FTMODULE_H_COMMANDS += SDF_RENDERER` and `+= BSDF_RENDERER`; emits `ft_sdf_renderer_class` and `ft_bitmap_sdf_renderer_class`.
- **Dependencies:** FreeType build macros (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- **Integration role:** Ensures both renderers are discoverable/loadable at build time.
- **Risks/limitations:** Misregistration here makes runtime module unavailable even if code compiles.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/rules.mk`
- **Purpose:** Build rules and source lists for the SDF module in single- and multi-object modes.
- **Key symbols/config:** `SDF_DRV_SRC` (`ftsdfrend.c`, `ftsdf.c`, `ftbsdf.c`, `ftsdfcommon.c`), `SDF_DRV_H`, object targets `SDF_DRV_OBJ_M/S`, aggregated into `DRV_OBJS_M/S`.
- **Dependencies:** Global build vars (`SRC_DIR`, `OBJ_DIR`, compiler flags/includes).
- **Integration role:** Controls compilation and linkage of the whole SDF feature set.
- **Risks/limitations:** Source/header list drift can cause partial builds or stale dependency behavior.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/sdf/sdf.c`
- **Purpose:** Single-object amalgamation unit for SDF module builds.
- **Key symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`, then includes `ftsdfrend.c`, `ftsdfcommon.c`, `ftbsdf.c`, `ftsdf.c`.
- **Dependencies:** Relies on all included C units being include-safe in this order.
- **Integration role:** Used by `rules.mk` single-build path (`SDF_DRV_SRC_S`).
- **Risks/limitations:** Inclusion order and macro side effects are tightly coupled; debugging symbols/compile times can be less granular than multi-object mode.

