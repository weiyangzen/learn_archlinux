# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftsmooth.c

Source group: `group-013945-8e7e221ae624`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftgrays.c`
- **Purpose:** Core gray anti-aliased rasterizer (`ft_grays_raster`) that converts outline geometry into pixel coverage using exact cell accumulation for line segments plus curve flattening.
- **Important symbols/config:** `PIXEL_BITS=8`, `ONE_PIXEL`, `FT_FILL_RULE`, `FT_GRAY_SET`, `gray_TWorker`, `TCell` pool, `FT_MAX_GRAY_POOL`, `FT_MAX_GRAY_SPANS`, `gray_render_line`, `gray_render_conic`, `gray_render_cubic`, `gray_sweep`, `gray_convert_glyph`, `gray_raster_render`.
- **Build/config branches:** `STANDALONE_` (self-contained build, local error macros, local `FT_Outline_Decompose`) vs integrated FreeType mode; `FT_INT64` enables DDA-style conic stepping path, otherwise recursive splitting path; `FT_STATIC_RASTER` toggles static global worker vs per-call worker.
- **Dependencies:** FreeType outline/raster types (`FT_Outline`, `FT_Raster_Params`, `FT_Span`, `FT_Bitmap`) and error plumbing (`ftsmerrs.h` in integrated mode).
- **Integration role:** Low-level raster backend used by smooth renderer front-end (`ftsmooth.c`), supports both bitmap target and direct span callback (`FT_RASTER_FLAG_DIRECT`).
- **Risks/edge cases:** Cell pool exhaustion triggers band bisection and possible `Raster_Overflow`; precision/overflow sensitivity in fixed-point math; static raster mode can be non-thread-safe; clipping assumptions rely on correct bbox/contour validity checks.
- **Study notes:** File is performance-tuned C with many macro-level arithmetic optimizations and architecture-specific workaround (`__GNUC__ < 7 && __arm__` division/mod bug path).

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftgrays.h`
- **Purpose:** Public declaration for the gray raster class object.
- **Important symbols/config:** `FT_EXPORT_VAR( const FT_Raster_Funcs ) ft_grays_raster;`; compatibility fallback definition of `FT_EXPORT_VAR`.
- **Dependencies:** `ftimage.h` (standalone) or `<freetype/ftimage.h>` (integrated).
- **Integration role:** Interface contract consumed by renderer module (`ftsmooth.c`) and FreeType module registration.
- **Risks:** Minimal; mostly ABI/export visibility concerns on DLL platforms.
- **Study notes:** Intentionally tiny boundary header to keep raster implementation swappable/internal.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftsmerrs.h`
- **Purpose:** Defines smooth-module-specific error namespace by configuring FreeType error macro includes.
- **Important symbols/config:** `FT_ERR_PREFIX Smooth_Err_`, `FT_ERR_BASE FT_Mod_Err_Smooth`, then includes `<freetype/fterrors.h>`.
- **Dependencies:** `<freetype/ftmoderr.h>`, `<freetype/fterrors.h>`.
- **Integration role:** Ensures smooth renderer/raster return module-scoped error codes consistent with FreeType error system.
- **Risks:** Macro-based include pattern is brittle if include order/macros are altered.
- **Study notes:** Standard FreeType module error pattern rather than independent enum definitions.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftsmooth.c`
- **Purpose:** Renderer front-end that prepares glyph bitmaps, selects render mode (normal/light/LCD/LCD_V), and delegates rasterization to `ft_grays_raster`.
- **Important symbols/config:** `ft_smooth_render`, `ft_smooth_raster_lcd`, `ft_smooth_raster_lcdv`, `ft_smooth_raster_overlap`, `ft_smooth_set_mode`, `ft_smooth_transform`, `FT_DEFINE_RENDERER(ft_smooth_renderer_class)`.
- **Build/config branches:** `FT_CONFIG_OPTION_SUBPIXEL_RENDERING` changes LCD strategy: legacy geometry-shift tripass vs filter-weight accumulation callbacks (`lcd_weights`).
- **Dependencies:** FreeType renderer/module internals (`ftobjs.h`, `ftdebug.h`, `ftoutln.h`), `ftgrays.h`, and error mappings from `ftsmerrs.h`.
- **Integration role:** Module-level adapter from glyph slot outlines to bitmap output, including allocation/ownership (`FT_GLYPH_OWN_BITMAP`) and transform/cbox hooks.
- **Risks/edge cases:** Temporarily mutates outline points/translation for rendering passes (must be restored, and code does restore); LCD paths enforce `FT_Span` 16-bit width limit; overlap oversampling can overflow bounds if upstream sizing is wrong.
- **Study notes:** Contains both algorithmic policy (mode-specific raster strategy) and module lifecycle wiring; good place to trace behavior differences between grayscale and LCD rendering.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/ftsmooth.h`
- **Purpose:** Public spec header exposing smooth renderer class declaration.
- **Important symbols/config:** `FT_DECLARE_RENDERER( ft_smooth_renderer_class )`.
- **Dependencies:** `<freetype/ftrender.h>`.
- **Integration role:** Lets FreeType core/module tables reference the renderer class.
- **Risks:** Minimal; declaration-only.
- **Study notes:** Paired with `ftsmooth.c` implementation and `module.mk` registration.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/module.mk`
- **Purpose:** Build-system module registration snippet for the smooth renderer.
- **Important symbols/config:** Appends `SMOOTH_RENDERER` to `FTMODULE_H_COMMANDS`; emits driver entry for `ft_smooth_renderer_class`.
- **Dependencies:** FreeType build macros (`OPEN_DRIVER`, `ECHO_DRIVER`, etc.).
- **Integration role:** Ensures renderer is discoverable in generated module list.
- **Risks:** If omitted/misordered, smooth renderer compiles but may not be registered.
- **Study notes:** Metadata-level glue, not compile rule logic.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/rules.mk`
- **Purpose:** Compile/link rules for smooth module in single-object and multi-object builds.
- **Important symbols/config:** `SMOOTH_DIR`, `SMOOTH_COMPILE`, `SMOOTH_DRV_SRC` (`ftgrays.c`, `ftsmooth.c`), `SMOOTH_DRV_H`, `SMOOTH_DRV_OBJ_M`, `SMOOTH_DRV_OBJ_S`, `SMOOTH_DRV_SRC_S` (`smooth.c`), updates `DRV_OBJS_S/M`.
- **Dependencies:** Global FreeType make variables (`SRC_DIR`, `OBJ_DIR`, `FREETYPE_H`, compiler flags).
- **Integration role:** Connects sources into the global driver object lists for final library build.
- **Risks:** Path/variable drift can break either single or multi build variant silently.
- **Study notes:** Shows intended composition model: either compile individual C files or umbrella `smooth.c`.

## `sources/desktop/qtbase/src/3rdparty/freetype/src/smooth/smooth.c`
- **Purpose:** Single-object amalgamation unit for this module.
- **Important symbols/config:** `#define FT_MAKE_OPTION_SINGLE_OBJECT`, then includes `ftgrays.c` and `ftsmooth.c`.
- **Dependencies:** Directly depends on both implementation units being include-safe in this mode.
- **Integration role:** Used by `rules.mk` single-build target to reduce object count.
- **Risks:** Include-order coupling and macro leakage between included C files; debugging symbols can be less modular.
- **Study notes:** Pure build artifact source; behavior is defined by included files.

