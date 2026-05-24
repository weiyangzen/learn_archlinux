# Research: sources/gaming/wine/dlls/win32u/dibdrv/graphics.c

Source group: `group-019644-ec4e298cd1ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/dibdrv/bitblt.c`

- **Purpose:** Implements DIB-side image transfer/compositing primitives: BitBlt-style ROP execution, image get/put, blend, stretch, gradient fill, and pixel read helpers.
- **Important symbols/configuration:** `BITBLT_Opcodes[256][MAX_OP_LEN]` is the core ternary-ROP program table; opcodes encode source/destination/temp/pattern roles via `OP_*` macros and map `(rop >> 16) & 0xff` to small instruction sequences.
- **Important execution paths:** `copy_rect()` handles overlap-aware copy order, clipping batches, and ROP2 shortcuts; `execute_rop()` interprets opcode programs, lazily materializes `TMP` DIBs, and copies source bits when source becomes a write target.
- **Format negotiation:** `matching_color_info()` and `set_color_info()` validate/advertise BI_RGB vs BI_BITFIELDS, palette tables, and mask requirements; `dibdrv_PutImage()`/`put_image_into_bitmap()` return `ERROR_BAD_FORMAT` plus corrected format hints.
- **Dependencies:** Relies on `dib_info` + `primitive_funcs` vtable (`copy_rect`, `mask_rect`, `blend_rects`, `stretch_row`, `shrink_row`, `gradient_rect`), DC attributes (`brush_org`, colors), region helpers (`get_clipped_rects`, `add_clipped_bounds`), and Win32u region APIs.
- **Integration role:** This is the compositor bridge between high-level DC ops and per-pixel backends (`funcs_8888`, `funcs_16`, etc.), and is called through `pGetImage/pPutImage/pBlendImage/pStretchBlt/pGradientFill`.
- **Key algorithms:** Overlap detection (`get_overlap`) for safe in-place blits; Bresenham-derived 1D mapping (`calc_1d_stretch_params`) used by `stretch_bitmapinfo`; vertex ordering for rectangle/triangle gradients.
- **Risks:** Very high correctness surface in `BITBLT_Opcodes`; subtle aliasing hazards when SRC==DST mitigated by overlap order and `copy_src_bits()`; multiple allocation points (`TMP`, copied src) can fail mid-ROP and must propagate errors cleanly.
- **Study notes:** Trace from `dibdrv_PutImage()` → `rop_uses_pat()` → `execute_rop()` for ternary cases; compare `copy_rect` overlap traversal with rectangle ordering from `get_clipped_rects()` to verify no self-overwrite regressions.

## FILE: `sources/gaming/wine/dlls/win32u/dibdrv/dc.c`

- **Purpose:** Initializes `dib_info`, exposes core clipping/bounds helpers, registers the DIB driver vtable, and adds a window-surface wrapper driver with locking/flush behavior.
- **Important symbols/configuration:** `bit_fields_888`/`bit_fields_555` defaults; `init_dib_info()` normalizes top-down vs bottom-up to “top-left pointer + signed stride”; dispatches backend via `dib->funcs`.
- **Critical helpers:** `get_clipped_rects()` intersects target rect with DIB extents and optional HRGN; small-result fast path uses stack buffer, large path heap-allocates.
- **Driver integration:** `dib_driver` function table wires all dibdrv entrypoints (`pPutImage`, `pGradientFill`, shape/text paths, etc.) into GDI; `dibdrv_SelectBitmap()` binds selected bitmap memory to `pdev->dib`.
- **Window-surface layer:** `window_driver` wraps drawing calls with `lock_surface`/`unlock_surface` and optional dual-surface locking for source+destination ops; flushes surface if draw burst exceeds `FLUSH_PERIOD` (50ms).
- **Dependencies:** `ntgdi_private` object APIs, region APIs, `window_surface_*` APIs, DC driver stack (`push_dc_driver`, `GET_NEXT_PHYSDEV`), and dibdrv internals from `dibdrv.h`.
- **Integration role:** Acts as lifecycle/control plane for all dibdrv rendering and as synchronization shim when multiple DCs paint to the same window surface.
- **Risks:** Lock/unlock counter symmetry is correctness-critical; `windrv_GetImage()` intentionally rewrites 32bpp BI_RGB to BI_BITFIELDS for non-alpha surfaces (compat behavior) and changes ownership semantics by attaching an unlock callback.
- **Study notes:** Follow `dibdrv_set_window_surface()` for driver-stack transitions and bitmap fallback behavior; it explains how window surfaces are attached/detached and how bounds tracking is repurposed.

## FILE: `sources/gaming/wine/dlls/win32u/dibdrv/dibdrv.h`

- **Purpose:** Central contract for the DIB driver: state structs (`dib_info`, `dibdrv_physdev`, brush/pen/dash), primitive backend interface, and shared utility declarations.
- **Important symbols/configuration:** `dib_info` encodes pixel format, geometry, signed stride semantics, color tables/masks, and backend function table; `primitive_funcs` defines all per-format raster primitives.
- **Cross-module contracts:** Declares all exported dibdrv entrypoints and helpers used across `bitblt.c`, `dc.c`, `graphics.c`, and `objects.c` (`get_clipped_rects`, `clip_line`, `get_rop_codes`, etc.).
- **Key constants/types:** `OVERLAP_*` flags for self-blit ordering, Bresenham/stretcher params (`bres_params`, `line_params`, `stretch_params`), and clipped-rect container with stack buffer + heap fallback.
- **Dependencies:** Ties together Win32 GDI types (`PHYSDEV`, `HRGN`, `BITMAPINFO`, `TRIVERTEX`, `BLENDFUNCTION`) and Wine private infrastructure.
- **Integration role:** This header is the ABI-like seam between high-level drawing logic and bit-depth-specific implementations (`funcs_8888`, `funcs_24`, etc.).
- **Risks:** Many invariants are implicit (e.g., `bits.ptr` top-left semantics, stride sign, color table lifetime ownership); violations can cascade into all raster ops.
- **Study notes:** Use this file first when tracing call chains; `primitive_funcs` members map almost one-to-one to operation families in `bitblt.c`/`graphics.c`/`objects.c`.

## FILE: `sources/gaming/wine/dlls/win32u/dibdrv/graphics.c`

- **Purpose:** Implements higher-level drawing primitives (arcs, pies, polygons, round-rects, path stroke/fill, flood fill) and text rendering with glyph/font caches.
- **Important symbols/configuration:** Global font cache (`font_cache`, mutex, refcounted `cached_font`) indexed by LOGFONT/XFORM/AA flags hash; glyph pages partitioned by type (`GLYPH_INDEX` vs `GLYPH_WCHAR`).
- **Text pipeline:** `dibdrv_SelectFont()` installs cached font; `render_string()` fetches/caches glyph bitmaps (`cache_glyph_bitmap`) and draws via backend glyph callbacks; AA intensity handled by `ramp`-derived ranges or subpixel gamma ramps.
- **Geometry pipeline:** `draw_arc()` computes ellipse perimeter points (`ellipse_first_quadrant`, `get_arc_points`), builds optional interior/outline regions, then delegates fill to brush and stroke to `pen_lines`.
- **Flood fill:** Recursive scanline region builder (`fill_row`/`do_next_row`) constrained by clip region and border/interior mode checks.
- **Dependencies:** Uses `pen_lines` implementations and brush logic from `objects.c`, clip/bounds helpers from `dc.c`, and low-level raster functions via `dib->funcs`.
- **Integration role:** Provides most shape/text entrypoints exposed in `dib_driver`, bridging GDI semantics to brush/pen/region rasterization.
- **Risks:** Flood-fill recursion depth can grow on large contiguous areas; font cache memory churn is controlled but still complex (LRU-like behavior with “keep recent 5 unused”); glyph fallback probes alternate indices (`0`, `0x20`) which can mask font issues.
- **Study notes:** For rendering bugs, inspect three stages: LP→DP conversion, region construction, then `pen_region`/`brush_region`; text issues often require checking AA flag path and glyph depth (`8` vs `32`).

## FILE: `sources/gaming/wine/dlls/win32u/dibdrv/objects.c`

- **Purpose:** Manages GDI object behavior (pen/brush selection), ROP mask decomposition, line clipping/rasterization, dash handling, and pattern/dither brush materialization.
- **Important symbols/configuration:** `rop2_and_array`/`rop2_xor_array` decompose ROP2 into `(D & A) ^ X`; `get_pixel_color()` handles RGB, PALETTEINDEX, DIBINDEX, plus 1bpp mono fixups against background color.
- **Line core:** `clip_line()` is a Bresenham-aware clipper with explicit bias handling per octant; used by both solid and dashed pen paths for correctness at clip boundaries.
- **Pen implementations:** Chooses among `solid_pen_lines`, `dashed_pen_lines`, `wide_pen_lines`, `dashed_wide_pen_lines`, `null_pen_lines`; wide paths construct regions with joins/caps/miter-limit enforcement.
- **Brush implementations:** `solid_brush`, `pattern_brush`, hatched/dither generation (`create_hatch_brush_bits`, `create_dither_brush_bits`), and pattern conversion to destination format (`select_pattern_brush`).
- **Selection logic:** `dibdrv_SelectPen()` interprets `LOGPEN`/`EXTLOGPEN`, computes device pen width, configures dash patterns/scaling, and sets `pen_uses_region`; `dibdrv_SelectBrush()`/`SetDCBrushColor` update brush strategy.
- **Dependencies:** Uses `primitive_funcs` (`solid_rects`, `pattern_rects`, conversion), DC attributes (ROP mode, bg mode/colors), region APIs, and geometry helpers from `dibdrv.h`.
- **Integration role:** Supplies the stateful drawing tools consumed by `graphics.c` and `bitblt.c` (brush fills, pen outlines, ROP behavior).
- **Risks:** Complex dash-state mutation across clipped segments is error-prone; many geometric edge cases (zero-length segments, miter limit, cap compensation); pattern brush temporary allocations and lifetime management must stay synchronized with reselect/recreate paths.
- **Study notes:** Debug pen behavior by tracing `dibdrv_SelectPen()` setup first, then chosen `pen_lines` routine; debug color mismatches by validating `get_pixel_color()` path (especially 1bpp, palette-index, and transparent background interactions).

