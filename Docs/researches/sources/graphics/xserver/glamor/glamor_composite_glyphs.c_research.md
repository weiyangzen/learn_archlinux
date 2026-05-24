# Research: sources/graphics/xserver/glamor/glamor_composite_glyphs.c

Source group: `group-022354-6d819828371b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/glamor/glamor.c`
- **Purpose:** Core glamor lifecycle and non-draw helpers: init/teardown, pixmap/FBO setup, format table, screen hook wiring, DRI3/export gates.
- **Important symbols/config:** `glamor_init`, `glamor_close_screen`, `glamor_create_pixmap`, `glamor_set_pixmap_texture`, `glamor_setup_formats`, `glamor_add_format`, `glamor_enable_dri3`, `GLAMOR_USE_EGL_SCREEN`, `GLAMOR_NO_DRI3`, `GLAMOR_DEBUG`.
- **Dependencies:** Xorg screen/pixmap private keys (`dixRegisterPrivateKey`), fb fallback (`fbCreatePixmap/fbDestroyPixmap`), epoxy capability checks, GL debug callbacks, Render `PictureScreen`.
- **Integration role:** Central orchestrator that installs glamor wrappers into `Screen`/`PictureScreen` ops, chooses accelerated vs fb paths per pixmap/format, and exposes pixmap export/import readiness to DRI3/EGL layers.
- **Risks:** Heavy runtime behavior depends on extension detection and driver quirks; many fallback branches can silently change performance. `glamor_shareable_fd_from_pixmap` temporarily mutates `usage_hint` (state-sensitive). FBO/format mismatches on GLES are guarded but still complex.
- **Study notes:** Start here to understand feature gating and hook replacement order; then trace into `glamor_fbo.c`, `glamor_egl.c`, and draw-path files.

### `sources/graphics/xserver/glamor/glamor.h`
- **Purpose:** Public glamor API/ABI surface for DDX and related modules.
- **Important symbols/config:** `glamor_pixmap_type_t`, init/close APIs, pixmap import/export APIs (`glamor_fds_from_pixmap`, `glamor_pixmap_from_fds`), flags/macros (`GLAMOR_USE_EGL_SCREEN`, `GLAMOR_CREATE_*`).
- **Dependencies:** Xorg core types (`ScreenPtr`, `PixmapPtr`, `PicturePtr`), GBM/EGL-forward declarations.
- **Integration role:** Contract between glamor core and drivers/modules (modesetting, Xwayland, GLX provider glue).
- **Risks:** Some APIs are explicitly “DDX should not call”; misuse can create lifecycle/export bugs.
- **Study notes:** Keep alongside `glamor.c` to map exported API to actual implementation and capability conditions.

### `sources/graphics/xserver/glamor/glamor_addtraps.c`
- **Purpose:** Minimal `AddTraps` implementation with CPU fallback.
- **Important symbols/config:** `glamor_add_traps`, `glamor_prepare_access_picture`, `fbAddTraps`.
- **Dependencies:** glamor access synchronization helpers + fb software path.
- **Integration role:** Installed into Render hooks in `glamor_init`.
- **Risks:** Always CPU path after mapping; no GL acceleration here.
- **Study notes:** Good example of “prepare access -> fb op -> finish access” fallback idiom.

### `sources/graphics/xserver/glamor/glamor_composite_glyphs.c`
- **Purpose:** Accelerated Render glyph compositing via atlas caching and shader pipelines.
- **Important symbols/config:** glyph private key, `glamor_glyph_atlas`, `glamor_composite_glyphs`, `glamor_glyphs_flush`, facet variants (`_130`, `_120`, `_gles2`, `_es300`), `DEFAULT_ATLAS_DIM`.
- **Dependencies:** Render glyph/picture structures, glamor program system, VBO utilities, texture upload helpers.
- **Integration role:** High-impact text rendering path; batches glyphs, caches glyph bitmaps in atlas pixmaps, falls back per-glyph to `glamor_composite` when needed.
- **Risks:** Atlas churn/eviction can hurt performance; mixed glyph formats force flushes; correctness depends on serial tracking and clip/scissor loops.
- **Study notes:** Trace the queue/flush boundary logic and atlas serial invalidation; this is a key perf hotspot.

### `sources/graphics/xserver/glamor/glamor_compositerects.c`
- **Purpose:** Acceleration for Render `CompositeRects` with region clipping and op simplification.
- **Important symbols/config:** `_pixman_region_init_clipped_rectangles`, `glamor_composite_rectangles`, op rewrites for alpha/color edge cases.
- **Dependencies:** pixman regions, mi/fb Render helpers, glamor solid/composite helpers, Damage tracking.
- **Integration role:** Fast path for filled rectangle compositing; falls back to `miCompositeRects` when unsupported.
- **Risks:** Many semantic rewrites by op/alpha values; incorrect assumptions here would create subtle blending regressions.
- **Study notes:** Focus on clip-region construction and the `PictOpSrc/Clear` direct solid path vs generic composite path.

### `sources/graphics/xserver/glamor/glamor_context.h`
- **Purpose:** Small context abstraction for `make_current`.
- **Important symbols/config:** `struct glamor_context { EGLDisplay, EGLContext, EGLSurface, make_current }`.
- **Dependencies:** epoxy EGL types.
- **Integration role:** Lets glamor core call context switch via function pointer, currently backed by EGL.
- **Risks:** Thin abstraction; assumes EGL-centric fields even though comments mention potential non-EGL backends.
- **Study notes:** Read with `glamor_egl_screen_init` to see how callback is wired.

### `sources/graphics/xserver/glamor/glamor_copy.c`
- **Purpose:** Implements CopyArea/CopyPlane across CPU/GPU combinations with multiple acceleration paths.
- **Important symbols/config:** `glamor_copy_gl`, `glamor_copy_fbo_fbo_draw`, `glamor_copy_fbo_fbo_temp`, `glamor_copy_needs_temp`, `glamor_copy_bail`, copy shaders/facets.
- **Dependencies:** glamor program/VBO pipeline, fb copy helpers, NV/MESA extension checks (`GL_NV_texture_barrier`, tile raster order).
- **Integration role:** Core X copy primitive backend used by `miDoCopy` wrappers (`glamor_copy_area`, `glamor_copy_plane`) and window copy.
- **Risks:** Self-copy overlap handling is delicate; wrong temp/barrier choice can produce undefined reads. Planemask/ALU restrictions force fallback.
- **Study notes:** Understand dispatch matrix: FBO->FBO, CPU->FBO, FBO->CPU, then software bailout.

### `sources/graphics/xserver/glamor/glamor_core.c`
- **Purpose:** GC wiring, shader compile/link utilities, stipple/dash cache invalidation, bitmap region conversion.
- **Important symbols/config:** `glamor_gc_ops`, `glamor_validate_gc`, `glamor_create_gc`, `glamor_destroy_gc`, `glamor_compile_glsl_prog`, `glamor_link_glsl_prog`.
- **Dependencies:** fb/mi GC stack, Damage API, GL shader APIs.
- **Integration role:** Bridges X GC pipeline to glamor ops and keeps fb expectations satisfied when pixmap memory access is needed.
- **Risks:** GC state transitions are easy to break; stipple/dash damage tracking must stay consistent to avoid stale cached pixmaps.
- **Study notes:** Key file for “how glamor attaches into core X drawing semantics.”

### `sources/graphics/xserver/glamor/glamor_dash.c`
- **Purpose:** Accelerated dashed line rendering using dash-pattern texture + shaders.
- **Important symbols/config:** `glamor_get_dash_pixmap`, `glamor_dash_setup`, `glamor_poly_lines_dash_gl`, `glamor_poly_segment_dash_gl`, facets for on/off and double dash.
- **Dependencies:** GC dash metadata, glamor program framework, VBO/scissor rendering.
- **Integration role:** Specialized line-style path used by line drawing code when constraints permit (lineWidth=0, supported styles).
- **Risks:** Only supports specific styles/conditions; otherwise fallback. Dash texture generation relies on correct GC scratch operations.
- **Study notes:** Compare with non-dashed line paths to see how dash distance (`primitive.z`) is encoded.

### `sources/graphics/xserver/glamor/glamor_debug.h`
- **Purpose:** Debug/fallback logging macros and panic helper.
- **Important symbols/config:** `glamor_debug_level`, `glamor_fallback`, `GLAMOR_DEBUG_*`, `GLAMOR_PANIC`.
- **Dependencies:** Xorg logging APIs.
- **Integration role:** Centralized lightweight diagnostics used throughout glamor.
- **Risks:** `DEBUGF` compiled out by default; useful traces require local macro change or runtime debug level for fallback macro.
- **Study notes:** `GLAMOR_DEBUG` env var is parsed in `glamor.c`.

### `sources/graphics/xserver/glamor/glamor_egl.c`
- **Purpose:** EGL/GBM backend: context creation, pixmap import/export, DRI3 integration, GLX provider bootstrap, screen lifecycle hooks.
- **Important symbols/config:** `glamor_egl_init`, `glamor_egl_screen_init`, `glamor_make_pixmap_exportable`, `glamor_egl_fds_from_pixmap`, `glamor_pixmap_from_fds`, `glamor_dri3_info`, options `RenderingAPI`/`GlxVendorLibrary`.
- **Dependencies:** EGL/GBM/DRM (`drmPrimeHandleToFD`, gbm_bo import/export), DRI3, xf86 module hooks, glamor core pixmap/FBO helpers.
- **Integration role:** Hardware interop spine between X pixmaps and dma-buf/GBM/EGL image resources; also installs DRI3 and GLX provider behavior.
- **Risks:** Many extension/driver-dependent branches; exportability may require buffer reallocation/copy; auth/open-client flow is security-sensitive.
- **Study notes:** Follow initialization path: `glamor_egl_init` -> `glamor_init(...GLAMOR_USE_EGL_SCREEN)` -> `glamor_egl_screen_init`.

### `sources/graphics/xserver/glamor/glamor_egl.h`
- **Purpose:** EGL utility header, primarily robust display acquisition.
- **Important symbols/config:** `glamor_egl_get_display` with EXT-platform fallback.
- **Dependencies:** epoxy GL/EGL and local extension token header.
- **Integration role:** Avoids brittle direct EGL platform calls across epoxy/EGL version differences.
- **Risks:** Relies on extension probing behavior; fallback to `eglGetDisplay` may reduce platform specificity.
- **Study notes:** Read comments; they capture compatibility rationale clearly.

### `sources/graphics/xserver/glamor/glamor_egl_ext.h`
- **Purpose:** Local definitions for EGL dma-buf extension tokens/types when headers are missing.
- **Important symbols/config:** `EGL_LINUX_DMA_BUF_EXT`, plane/modifier tokens, `PFNEGLQUERYDMABUFFORMATS*` types.
- **Dependencies:** EGL base headers.
- **Integration role:** Compile-time portability shim used by import/export code.
- **Risks:** Token drift risk if platform headers diverge, though values are standard.
- **Study notes:** Pure compatibility layer; no runtime logic.

### `sources/graphics/xserver/glamor/glamor_eglmodule.c`
- **Purpose:** Xorg module metadata entrypoint for `glamoregl`.
- **Important symbols/config:** `XF86ModuleVersionInfo VersRec`, `glamoreglModuleData`.
- **Dependencies:** xf86 module ABI headers/macros.
- **Integration role:** Enables module loading/versioning in Xorg.
- **Risks:** ABI/version mismatch issues if server/module expectations diverge.
- **Study notes:** Administrative/packaging file; not runtime rendering logic.

### `sources/graphics/xserver/glamor/glamor_fbo.c`
- **Purpose:** FBO/texture allocation, attachment, lifecycle, large-pixmap tiling, clear, ensure/destroy utilities.
- **Important symbols/config:** `glamor_create_fbo`, `glamor_create_fbo_array`, `glamor_pixmap_ensure_fbo`, `glamor_pixmap_clear_fbo`, `_glamor_create_tex`, `glamor_pixmap_attach_fbo`.
- **Dependencies:** GL texture/FBO APIs, glamor pixmap private metadata/tiling boxes.
- **Integration role:** Core storage backend used by almost every accelerated path.
- **Risks:** OOM handling is explicit but performance degrades; large pixmap tiling complexity increases risk of coordinate/box bugs.
- **Study notes:** Understand `GLAMOR_CREATE_FBO_NO_FBO` vs full FBO creation; attachment state drives many higher-level branches.

### `sources/graphics/xserver/glamor/glamor_font.c`
- **Purpose:** Font texture realization/caching per screen for glyph rendering paths requiring GLSL integer support.
- **Important symbols/config:** `glamor_font_get`, `glamor_font_init`, `glamor_unrealize_font`, per-font private array keyed by screen.
- **Dependencies:** libxfont2 glyph APIs, GL texture upload (`GL_R8UI`), X font lifecycle hooks.
- **Integration role:** Supplies packed glyph texture data for accelerated text rendering paths.
- **Risks:** Large font textures may exceed `max_fbo_size` and force fallback; memory allocation and OOM checks are critical.
- **Study notes:** Layout packs rows in two-column blocks to fit height constraints; default-char handling is explicit.

### `sources/graphics/xserver/glamor/glamor_font.h`
- **Purpose:** Font-cache structure/API declarations.
- **Important symbols/config:** `glamor_font_t` fields (`texture_id`, glyph dimensions, default glyph metadata), `glamor_font_get/init`.
- **Dependencies:** X/GL types.
- **Integration role:** Shared contract for font-related codepaths.
- **Risks:** Header declares `glamor_fini_glyph_shader` but implementation is not shown here; verify cross-file consistency.
- **Study notes:** Keep with `glamor_font.c` and glyph rendering files.

### `sources/graphics/xserver/glamor/glamor_glx_provider.c`
- **Purpose:** GLX provider backed by glamor/EGL capabilities; mirrors EGL configs into GLX fbconfigs.
- **Important symbols/config:** `egl_screen_probe`, `translate_eglconfig`, `egl_mirror_configs`, `glamor_provider`.
- **Dependencies:** GLX server internals, EGL config queries, composite/extension wiring.
- **Integration role:** Gives X server GLX visuals/features matching actual EGL driver capabilities instead of swrast defaults.
- **Risks:** Config translation assumptions (masks/types/sRGB heuristics) can expose mismatched visuals if driver behavior differs.
- **Study notes:** Important for Xwayland/GLX capability correctness; inspect duplicate-for-composite filtering logic.

### `sources/graphics/xserver/glamor/glamor_glx_provider.h`
- **Purpose:** Minimal declaration of exported GLX provider under `GLXEXT`.
- **Important symbols/config:** `extern __GLXprovider glamor_provider`.
- **Dependencies:** GLX extinit headers.
- **Integration role:** Header bridge for provider registration sites.
- **Risks:** Mostly none; compile-guarded.
- **Study notes:** Companion to `glamor_glx_provider.c`.

### `sources/graphics/xserver/glamor/glamor_glyphblt.c`
- **Purpose:** Accelerated core-font glyph blit and `PushPixels` using point rendering shaders, with mi fallback.
- **Important symbols/config:** `glamor_poly_glyph_blt_gl`, `glamor_push_pixels_gl`, `glamor_facet_poly_glyph_blt`.
- **Dependencies:** font glyph bit extraction macros, clip checks, glamor fill program setup, VBO helpers.
- **Integration role:** Handles non-Render text/bitmap operations in core GC pathways.
- **Risks:** Per-pixel point emission is expensive for dense glyphs/bitmaps; relies on clip point tests and coordinate translation correctness.
- **Study notes:** Distinct from atlas-based Render glyph path (`glamor_composite_glyphs.c`); useful contrast between core and Render text acceleration.

