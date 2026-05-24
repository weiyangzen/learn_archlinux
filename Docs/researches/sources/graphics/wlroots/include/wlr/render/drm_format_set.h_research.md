# Research: sources/graphics/wlroots/include/wlr/render/drm_format_set.h

Source group: `group-022293-a66d76c11179`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wlroots/include/wlr/render/allocator.h`
- Purpose: Defines allocator abstraction for creating renderable `wlr_buffer` objects with specific capability/modifier constraints.
- Important symbols/configuration: `struct wlr_allocator_interface`, `wlr_allocator_init`, `wlr_allocator_autocreate`, `wlr_allocator_create_buffer`, `buffer_caps`, `WLR_USE_UNSTABLE`.
- Dependencies: Wayland signals, renderer/backend selection, DRM format descriptor (`wlr_drm_format`), buffer lifecycle (`wlr_buffer_drop`).
- Integration role: Sits between backend/renderer and swapchain/buffer users; selects memory type (shm/DMABUF/VRAM) and enforces format+modifier contract.
- Risks: Modifier handling is strict (must honor provided list, especially `INVALID`/`LINEAR` legacy rules); reference/lifetime mistakes can leak or mis-handle buffers.
- Study notes: Track how `buffer_caps` maps to renderer texture/render format queries and swapchain allocation paths.

### `sources/graphics/wlroots/include/wlr/render/color.h`
- Purpose: Declares color metadata and immutable/refcounted color transform API for transfer, primaries, matrix/LUT/pipeline transforms.
- Important symbols/configuration: enums for primaries/transfer/encoding/range/chroma; `wlr_color_transform_*` constructors, `ref/unref`, `eval`; primaries conversion helpers.
- Dependencies: C std types; used by render-pass texture/output color processing.
- Integration role: Provides canonical color-space plumbing for HDR/YCbCr/ICC workflows across texture sampling and output encoding.
- Risks: Mixed enum semantics (some are bitmask-style values); wrong transfer/primaries assumptions can produce visible color errors.
- Study notes: Follow how `pass.h` fields (`transfer_function`, `primaries`, `color_encoding`, `color_range`, output `color_transform`) are consumed by concrete renderers.

### `sources/graphics/wlroots/include/wlr/render/dmabuf.h`
- Purpose: Represents Linux DMA-BUF planes/metadata and helpers for copy/FD cleanup.
- Important symbols/configuration: `WLR_DMABUF_MAX_PLANES`, `struct wlr_dmabuf_attributes`, `wlr_dmabuf_attributes_finish`, `wlr_dmabuf_attributes_copy`.
- Dependencies: DRM FourCC/modifier ecosystem (documented in comments), Unix FDs.
- Integration role: Common import/export substrate between allocators, textures, renderers, and protocol paths.
- Risks: FD leak/double-close risk without disciplined `finish`; explicit-modifier vs legacy import rules are easy to violate.
- Study notes: Validate all plane arrays against `n_planes`; audit call sites for ownership transfer after `copy`/import.

### `sources/graphics/wlroots/include/wlr/render/drm_format_set.h`
- Purpose: Container API for format+modifier capability sets and set algebra (intersect/union).
- Important symbols/configuration: `struct wlr_drm_format`, `struct wlr_drm_format_set`, `get/add/remove/has`, `intersect`, `union`.
- Dependencies: DRM format/modifier conventions; used by renderer/allocator negotiation.
- Integration role: Core negotiation mechanism for “what can be rendered/sampled/scanned out”.
- Risks: Callers must not depend on internal `capacity`; empty intersection returns failure; implicit-modifier support must be explicitly advertised via `INVALID`.
- Study notes: Map where compositor intersects backend scanout formats with renderer texture/render formats.

### `sources/graphics/wlroots/include/wlr/render/drm_syncobj.h`
- Purpose: Timeline synchronization API over DRM syncobj, including async waiting and sync_file interop.
- Important symbols/configuration: `wlr_drm_syncobj_timeline_*` create/import/ref/unref/export/transfer/check/signal; waiter init/finish; sync_file import/export.
- Dependencies: DRM FD, Wayland event loop (`wl_event_loop`), addon framework (`wlr_addon_set`).
- Integration role: Explicit GPU/producer-consumer synchronization primitive used by render passes and buffer operations.
- Risks: Timeline transfer requires same DRM FD; waiter lifecycle must be finished; export-to-sync_file requires materialized point (no wait-before-signal there).
- Study notes: Correlate with `pass.h` wait/signal timeline fields and renderer `features.timeline` gating.

### `sources/graphics/wlroots/include/wlr/render/egl.h`
- Purpose: Minimal EGL wrapper for wlroots using externally created display/context.
- Important symbols/configuration: `wlr_egl_create_with_context`, `wlr_egl_get_display`, `wlr_egl_get_context`, `EGL_NO_X11`, `EGL_NO_PLATFORM_SPECIFIC_TYPES`, `WLR_USE_UNSTABLE`.
- Dependencies: EGL headers/extensions, Wayland core, pixman, DMABUF/DRM format headers.
- Integration role: Entry point for compositors that want custom EGL init while still using wlroots renderers.
- Risks: Context ownership/state assumptions can conflict with renderer usage if compositor also issues GL directly.
- Study notes: Check how GLES2 renderer consumes `wlr_egl` and manages context save/restore guarantees.

### `sources/graphics/wlroots/include/wlr/render/gles2.h`
- Purpose: Public GLES2 renderer/type-specific interop helpers.
- Important symbols/configuration: `wlr_gles2_renderer_create[_with_drm_fd]`, `get_egl`, `check_ext`, `get_buffer_fbo`, texture attribs (`target`, `tex`, `has_alpha`), type predicates.
- Dependencies: OpenGL ES 2 API, core renderer/texture types.
- Integration role: Hardware renderer backend for common wlroots deployments.
- Risks: EGL context is global state; nested render-pass limitation is explicit and can break incorrect call ordering.
- Study notes: Audit extension checks before using GLES2-specific fast paths.

### `sources/graphics/wlroots/include/wlr/render/interface.h`
- Purpose: Internal vtable contracts and init helpers for renderer/texture/render-pass/timer implementations.
- Important symbols/configuration: `struct wlr_renderer_impl`, `wlr_renderer_init`; `struct wlr_texture_impl`, `wlr_texture_init`; render-pass/timer impl structs and option helper accessors.
- Dependencies: renderer/texture/output/pass/dmabuf types, Wayland, pixman.
- Integration role: Backend implementer seam; concrete renderers (GLES2/Vulkan/Pixman) plug behavior here.
- Risks: ABI/API is unstable; implementers must honor subtle invariants (e.g., non-empty rect box comment).
- Study notes: Read alongside each backend implementation file to see which optional ops are present and feature-gated.

### `sources/graphics/wlroots/include/wlr/render/pass.h`
- Purpose: Public render-pass command interface (begin, enqueue texture/rect ops, submit) plus per-pass options.
- Important symbols/configuration: `wlr_buffer_pass_options` (timer, output color transform, signal timeline), `wlr_render_texture_options` (geometry, alpha, clip, transform, filter, blend, color metadata, wait timeline), `wlr_render_rect_options`.
- Dependencies: pixman regions, color API, box utils, Wayland transforms, syncobj timelines.
- Integration role: Main draw submission surface for compositors using wlroots renderer abstraction.
- Risks: Premultiplied-alpha requirement for colors; many optional-pointer defaults can be misused; timeline options only valid when renderer advertises support.
- Study notes: Verify default semantics (`NULL`/empty boxes) against helper functions in `interface.h`.

### `sources/graphics/wlroots/include/wlr/render/pixman.h`
- Purpose: Software (CPU) renderer API and pixman image extraction helpers.
- Important symbols/configuration: `wlr_pixman_renderer_create`, `wlr_renderer_is_pixman`, `wlr_texture_is_pixman`, `get_buffer_image`, `get_texture_image`.
- Dependencies: pixman and core renderer/texture/buffer types.
- Integration role: Fallback/headless/software rendering path; useful when GPU path unavailable.
- Risks: Performance limitations vs GPU; returned `pixman_image_t*` lifetime tied to underlying wlroots objects.
- Study notes: Check where pixman path is selected (autocreate/env/platform conditions).

### `sources/graphics/wlroots/include/wlr/render/swapchain.h`
- Purpose: Fixed-size multi-buffering helper built on allocator-produced buffers.
- Important symbols/configuration: `WLR_SWAPCHAIN_CAP` (4), `wlr_swapchain_create/destroy/acquire/has_buffer`, slot `acquired` state + release listener.
- Dependencies: allocator, DRM format, Wayland listeners, buffer lock/unlock contract.
- Integration role: Frame pacing/reuse utility between rendering loop and buffer release events.
- Risks: Must `wlr_buffer_unlock` acquired buffers; fixed capacity can stall under long-latency release; allocator destruction invalidates swapchain allocation path.
- Study notes: Inspect release listener flow to understand when slots become reusable.

### `sources/graphics/wlroots/include/wlr/render/vulkan.h`
- Purpose: Vulkan renderer entry points and Vulkan-native texture/image attribute access.
- Important symbols/configuration: `wlr_vk_renderer_create_with_drm_fd`, getters for `VkInstance/PhysicalDevice/Device/queue_family`, texture type checks, `wlr_vk_texture_get_image_attribs`.
- Dependencies: Vulkan core headers and wlroots renderer/texture abstractions.
- Integration role: Alternative hardware renderer backend with explicit Vulkan interop.
- Risks: External users must respect returned image layout/state expectations; DRM FD availability influences creation.
- Study notes: Compare feature parity vs GLES2 (`features.timeline`, color transform support) in implementation.

### `sources/graphics/wlroots/include/wlr/render/wlr_renderer.h`
- Purpose: Core renderer object and backend-agnostic API surface.
- Important symbols/configuration: `struct wlr_renderer` capabilities/events/features; `wlr_renderer_autocreate`, format query, Wayland protocol init helpers, DRM FD getter, destroy, render timer API.
- Dependencies: pass/texture APIs, Wayland display/signals, DRM format set.
- Integration role: Central compositor-facing rendering abstraction used by higher-level output/composition code.
- Risks: `events.lost` requires full renderer recreation; textures are not auto-destroyed with renderer; feature flags must gate advanced usage.
- Study notes: Trace startup sequence: autocreate -> init wl_display/wl_shm -> render loop -> cleanup ordering.

### `sources/graphics/wlroots/include/wlr/render/wlr_texture.h`
- Purpose: Texture abstraction API for creation/import/update/readback/destruction.
- Important symbols/configuration: `struct wlr_texture`, `wlr_texture_read_pixels_options` (format/stride/src_box + wait timeline), `from_pixels`, `from_dmabuf`, `from_buffer`, `update_from_buffer`, `preferred_read_format`.
- Dependencies: pixman damage regions, DMABUF attributes, box geometry, syncobj timeline type.
- Integration role: Bridge from buffer allocation/import to sampling in render passes.
- Risks: DMABUF-backed textures are immutable; updates can fail and require recreate fallback; readback format/stride mistakes can corrupt output.
- Study notes: Check how synchronization (`wait_timeline/wait_point`) is honored in backend-specific read/update paths.

