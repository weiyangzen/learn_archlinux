# Research: sources/graphics/wlroots/render/drm_syncobj_merger.c

Source group: `group-022301-b6646f55d64d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/wlroots/render/color.c`
- Purpose: Core color-management math and transform runtime: construct/evaluate color transform nodes (inverse EOTF, LUT, matrix, pipeline), compose pipelines, and compute primaries conversion matrices/luminance defaults.
- Important symbols/configuration: `wlr_color_transform_*` constructors/refcount/eval, `color_transform_compose`, `wlr_color_primaries_to_xyz`, `wlr_color_primaries_transform_absolute_colorimetric`, transfer evaluators (`sRGB`, `ST2084 PQ`, `BT1886`), named primaries (`sRGB`, `BT.2020`).
- Dependencies: internal `render/color.h` (type variants + LCMS hooks), `util/matrix.h` (`matrix_invert`, `wlr_matrix_multiply`), Wayland container macros/addons, libc math/memory.
- Integration role: canonical transform abstraction used by render pipeline and optional LCMS2 backend; also exposes color-space conversion helpers likely reused by HDR/ICC paths.
- Risks: heavy `assert`/`abort` on unexpected enums/types; LUT path has no explicit `dim > 0` guard (potential invalid math if misused); no clamping for many transfer inputs except PQ; reference counting is manual and error-prone if callers mismanage ownership.
- Study notes: trace callers of `color_transform_compose` and LUT constructors to confirm `dim` invariants and whether transforms are user-controlled or compositor-internal only.

## FILE: `sources/graphics/wlroots/render/color_fallback.c`
- Purpose: Build-time fallback when LCMS2/color-management is unavailable.
- Important symbols/configuration: `wlr_color_transform_init_linear_to_icc` logs hard failure and returns `NULL`; LCMS2 helper entry points abort if reached.
- Dependencies: `wlr/util/log.h`, shared `render/color.h` ABI.
- Integration role: keeps symbol surface identical across builds while disabling ICC transforms cleanly at creation time.
- Risks: any accidental runtime path into `color_transform_lcms2_*` is fatal (`abort`), so type dispatch correctness is critical.
- Study notes: verify all LCMS2 transform creation sites check for `NULL` and degrade behavior.

## FILE: `sources/graphics/wlroots/render/color_lcms2.c`
- Purpose: LCMS2-backed implementation of linear-sRGB-to-ICC display transform.
- Important symbols/configuration: private `wlr_color_transform_lcms2 { ctx, lcms }`, `wlr_color_transform_init_linear_to_icc`, `color_transform_lcms2_eval/finish/from_base`; intent is `INTENT_RELATIVE_COLORIMETRIC`.
- Dependencies: `lcms2`, wlroots logging, base color transform framework.
- Integration role: optional high-fidelity ICC conversion node used as `COLOR_TRANSFORM_LCMS2` in shared evaluator/destroy paths.
- Risks: strict ICC class requirement (`Display` only); many failure branches but overall cleanup is careful; behavior/quality depends on ICC profile correctness.
- Study notes: compare this intent/tone-curve setup with compositor expectations for perceptual vs colorimetric mapping.

## FILE: `sources/graphics/wlroots/render/dmabuf.c`
- Purpose: Utility lifecycle helpers for `wlr_dmabuf_attributes`.
- Important symbols/configuration: `wlr_dmabuf_attributes_finish` closes plane FDs; `wlr_dmabuf_attributes_copy` duplicates FDs with `F_DUPFD_CLOEXEC`.
- Dependencies: libc fd ops (`close`, `fcntl`), wlroots logging.
- Integration role: safe ownership transfer/copy primitives for DMA-BUF metadata across renderer/allocator/protocol paths.
- Risks: assumes `n_planes` and FD array are valid; partial-copy failure path is handled.
- Study notes: confirm all `wlr_buffer_get_dmabuf` consumers pair with `_finish` when they own duplicated FDs.

## FILE: `sources/graphics/wlroots/render/dmabuf_fallback.c`
- Purpose: Non-Linux-or-missing-ioctl fallback for DMA-BUF sync_file import/export helpers.
- Important symbols/configuration: `dmabuf_check_sync_file_import_export` false; import/export log unavailability.
- Dependencies: wlroots logging + shared internal dmabuf header.
- Integration role: compile-time stub selected by Meson when required kernel header/define is unavailable.
- Risks: `dmabuf_export_sync_file` returns `false` (integer `0`) instead of `-1`; callers expecting `-1` failure may treat `0` as a valid FD.
- Study notes: audit callers for strict `== -1` checks (not generic `< 0`) and consider normalizing fallback return semantics.

## FILE: `sources/graphics/wlroots/render/dmabuf_linux.c`
- Purpose: Linux implementation for sync_file import/export ioctls on DMA-BUF FDs.
- Important symbols/configuration: kernel-version gate in `dmabuf_check_sync_file_import_export`; ioctl wrappers `dmabuf_import_sync_file` and `dmabuf_export_sync_file`.
- Dependencies: Linux `dma-buf.h`, libdrm `drmIoctl`, `uname`, wlroots logging.
- Integration role: enables explicit sync interop between DMA-BUF fences and renderer timeline logic.
- Risks: version-based feature detection is heuristic; parsing `uname.release` is fragile across unusual version strings; ioctl `ENOTTY` downgraded to debug (can mask misconfiguration).
- Study notes: check where `dmabuf_check_sync_file_import_export` is consumed and whether runtime probing could replace version heuristics.

## FILE: `sources/graphics/wlroots/render/drm_format_set.c`
- Purpose: Dynamic set/map utilities for DRM format + modifier capabilities with add/remove/copy/intersect/union operations.
- Important symbols/configuration: `wlr_drm_format{,_set}_*`, internal `format_set_get`, `drm_format_set_extend`; geometric growth via realloc.
- Dependencies: DRM fourcc constants, wlroots logging, internal/public format-set headers.
- Integration role: central capability representation reused by EGL renderer, backend negotiation, allocator/swapchain compatibility checks.
- Risks: operations are O(n²) in intersections/unions (likely acceptable for small sets); `wlr_drm_format_set_intersect` returns false when intersection empty (semantic “no compat” vs “error” conflation).
- Study notes: inspect higher-level callers to ensure they interpret “false” from intersect as incompatibility, not allocation failure only.

## FILE: `sources/graphics/wlroots/render/drm_syncobj.c`
- Purpose: Timeline syncobj abstraction around libdrm APIs, including import/export, transfer, wait/check/signal, and event-loop waiter integration.
- Important symbols/configuration: `wlr_drm_syncobj_timeline_*`, refcounted `timeline_create`, `wlr_drm_syncobj_timeline_waiter_init/finish`.
- Dependencies: libdrm syncobj APIs, Wayland event loop, optional `eventfd` (`HAVE_EVENTFD`), wlroots addons/logging.
- Integration role: core explicit-sync primitive bridging renderer completion/fence tracking and async callbacks.
- Risks: heavy reliance on kernel/libdrm feature support; waiter callback always fires even on fd error paths; destruction ignores `drmSyncobjDestroy` return.
- Study notes: follow lifecycle of waiter objects in users to ensure callbacks tolerate error-triggered completion.

## FILE: `sources/graphics/wlroots/render/drm_syncobj_merger.c`
- Purpose: Aggregate multiple sync sources (timelines, sync_file FDs, DMA-BUF plane fences) into one destination timeline point.
- Important symbols/configuration: `wlr_drm_syncobj_merger_create/ref/unref`, `wlr_drm_syncobj_merger_add`, `_add_sync_file`, `_add_dmabuf`; optional `SYNC_IOC_MERGE` via `HAVE_LINUX_SYNC_FILE`.
- Dependencies: syncobj API, Linux sync_file ioctl (optional), internal dmabuf helpers, Wayland event loop, buffer dmabuf export.
- Integration role: synchronization fan-in utility for render submission/compose paths needing one completion point from multiple producers.
- Risks: behavior diverges significantly when sync_file support missing (logs + failure); async waiter/poll paths increase lifetime complexity; potential FD ownership pitfalls depend on `wlr_buffer_get_dmabuf` contract.
- Study notes: verify all FD ownership/cleanup paths, especially DMA-BUF fallback polling branch and merger failure early-returns.

## FILE: `sources/graphics/wlroots/render/egl.c`
- Purpose: EGL backend bootstrap and utilities: extension discovery, display/context creation, DMA-BUF format/modifier probing, image/sync helpers, DRM FD duplication.
- Important symbols/configuration: `wlr_egl_create_with_drm_fd`, `wlr_egl_create_with_context`, `wlr_egl_destroy`, `wlr_egl_create_image_from_dmabuf`, `wlr_egl_create_sync`, env flags `WLR_EGL_NO_MODIFIERS` and `WLR_RENDERER_ALLOW_SOFTWARE`.
- Dependencies: EGL/EGLEXT, GBM, libdrm, wlroots drm_format_set, env parser/logging.
- Integration role: foundational GPU interop layer for GLES2 renderer and DMA-BUF import/export capability publication.
- Risks: missing proc after advertised extension triggers `abort` (`load_egl_proc`); extension-dependent behavior matrix is complex; fallback assumptions (e.g., implicit/linear modifiers, fallback formats) may over-report support on quirky drivers.
- Study notes: map which renderer paths consume `dmabuf_texture_formats` vs `dmabuf_render_formats`, and validate software-rendering gating expectations.

## FILE: `sources/graphics/wlroots/render/meson.build`
- Purpose: Build orchestration for render subsystem sources/features.
- Important symbols/configuration: renderer option resolution (`auto`/`gles2`/`vulkan`), conditional inclusion of `dmabuf_linux.c` vs fallback, feature defines `HAVE_EVENTFD`/`HAVE_LINUX_SYNC_FILE`, optional `lcms2` selection via `color-management`.
- Dependencies: Meson options/dependencies (`egl`, `gbm`, `lcms2`), subdirs (`gles2`, `vulkan`, `pixman`, `allocator`).
- Integration role: compile-time capability matrix that controls which runtime code paths even exist.
- Risks: behavior differences across builds can be substantial (color management, explicit sync, EGL presence); debugging must account for selected source variants.
- Study notes: when triaging runtime issues, capture build options and generated `config.h`/feature flags first.

## FILE: `sources/graphics/wlroots/render/pass.c`
- Purpose: Thin generic render-pass API glue with option normalization and sanity checks.
- Important symbols/configuration: `wlr_render_pass_init/submit/add_texture/add_rect`, helpers for default src/dst boxes and alpha.
- Dependencies: render interface types and box helpers.
- Integration role: common frontend used by renderer implementations to receive draw commands consistently.
- Risks: relies on `assert` for bounds validation (debug-time only); no runtime error return for invalid options in release builds.
- Study notes: inspect backend-specific `add_texture`/`add_rect` implementations for additional validation and clipping behavior.

## FILE: `sources/graphics/wlroots/render/pixel_format.c`
- Purpose: Pixel format metadata table and helpers (format conversion, stride validation, alpha/YCbCr classification).
- Important symbols/configuration: `pixel_format_info[]`, `opaque_pixel_formats[]`, `drm_get_pixel_format_info`, `pixel_format_info_min_stride/check_stride`, `pixel_format_has_alpha`, `pixel_format_is_ycbcr`.
- Dependencies: DRM fourcc constants, Wayland SHM enums, wlroots logging.
- Integration role: shared correctness layer for texture upload/readback, buffer validation, and format feature logic.
- Risks: linear-table lookups; unknown formats can propagate `NULL` metadata to callers if unchecked; stride checks rely on caller-supplied dimensions/sign.
- Study notes: audit callers that dereference `drm_get_pixel_format_info` results to ensure NULL-safe handling.

## FILE: `sources/graphics/wlroots/render/swapchain.c`
- Purpose: Fixed-capacity buffer reuse pool backed by allocator, with release-event tracking.
- Important symbols/configuration: `wlr_swapchain_create/destroy/acquire/has_buffer`, slot lifecycle (`slot_acquire`, `slot_reset`, release listener), `WLR_SWAPCHAIN_CAP`.
- Dependencies: allocator API, buffer locking/drop/release events, drm format copy helpers, wlroots logging.
- Integration role: amortizes buffer allocations for repeated rendering targets (e.g., outputs), coordinating availability via buffer release events.
- Risks: allocator destruction mid-lifecycle disables future allocation; capacity exhaustion logs error and fails acquire; correctness depends on release event delivery.
- Study notes: examine call sites for acquire/submit pacing to avoid persistent slot starvation.

## FILE: `sources/graphics/wlroots/render/wlr_renderer.c`
- Purpose: Renderer base object lifecycle, wl_display integration, and backend auto-selection (GLES2/Vulkan/Pixman).
- Important symbols/configuration: `wlr_renderer_init/destroy`, `wlr_renderer_autocreate`, `renderer_autocreate_with_drm_fd`, env controls `WLR_RENDERER`, `WLR_RENDERER_FORCE_SOFTWARE`, `WLR_RENDER_DRM_DEVICE`, `WLR_RENDER_NO_EXPLICIT_SYNC`.
- Dependencies: backend DRM fd discovery, libdrm device enumeration, optional GLES2/Vulkan modules, wl_shm and linux-dmabuf globals.
- Integration role: top-level renderer factory and protocol bootstrap for compositor initialization.
- Risks: selection logic is policy-heavy (e.g., pixman fallback conditions); failures can be silent-ish in `auto` mode (`DEBUG` logging); FD ownership must stay aligned with `own_drm_fd`.
- Study notes: test matrix should include explicit renderer override and forced-software mode to validate fallback behavior.

## FILE: `sources/graphics/wlroots/render/wlr_texture.c`
- Purpose: Renderer-agnostic texture object helpers: lifecycle, construction from pixels/buffer/dmabuf, read/update wrappers.
- Important symbols/configuration: `wlr_texture_from_pixels`, `wlr_texture_from_dmabuf`, `wlr_texture_from_buffer`, `wlr_texture_read_pixels`, `wlr_texture_update_from_buffer`, src-box/data-offset helpers.
- Dependencies: renderer texture impl vtable, pixel format metadata (`drm_get_pixel_format_info`), internal buffer wrappers (`readonly_data_buffer`, `dmabuf_buffer`), pixman damage.
- Integration role: stable API boundary between frontend code and backend-specific texture implementations.
- Risks: `wlr_texture_read_pixel_options_get_data` assumes known format info (no NULL check); update path assumes non-NULL `damage`; strict dimension/extents checks reject mismatched updates.
- Study notes: inspect backend `texture_from_buffer` and `update_from_buffer` implementations for ownership and partial-damage semantics.

