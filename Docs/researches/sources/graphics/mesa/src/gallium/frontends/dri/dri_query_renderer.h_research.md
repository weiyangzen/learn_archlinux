# Research: sources/graphics/mesa/src/gallium/frontends/dri/dri_query_renderer.h

Source group: `group-021178-036ea21afa10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri2.c`
- **Purpose:** Main Gallium DRI2/DRI3 image+drawable backend: buffer acquisition, texture allocation, dma-buf import/export, image query/map/blit, compression/modifier queries, and screen/drawable init hooks.
- **Important symbols/config:** `dri2_allocate_textures`, `dri2_flush_frontbuffer`, `dri_create_image_from_winsys`, `dri_create_image`, `dri2_from_dma_bufs`, `dri2_query_image*`, `dri_invalidate_drawable`; YUV fallback mappings; option `force_protected_content_check`; `__DRI_IMAGE_USE_*`, `PIPE_BIND_*`, modifier/compression conversion helpers.
- **Dependencies:** Loader image extensions, Gallium `pipe_screen`/`pipe_context`, state tracker (`st_context`), sync/fence fd helpers, format/mapping utilities from `dri_helpers.c`.
- **Integration role:** Implements core DRI image extension behavior used by EGL/GLX loader paths, bridging loader-owned buffers into Gallium resources and synchronizing cross-process rendering.
- **Risks:** Complex YUV/modifier fallback matrix can regress import compatibility; fd/fence lifetime handling is subtle; drawable stamp/texture mask invalidation must stay consistent; MSAA resolve/reuse paths are easy to break.
- **Study notes:** Follow call chain `st_manager_validate_framebuffers -> dri_st_framebuffer_validate -> dri2_allocate_textures`; then inspect dma-buf path `dri2_from_dma_bufs -> dri_create_image_from_winsys`.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_context.c`
- **Purpose:** Creates/destroys DRI contexts and handles make-current/unbind behavior.
- **Important symbols/config:** `dri_create_context`, `dri_destroy_context`, `dri_make_current`, `dri_unbind_context`; flag/attribute validation; options `force_compat_profile`, `mesa_no_error`, `mesa_glthread_driver`, `mesa_glthread_app_profile`, env `mesa_glthread`.
- **Dependencies:** `st_api_create_context`, `st_api_make_current`, HUD hooks, CPU-cap detection (`util_get_cpu_caps`), driconf option cache.
- **Integration role:** Converts DRI/GLX/EGL context attributes to Gallium/ST context flags and enforces threading/current-drawable bookkeeping for frontend callbacks.
- **Risks:** Context flag filtering differs by screen capability (`has_reset_status_query`, protected context); glthread enable logic has multiple precedence layers and can surprise app behavior.
- **Study notes:** Track precedence comments for glthread and error-path mapping from `enum st_context_error` to `__DRI_CTX_ERROR_*`.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_context.h`
- **Purpose:** Declares DRI context structure and lifecycle/current-binding APIs.
- **Important symbols/config:** `struct dri_context` fields (`draw`, `read`, `is_shared_buffer_bound`, `st`, `hud`), creation signature including `thread_safe`.
- **Dependencies:** `dri_util.h` types, HUD context type, forward decls for screen/drawable/ST.
- **Integration role:** Shared contract between DRI utility layer and drawable/image backends.
- **Risks:** `draw/read` and `is_shared_buffer_bound` correctness is critical for front/back flush behavior.
- **Study notes:** Use this header as the ownership map for context-level state touched in `dri_context.c`, `dri_drawable.c`, and `dri2.c`.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_drawable.c`
- **Purpose:** Implements drawable lifecycle, ST framebuffer validation callbacks, flush/throttle logic, and texture-from-pixmap plumbing.
- **Important symbols/config:** `dri_st_framebuffer_validate`, `dri_create_drawable`, `dri_flush`, `notify_before_flush_cb`, `dri_set_tex_buffer2`, `dri_pipe_blit`.
- **Dependencies:** ST frontend drawable API, `dri2_init_drawable`/`drisw_init_drawable`/`kopper_init_drawable`, pipe resource/fence ops.
- **Integration role:** Central rendezvous where context, drawable hooks, and Gallium framebuffer validation meet.
- **Risks:** Stamp/mask loop correctness (`lastStamp` vs `texture_stamp`) is race-sensitive; flush recursion prevention and MSAA front/back swap semantics are fragile.
- **Study notes:** Understand `notify_before_flush_cb` first; it drives MSAA resolve, invalidation, HUD, and backbuffer flush ordering.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_drawable.h`
- **Purpose:** Defines drawable state and backend hook interface.
- **Important symbols/config:** `struct dri_drawable` fields for textures, MSAA textures, damage region, throttle fence, stamps, loader hooks (`allocate_textures`, `flush_frontbuffer`, `swap_buffers*`).
- **Dependencies:** pipe frontend drawable, ST attachment enums, kopper types.
- **Integration role:** ABI-like internal contract allowing DRI2, swrast, and kopper backends to plug into common drawable flow.
- **Risks:** Hook contract must stay coherent across all backends; refcount is non-atomic and assumes external synchronization.
- **Study notes:** Compare hook implementations in `dri2.c`, `drisw.c`, `kopper.c` to see backend divergence points.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_helpers.c`
- **Purpose:** Shared helper module for format mappings, dma-buf format capability checks, image creation from GL objects, and fence interop helpers.
- **Important symbols/config:** `dri2_format_table`, `dri2_get_mapping_by_fourcc/format`, `dri2_yuv_dma_buf_supported`, `dri_create_image_with_modifiers`, `dri_image_fence_sync`; OpenCL interop loader via `dlsym`.
- **Dependencies:** `pipe_screen` format support, GL object lookups (`_mesa_lookup_*`), libsync/native fence fd path, loader helper APIs.
- **Integration role:** Provides canonical format translation and sync primitives consumed by `dri2.c`, `drisw.c`, and screen/image extension entrypoints.
- **Risks:** Large static format table is high-maintenance; plane metadata mistakes can silently corrupt sampling; dynamic OpenCL symbol loading is optional and easy to mis-diagnose.
- **Study notes:** The format table is authoritative for FourCC/image-format/pipe-format relationships in this frontend.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_helpers.h`
- **Purpose:** Declares helper mapping structure and shared helper APIs.
- **Important symbols/config:** `struct dri2_format_mapping` with per-plane metadata (`buffer_index`, shifts, plane format).
- **Dependencies:** `dri_context.h`, `dri_screen.h`.
- **Integration role:** Minimal shared header exposing mapping and fence/image helper contracts to multiple translation units.
- **Risks:** Any structural change here impacts many import/export paths.
- **Study notes:** Use as schema reference when reading YUV lowering logic in `dri2.c` and `dri_helpers.c`.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_query_renderer.c`
- **Purpose:** Implements DRI renderer query integer/string APIs.
- **Important symbols/config:** `dri_query_renderer_integer`, `dri_query_renderer_string`, `driQueryRendererIntegerCommon`; handles version/profile/API-version reporting and caps passthrough.
- **Dependencies:** screen caps and getters from `pipe_screen`, driconf override `override_vram_size`.
- **Integration role:** Exposes renderer metadata to GLX/EGL clients via DRI query extensions.
- **Risks:** Version parsing assumes `PACKAGE_VERSION` dotted numeric format; bad format would fail assertions/parse path.
- **Study notes:** Good starting point for understanding what user-visible GPU info is advertised.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_query_renderer.h`
- **Purpose:** Lightweight header guard/include for renderer query module.
- **Important symbols/config:** No extra declarations beyond including `dri_util.h` (queries are declared there).
- **Dependencies:** `dri_util.h`.
- **Integration role:** Compile-time include anchor; mostly organizational.
- **Risks:** Minimal; potential redundancy/confusion since functional prototypes live elsewhere.
- **Study notes:** Treat as a thin module marker, not an API source of truth.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_screen.c`
- **Purpose:** Initializes DRI screen/frontend screen bindings and builds advertised framebuffer config list.
- **Important symbols/config:** `dri_init_options`, `dri_fill_in_modes`, `driCreateConfigs`, `dri_fill_st_visual`, `dri_init_screen`; options/caps gates `allow_rgb10_configs`, `allow_rgb16_configs`, loader caps RGBA ordering/FP16.
- **Dependencies:** pipe-loader, pipe screen caps/format checks, ST API version query, driconf option caches.
- **Integration role:** Determines API/version exposure and config matrix that GLX/EGL clients can choose from.
- **Risks:** Config explosion and ordering rules are subtle; incorrect channel-order filtering breaks GLX config matching; capability gating differences across loaders can change visible configs.
- **Study notes:** The comments around GLX channel-order mismatch are key for historical compatibility behavior.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_screen.h`
- **Purpose:** Defines primary screen/image data structures and screen-level function prototypes.
- **Important symbols/config:** `struct dri_screen` (loader extension pointers, options caches, caps flags, api mask, dmabuf/protected context booleans), `struct dri_image` metadata.
- **Dependencies:** DRI interface headers, pipe frontend/state headers, OpenCL interop typedefs, kopper interface.
- **Integration role:** Shared state carrier across all frontend modules (util/context/drawable/image/backends).
- **Risks:** Many optional extension pointers; null/version checks must be consistent everywhere.
- **Study notes:** Read this first to understand which flags are capability-derived vs option-derived.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_util.c`
- **Purpose:** Top-level DRI glue: screen creation, context API entrypoints, config attribute queries, option query extension handlers, swap-interval logic, and utility conversions.
- **Important symbols/config:** `driCreateNewScreen3`, `driCreateContextAttribs`, `validate_context_version`, `driGetConfigAttrib*`, `dri2GalliumConfigQuery*`, `driImageFormatToSizedInternalGLFormat`, `dri_get_initial_swap_interval`.
- **Dependencies:** loader extension binding, option parsing (`driParseConfigFiles`), context/drawable/screen modules, pipe-loader device probing.
- **Integration role:** Primary interface layer called by loader/GLX/EGL before handing off into backend-specific context/drawable/image code.
- **Risks:** API/version/flag validation logic is compatibility-critical; wrong attribute handling can break context creation across GLX/EGL variants.
- **Study notes:** This file is the best map of public DRI entrypoints and how they route to Gallium-specific implementations.

### `sources/graphics/mesa/src/gallium/frontends/dri/dri_util.h`
- **Purpose:** Public internal header declaring DRI frontend API surface for this Gallium driver.
- **Important symbols/config:** `enum dri_screen_type`, `struct __DriverContextConfig`, `__DRIVER_CONTEXT_ATTRIB_*` bits, broad function declarations for contexts/drawables/images/queries/fences.
- **Dependencies:** GL/mesa interface headers, kopper interface, pipe defines, xmlconfig.
- **Integration role:** Central declaration hub used across frontend implementation files and external DRI interface wiring.
- **Risks:** Signature drift here can cause hard-to-debug ABI/compile mismatches across optional backends.
- **Study notes:** Use this as checklist for extension coverage when auditing driver API completeness.

### `sources/graphics/mesa/src/gallium/frontends/dri/drisw.c`
- **Purpose:** Software raster (swrast) drawable backend: loader image I/O, texture allocation, swap/present paths, copy-sub-buffer, and frontbuffer flush.
- **Important symbols/config:** `drisw_allocate_textures`, `drisw_swap_buffers_with_damage`, `drisw_update_tex_buffer`, `drisw_flush_frontbuffer`, `drisw_init_screen`; env option `SWRAST_NO_PRESENT`.
- **Dependencies:** swrast loader extension callbacks (`getImage/putImage*`), pipe resource mapping, optional image-loader path for imported buffers.
- **Integration role:** Backend used for pure software rendering or KMS swrast paths under shared drawable/context framework.
- **Risks:** Damage is intentionally ignored in swap (full update); CPU-side map/copy stride fixups are performance- and correctness-sensitive; synchronous fence waits can stall heavily.
- **Study notes:** Compare imported-buffer path vs locally-allocated path in `drisw_allocate_textures` to understand mixed-mode behavior.

### `sources/graphics/mesa/src/gallium/frontends/dri/kopper.c`
- **Purpose:** Kopper/Zink-backed drawable+screen backend (Vulkan presentation path integrated into DRI frontend).
- **Important symbols/config:** `kopper_init_screen`, `kopper_allocate_textures`, `kopperSwapBuffersWithDamage`, `kopperSetSwapInterval`, `kopperQueryBufferAge`; XCB-specific pixmap import and present MSC sync handling.
- **Dependencies:** Zink public/kopper APIs, Vulkan surface info, optional XCB DRI3/present helpers, common DRI drawable/image helpers.
- **Integration role:** Provides non-swrast/non-classic DRI frontend path where Gallium resources are presented through Vulkan swapchains.
- **Risks:** Many platform-conditional branches (`VK_USE_PLATFORM_XCB_KHR`); manual front/back pointer swaps for frontbuffer readback are delicate; window/pixmap path divergence can regress edge cases.
- **Study notes:** Start with `kopperSwapBuffersWithDamage` to see flush/present/buffer-swap semantics end-to-end.

### `sources/graphics/mesa/src/gallium/frontends/dri/kopper_stubs.c`
- **Purpose:** No-op fallback implementations when Kopper support is not built/available.
- **Important symbols/config:** Stubbed `kopperSwapBuffers*`, `kopperSetSwapInterval`, `kopperQueryBufferAge`, `kopperQuerySurfaceSize`, `kopper_init_screen`, `kopper_init_drawable`, `kopper_destroy_drawable`.
- **Dependencies:** Minimal (`dri_drawable.h`, `dri_util.h`).
- **Integration role:** Lets builds link without full kopper backend while preserving API symbols.
- **Risks:** Stub signatures must exactly match non-stub declarations; this file should be watched for prototype drift against `dri_screen.h`/`dri_util.h`.
- **Study notes:** Useful for understanding what functionality is optional vs required in kopper-enabled builds.

