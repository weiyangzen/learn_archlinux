# Research: sources/graphics/xserver/glamor/glamor_largepixmap.c

Source group: `group-022355-a85abd018b1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/glamor/glamor_gradient.c`
- **Purpose:** GPU-accelerated generation of linear/radial gradient pictures by rendering a full-rect into a destination pixmap with dynamically built GLSL shaders.
- **Important symbols/config:** `LINEAR_SMALL_STOPS`, `LINEAR_LARGE_STOPS`, `RADIAL_*`; shader builders `_glamor_create_linear_gradient_program`, `_glamor_create_radial_gradient_program`; entry points `glamor_generate_*_gradient_picture`; stop preprocessing `_glamor_gradient_set_stops`; transform conversion `_glamor_gradient_convert_trans_matrix`.
- **Dependencies:** OpenGL program/uniform APIs, pixman fixed-point + repeat semantics, X Render `PicturePtr`/source gradient structs, glamor VBO helpers.
- **Integration role:** Used by glamor render path to materialize gradient source pictures as GL textures/FBO-backed pixmaps before compositing.
- **Risks:** Complex numeric branches (`A_value≈0`, discriminant `<0`, stop delta guards) can diverge from CPU pixman edge behavior; many uniforms increase driver sensitivity. Two likely copy/paste defects: radial dynamic-program creation references `linear.nstops`, and a radial small-stop branch checks `linear.nstops` instead of `radial.nstops`.
- **Study notes:** Verify gradient parity with pixman for repeat modes (`NONE/NORMAL/REFLECT/PAD`) and transformed gradients; focus tests on stop-count boundaries (8, 18, >18).

## `sources/graphics/xserver/glamor/glamor_image.c`
- **Purpose:** Fast-path `PutImage`/`GetImage` for FBO-backed drawables, with fb fallback.
- **Important symbols/config:** `glamor_put_image_gl`, `glamor_get_image_gl`, fallback helpers; only `ZPixmap` is accelerated (plus `XYPixmap` depth-1 normalization case).
- **Dependencies:** region clipping/intersection, drawable-to-pixmap deltas, upload/download helpers in `glamor_transfer`.
- **Integration role:** Hooks into core drawable image read/write ops; keeps common SHM/image paths on GPU when possible.
- **Risks:** Non-`ZPixmap`, non-solid planemask, non-`GXcopy`, or missing FBO force fallback; partial plane mask readback does post-mask on CPU, so correctness depends on `FbStip` sizing assumptions.
- **Study notes:** Good area for profiling fallback frequency under toolkits using unusual image formats.

## `sources/graphics/xserver/glamor/glamor_largepixmap.c`
- **Purpose:** Region clipping, repeat/reflect handling, transform-aware source region derivation, and composite orchestration for pixmaps split across multiple FBO tiles.
- **Important symbols/config:** `__glamor_compute_clipped_regions`, `glamor_compute_clipped_regions_ext`, `_glamor_compute_clipped_regions`, `glamor_compute_transform_clipped_regions`, `glamor_merge_clipped_regions`, `glamor_composite_largepixmap_region`.
- **Dependencies:** X region APIs, pixman transforms, glamor copy/composite paths, large-pixmap metadata (`block_w/h`, `box_array`, `fbo_array`).
- **Integration role:** Critical backbone for correctness/performance when texture size limits require tiled pixmaps; bridges normal composite logic to multi-FBO reality.
- **Risks:** High algorithmic complexity and many coordinate translations/modulus/reflection branches; potential overflow is acknowledged in comments; temporary merged FBO lifecycle is delicate.
- **Study notes:** Trace one op end-to-end for each repeat mode (`None/Normal/Reflect/Pad`) with and without transforms; this file is primary for subtle clipping bugs.

## `sources/graphics/xserver/glamor/glamor_lines.c`
- **Purpose:** GL acceleration for `PolyLines` (solid and dashed routing), with CPU fallback.
- **Important symbols/config:** `glamor_poly_lines_solid_gl`, `glamor_poly_lines_gl`, facet `glamor_facet_poly_lines`; cap-style handling via `add_last`.
- **Dependencies:** glamor program/fill pipeline, VBO upload, clip-region scissor loops, dash implementation in `glamor_dash`.
- **Integration role:** Replaces `miPolylines` when line width/style/state are GPU-compatible.
- **Risks:** Only zero-width lines accelerated; heavy per-clip-box scissored draws can be costly for fragmented clip regions.
- **Study notes:** Compare behavior for `CoordModePrevious`, `CapNotLast`, and dashed double-dash tiled cases.

## `sources/graphics/xserver/glamor/glamor_picture.c`
- **Purpose:** Uploads GLAMOR_MEMORY pixmap-backed Render pictures into temporary GL textures with required format conversion/swizzle.
- **Important symbols/config:** `glamor_get_tex_format_type_from_pictformat`, `glamor_get_converted_image`, `glamor_upload_picture_to_texture`; endian-aware swizzle logic.
- **Dependencies:** pixman image conversion/composite, GL texture upload APIs, glamor format table (`glamor_priv->formats[]`), texture swizzle capability.
- **Integration role:** Prevents expensive full software fallback for Render ops involving CPU-memory pixmaps (common in SHM-heavy clients).
- **Risks:** Unsupported formats on GLES return failure; lack of texture-swizzle extension blocks some uploads; GL OOM handling is guarded but still a runtime failure mode.
- **Study notes:** Validate format matrix across GL vs GLES and big-endian paths; this is compatibility-critical.

## `sources/graphics/xserver/glamor/glamor_pixmap.c`
- **Purpose:** Core pixmap/drawable helpers: drawable delta computation, destination FBO binding, planemask/ALU setup.
- **Important symbols/config:** `glamor_get_drawable_deltas`, `glamor_set_destination_pixmap_*`, `glamor_set_planemask`, `glamor_set_alu`.
- **Dependencies:** drawable/window geometry semantics, GL framebuffer/viewport and logic-op state.
- **Integration role:** Shared utility layer used by most rendering paths before issuing GL draws.
- **Risks:** ALU support differs for GLES vs desktop GL; mixed-depth (24-in-32) paths restrict certain logic ops.
- **Study notes:** If a render path “mysteriously falls back,” ALU/planemask gating here is a common root cause.

## `sources/graphics/xserver/glamor/glamor_points.c`
- **Purpose:** GL acceleration for `PolyPoint`, otherwise fallback to `miPolyPoint`.
- **Important symbols/config:** facet `glamor_facet_point`; `glamor_poly_point_gl` builds/uses `point_prog` and draws `GL_POINTS`.
- **Dependencies:** glamor shader/program pipeline, VBO, clip scissor per composite clip box.
- **Integration role:** Lightweight primitive path analogous to lines/rects acceleration.
- **Risks:** Assumes 1-pixel point size semantics (`GLAMOR_DEFAULT_POINT_SIZE` on ES); large clip fragmentation increases draw-call count.
- **Study notes:** Confirm coordinate-mode accumulation and clipping parity against `miPolyPoint`.

## `sources/graphics/xserver/glamor/glamor_prepare.c`
- **Purpose:** CPU-access preparation/finalization for GPU-backed drawables (download to PBO/system memory, optional re-upload after writes).
- **Important symbols/config:** `glamor_prep_drawable_box`, `glamor_prepare_access*`, `glamor_finish_access`, region tracking via `prepare_region`.
- **Dependencies:** GL PBO mapping (`GL_PIXEL_PACK/UNPACK_BUFFER`), transfer helpers, region arithmetic.
- **Integration role:** Enables fb/mi fallback code to safely operate on GPU pixmaps.
- **Risks:** Remap/partial-region semantics are subtle; writable remap conflict is fatal; depth-24-in-32 special-casing changes mapping behavior.
- **Study notes:** Essential for debugging fallback correctness and data coherency issues between GL and CPU paths.

## `sources/graphics/xserver/glamor/glamor_prepare.h`
- **Purpose:** Public internal interface for prepare/finish access on drawables, pictures, and GCs.
- **Important symbols/config:** declarations for `glamor_prepare_access*` and `glamor_finish_access*`.
- **Dependencies:** types from glamor/X server core headers.
- **Integration role:** Contract used across acceleration and fallback code.
- **Risks:** API itself is simple; correctness depends on all callers pairing prepare/finish.
- **Study notes:** Use as entry map when tracing fallback transitions.

## `sources/graphics/xserver/glamor/glamor_priv.h`
- **Purpose:** Central private header defining glamor core types, feature flags, shader enums, pixmap/FBO structures, and cross-module APIs.
- **Important symbols/config:** `glamor_screen_private`, `glamor_pixmap_private`, `glamor_program` integration fields, gradient program caches, format table, function prototypes for most subsystems.
- **Dependencies:** Xorg internals, pixman/Render types, epoxy GL/EGL, misc utility headers.
- **Integration role:** Primary glue contract for the entire glamor subsystem.
- **Risks:** High coupling; small struct/prototype changes can ripple broadly. Feature flags (GLES/core profile/extensions) drive many behavior branches.
- **Study notes:** Best single file to understand subsystem architecture and shared state.

## `sources/graphics/xserver/glamor/glamor_program.c`
- **Purpose:** Shader-program construction/use framework based on composable facets (primitive + fill/source), plus Render blend/program selection logic.
- **Important symbols/config:** facet definitions (`solid/tile/stipple/...`), templates `vs_template`/`fs_template`, `glamor_build_program`, `glamor_use_program*`, `glamor_setup_program_render`, blend table `composite_op_info`.
- **Dependencies:** GL shader compilation/linking helpers, glamor transform macros, Render op semantics, component-alpha handling.
- **Integration role:** Reused by points/lines/rects/text/render composite paths to avoid bespoke shader code per primitive.
- **Risks:** Version/extension negotiation (GLSL 120/130/ES 100/300) is complex; component-alpha dual-pass/dual-blend paths are easy to regress.
- **Study notes:** Key file for understanding how high-level X render/fill states map into concrete GLSL variants.

## `sources/graphics/xserver/glamor/glamor_program.h`
- **Purpose:** Types and API for the facet-driven program system.
- **Important symbols/config:** enums for locations/alpha/source, `glamor_facet`, `glamor_program`, `glamor_program_fill`, `glamor_program_render`, setup/use prototypes.
- **Dependencies:** X/GL types plus glamor core types.
- **Integration role:** Shared interface consumed by multiple draw modules.
- **Risks:** Enum/value mismatches with `program.c` or caller assumptions can break shader uniform binding logic.
- **Study notes:** Read with `program.c` to map declarations to runtime behavior.

## `sources/graphics/xserver/glamor/glamor_rects.c`
- **Purpose:** Accelerated `PolyFillRect` path with modern instanced rendering on GLSL-int-capable drivers, legacy vertex expansion fallback otherwise.
- **Important symbols/config:** facets `glamor_facet_polyfillrect_130` / `_120`, `glamor_poly_fill_rect_gl`, fallback `fbPolyFillRect`.
- **Dependencies:** glamor program/fill system, VBO management, scissor clipping, transform matrix setup.
- **Integration role:** High-frequency primitive path; major contributor to 2D fill performance.
- **Risks:** Two shader paths increase maintenance burden; per-clip-box scissor loops and bounds optimization heuristics may affect performance edge cases.
- **Study notes:** Validate both shader capability paths and ensure `glVertexAttribDivisor` state is always restored on exit.

