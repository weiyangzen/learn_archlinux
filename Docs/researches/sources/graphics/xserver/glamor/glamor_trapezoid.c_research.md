# Research: sources/graphics/xserver/glamor/glamor_trapezoid.c

Source group: `group-022356-02fc8623b82c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/xserver/glamor/glamor_render.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_render.c)
- **Purpose:** Core XRender composite acceleration path in glamor; builds shaders at runtime, configures blending/texture sampling, emits composite quads, and falls back to `fbComposite` when unsupported.
- **Important symbols/config:** `composite_op_info`, `glamor_create_composite_fs/vs`, `glamor_set_composite_op`, `glamor_composite_choose_shader`, `glamor_composite_with_shader`, `glamor_composite_clipped_region`, `glamor_composite`; shader key axes include source type, mask type, CA mode, destination swizzle.
- **Dependencies:** GL program helpers (`glamor_compile_glsl_prog`, `glamor_link_glsl_prog`), pixmap/FBO helpers, transform/coord macros from `glamor_utils.h`, Render picture metadata (`mipict.h`, `fbpict.h`), fallback software routines (`fbComposite`, `glamor_copy`).
- **Integration role:** Central dispatch for Render compositing; many higher-level operations depend on this path for fast blend/mask/transform handling.
- **Risks:** Large state matrix (formats/repeat/filter/CA modes) is easy to regress; source==dest/mask==dest hazards; format-combine workaround mutates `source->format` temporarily; dual-blend/two-pass logic can diverge across GL/GLES.
- **Study notes:** Trace `glamor_composite()` -> region clipping -> shader selection -> VBO emission -> fallback path; pay attention to `dest_swizzle` and RepeatFix shader logic for GL_RED/a8 cases.

### [sources/graphics/xserver/glamor/glamor_segs.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_segs.c)
- **Purpose:** Accelerated `PolySegment` drawing for zero-width lines.
- **Important symbols/config:** `glamor_poly_segment_solid_gl`, `glamor_poly_segment_gl`, `glamor_poly_segment_bail`; `CapNotLast` handling via synthetic final segment.
- **Dependencies:** Fill shader program plumbing (`glamor_use_program_fill`), destination transform setup (`glamor_set_destination_drawable`), scissor clipping against `gc->pCompositeClip`.
- **Integration role:** Implements GC line drawing primitive in GL when possible; falls back to `fbPolySegment`/`miPolySegment`.
- **Risks:** `GL_SHORT` vertex packing and manual segment expansion are fragile; behavior depends on line style/cap semantics.
- **Study notes:** Verify vertex count math (`nseg << (1 + add_last)`) and clip iteration for large clip lists.

### [sources/graphics/xserver/glamor/glamor_spans.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_spans.c)
- **Purpose:** Accelerated FillSpans/GetSpans/SetSpans paths.
- **Important symbols/config:** `glamor_fill_spans_gl`, `glamor_get_spans_gl`, `glamor_set_spans_gl`; two fill pipelines: instanced (`GLSL ints`) vs expanded-quad fallback.
- **Dependencies:** `glamor_transform.h` for destination matrices, `glamor_transfer`-style pixel format mapping (`glamor_format_for_pixmap`), GL readback/upload (`glReadPixels`, `glTexSubImage2D`).
- **Integration role:** Bridges X span operations to GL texture/framebuffer access.
- **Risks:** Read/write paths are bandwidth-heavy; per-clip-box loops can multiply cost; assumptions like `GXcopy` + solid planemask gate acceleration.
- **Study notes:** Compare correctness/perf of instanced vs non-instanced path; inspect clip-and-offset math in `get/set` loops.

### [sources/graphics/xserver/glamor/glamor_sync.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_sync.c)
- **Purpose:** XSync fence hook to flush GL before fence trigger, ensuring client/server ordering with shm fences.
- **Important symbols/config:** `glamor_sync_fence_set_triggered`, `glamor_sync_create_fence`, `glamor_sync_init/close`, `glamor_sync_fence_key`; compiled under `#if XSYNC`.
- **Dependencies:** mi sync layer (`misyncshm.h`, `misyncstr.h`), glamor `glamor_flush`.
- **Integration role:** Wraps Sync fence callbacks at screen init time and restores on close.
- **Risks:** Callback swapping must stay balanced; subtle recursion/order bugs possible if hook chain changes.
- **Study notes:** Follow save/restore pattern in `saved_procs.sync_screen_funcs`.

### [sources/graphics/xserver/glamor/glamor_text.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_text.c)
- **Purpose:** GPU text rendering for PolyText/ImageText with bitmap glyph atlas sampling.
- **Important symbols/config:** `glamor_get_glyphs`, `glamor_text`, facets `poly_text`, `image_text`, `te_text`; `fs_exec_text` bit extraction respects `BITMAP_BIT_ORDER`.
- **Dependencies:** font subsystem (`dixfontstr.h`), glamor font cache (`glamor_font_get`), instanced rendering, clip/scissor loops.
- **Integration role:** Replaces software text ops when glyph atlas + FBO path is available; supports terminal-font fast path with simultaneous fg/bg resolve.
- **Risks:** Missing glyph/default-char edge cases; 8/16-bit encoding subtleties; bit-order and texelFetch correctness on older GLSL variants.
- **Study notes:** Track char-to-glyph mapping and atlas coordinate derivation (`row/col`, `second_row`) for debugging misplaced glyphs.

### [sources/graphics/xserver/glamor/glamor_transfer.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_transfer.c)
- **Purpose:** CPU<->GPU rectangle transfers for drawable backing pixmaps.
- **Important symbols/config:** `glamor_upload_boxes/region`, `glamor_download_boxes`; uses `GL_(UN)PACK_ROW_LENGTH` when supported.
- **Dependencies:** pixmap tiling iteration (`glamor_pixmap_loop`), format map (`glamor_format_for_pixmap`), GL texture upload/readback APIs.
- **Integration role:** Foundational data movement utility used by many fallback and import/export paths.
- **Risks:** Stride/offset math must be exact; 24-on-32 depth alpha fixup allocates full-height temp buffer; per-scanline fallback path slower.
- **Study notes:** Validate `dx_src/dy_src` vs `dx_dst/dy_dst` conventions before reusing in new call sites.

### [sources/graphics/xserver/glamor/glamor_transfer.h](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_transfer.h)
- **Purpose:** Public interface for transfer helpers.
- **Important symbols/config:** Prototypes for `glamor_upload_boxes`, `glamor_upload_region`, `glamor_download_boxes`.
- **Dependencies:** X drawable/region/box types from included glamor headers.
- **Integration role:** Shared contract for modules needing explicit pixel transfers.
- **Risks:** Header is minimal; semantic misuse of offsets/stride is easy without reading implementation.
- **Study notes:** Keep function parameter order handy; source/destination delta semantics are nontrivial.

### [sources/graphics/xserver/glamor/glamor_transform.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_transform.c)
- **Purpose:** Sets destination transform uniforms and material state (solid/tile/stipple/texture) for shader-based drawing.
- **Important symbols/config:** `glamor_set_destination_drawable`, `glamor_set_color_depth`, `glamor_set_solid`, `glamor_set_texture(_pixmap)`, `glamor_set_tiled`, `glamor_set_stippled`.
- **Dependencies:** pixmap/FBO helpers, GC alu/planemask machinery, scratch GC path for stipple conversion.
- **Integration role:** Common setup layer consumed by many primitive renderers.
- **Risks:** Coordinate transform correctness (drawable offsets, big pixmap boxes, center offset) is critical; stipple conversion cache lifecycle must stay coherent.
- **Study notes:** Re-derive matrix formula comments when debugging off-by-one/half-pixel artifacts.

### [sources/graphics/xserver/glamor/glamor_transform.h](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_transform.h)
- **Purpose:** API + shader macro definitions for destination transform and paint source setup.
- **Important symbols/config:** declarations for set_destination/color/texture/solid/tiled/stippled; macros `GLAMOR_DECLARE_MATRIX`, `GLAMOR_POS`, `GLAMOR_X_POS`, `GLAMOR_Y_POS`.
- **Dependencies:** consumed by shader facet definitions across glamor modules.
- **Integration role:** Normalizes how vertex shaders map X coordinates into GL clip space.
- **Risks:** Macro-string shader snippets are brittle to GLSL version changes.
- **Study notes:** Useful anchor when decoding generated shader source in logs.

### [sources/graphics/xserver/glamor/glamor_trapezoid.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_trapezoid.c)
- **Purpose:** Trapezoid compositing via temporary mask picture, rasterized in software (pixman), then composited.
- **Important symbols/config:** `glamor_create_mask_picture`, `glamor_trapezoids`; auto-selects `PICT_a1` vs `PICT_a8` for sharp/smooth edges.
- **Dependencies:** pixman trapezoid rasterizer, picture creation APIs, `CompositePicture`.
- **Integration role:** Provides correctness path for Render trapezoids when direct GL path is absent.
- **Risks:** CPU path can be expensive for many traps; pixmap header rebinding to pixman data requires careful lifetime management.
- **Study notes:** Note recursive split behavior when `mask_format == NULL` (one-trap-at-a-time fallback).

### [sources/graphics/xserver/glamor/glamor_triangles.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_triangles.c)
- **Purpose:** Triangle Render op wrapper with software fallback.
- **Important symbols/config:** `glamor_triangles` only; calls `fbTriangles` after prepare-access.
- **Dependencies:** glamor prepare/finish access hooks, fb software renderer.
- **Integration role:** Minimal stub ensuring triangle op still works under glamor.
- **Risks:** No acceleration here; heavy triangle workloads go CPU.
- **Study notes:** Candidate area if adding GPU triangle acceleration in future.

### [sources/graphics/xserver/glamor/glamor_utils.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_utils.c)
- **Purpose:** Small helper wrappers for solid rectangle fills using scratch GC.
- **Important symbols/config:** `glamor_solid_boxes`, `glamor_solid`.
- **Dependencies:** core GC APIs (`GetScratchGC`, `ChangeGC`, `PolyFillRect`).
- **Integration role:** Utility used by higher-level paths (e.g., image text background clears).
- **Risks:** Allocates temporary rectangle arrays; potential overhead for many small calls.
- **Study notes:** Straightforward, mostly glue code.

### [sources/graphics/xserver/glamor/glamor_utils.h](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_utils.h)
- **Purpose:** Dense macro/inline utility layer: coordinate normalization, repeat/reflect math, pixmap scale/offset helpers, context/flush helpers, bounds helpers.
- **Important symbols/config:** repeat/fixup macros, `glamor_make_current`, `glamor_flush`, `glamor_glDrawArrays_GL_QUADS`, `glamor_glsl_has_ints`, pixel/color conversion helpers.
- **Dependencies:** heavily coupled to `glamor_screen_private`, pixmap private layout, Render format macros, GL API.
- **Integration role:** Shared backbone for many rendering modules; encodes key invariants for large pixmap handling and shader coordinate generation.
- **Risks:** Macro-heavy code is hard to audit and debug; float/integer boundary behavior in reflect/repeat logic is subtle.
- **Study notes:** Essential reference when tracking texture coordinate bugs, especially large pixmap tiling and transformed repeat.

### [sources/graphics/xserver/glamor/glamor_vbo.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_vbo.c)
- **Purpose:** Streamed VBO management abstraction with three strategies: persistent `buffer_storage`, `map_buffer_range`, or CPU staging fallback.
- **Important symbols/config:** `GLAMOR_VBO_SIZE`, `glamor_get_vbo_space`, `glamor_put_vbo_space`, `glamor_init_vbo`, `glamor_fini_vbo`.
- **Dependencies:** GL buffer/VAO APIs, glamor capability flags (`has_buffer_storage`, `has_map_buffer_range`).
- **Integration role:** Central allocation/mapping path for most draw submissions in glamor.
- **Risks:** Mapping/unmapping lifecycle and resize behavior can cause stalls or errors on driver quirks; zero-size mapping special case handled explicitly.
- **Study notes:** Good place to inspect if draw corruption/perf regressions appear after GL capability changes.

### [sources/graphics/xserver/glamor/glamor_window.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_window.c)
- **Purpose:** Window attribute hook handling background/border pixmap compatibility.
- **Important symbols/config:** `glamor_fixup_window_pixmap`, `glamor_change_window_attributes`.
- **Dependencies:** window attribute masks (`CWBackPixmap`, `CWBorderPixmap`), pixmap private/FBO checks.
- **Integration role:** Ensures window pixmap attributes remain usable under glamor constraints.
- **Risks:** Contains explicit unimplemented path and panic note for fb fallback mismatch (`fb24_32ReformatTile` issue); potential crash path if hit.
- **Study notes:** Important for debugging theme/background pixmap issues on mixed-depth setups.

### [sources/graphics/xserver/glamor/glamor_xv.c](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/glamor_xv.c)
- **Purpose:** XVideo (Xv) textured video upload and color conversion rendering.
- **Important symbols/config:** shader facets for `YV12/I420/NV12/UYVY/RGB`; port attrs (`brightness/contrast/saturation/hue/gamma/colorspace`); `glamor_xv_put_image`, `glamor_xv_render`, `glamor_xv_query_image_attributes`.
- **Dependencies:** Xv protocol structs, FOURCC formats, transfer helpers (`glamor_upload_boxes`), transform macros, per-port pixmap cache.
- **Integration role:** Implements accelerated video blit pipeline: CPU upload planes -> GL shader CSC/scaling -> clipped draw to target drawable.
- **Risks:** Complex per-format pitch/offset math; shader path differences for packed vs planar data; potential resource churn when format/size changes.
- **Study notes:** Trace `put_image` allocation/upload -> port state -> `render`; verify clip + big-triangle strategy preventing seam artifacts.

### [sources/graphics/xserver/glamor/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/xserver/glamor/meson.build)
- **Purpose:** Build manifest for glamor static library.
- **Important symbols/config:** `srcs_glamor` list; conditional inclusion of `glamor_glx_provider.c` (`build_glx`) and `glamor_xv.c` (`build_xv`); dependency on `epoxy`.
- **Dependencies:** `common_dep`, include dirs `[inc, glx_inc]`, optional Xorg SDK header install (`glamor.h`) under `build_xorg`.
- **Integration role:** Controls compilation unit set and feature gating across GLX/Xv variants.
- **Risks:** Feature flags can silently exclude modules; build/runtime mismatches if expected features are disabled.
- **Study notes:** Use this as authoritative module inventory for repository-wide glamor source mapping.

