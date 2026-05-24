# Research: sources/graphics/mesa/src/gallium/include/frontend/opencl_interop.h

Source group: `group-021215-8789a224b76d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/include/frontend/api.h`
- **Purpose:** Core Gallium frontend contract between GL state tracker (`st_context`) and window-system frontends (DRI/GLX/WGL/EGL-facing glue).
- **Important symbols/config:**
  - Context/flush/invalidation bitflags (`ST_CONTEXT_FLAG_*`, `ST_FLUSH_*`, `ST_INVALIDATE_*`).
  - Framebuffer attachment model (`enum st_attachment_type`, `ST_ATTACHMENT_*_MASK`).
  - `st_visual` (buffer mask + formats + MSAA samples).
  - `st_config_options` (large driconf-driven behavior switches; includes BLAKE3 digest field `config_options_blake3`).
  - Frontend object vtables: `pipe_frontend_drawable` and `pipe_frontend_screen`.
  - EGL interop payload `st_egl_image`.
- **Dependencies:** `util/format/u_formats.h`, `util/mesa-blake3.h`, forward-declared Gallium types (`pipe_screen`, `pipe_resource`, `util_queue_monitoring`).
- **Integration role:** Defines ownership/lifetime and callback boundaries for drawable validation, front-buffer flush, swap, EGL image lookup/validation, loader param queries, and worker-thread background context setup.
- **Risks/footguns:**
  - Threading requirements are explicit for `validate`; wrong locking causes races/UAF.
  - Attachment ownership semantics require correct reference handling.
  - Large config surface (`st_config_options`) can silently alter GLSL/spec behavior.
  - Invalidation flags are easy to under/over-emit, causing stale state or perf loss.
- **Study notes:** Trace implementations of `validate`, `flush_front`, `get_param`, and where `config_options_blake3` is computed/checked to understand cache/versioning intent.

## `sources/graphics/mesa/src/gallium/include/frontend/drisw_api.h`
- **Purpose:** Loader callback interface for DRI software winsys path.
- **Important symbols/config:** `struct drisw_loader_funcs` with image transfer callbacks: `get_image`, `put_image`, `put_image2`, `put_image_shm`.
- **Dependencies:** `util/compiler.h`, `sw_winsys.h`, forward declarations (`pipe_screen`, `dri_drawable`).
- **Integration role:** Lets software raster backend delegate pixel read/write/present operations to external loader/windowing layer.
- **Risks/footguns:**
  - Multiple put variants imply subtle coordinate/stride/shm semantics.
  - ABI-sensitive function signatures; mismatch breaks runtime.
- **Study notes:** Compare call sites for `put_image` vs `put_image2` vs SHM path to map expected coordinate origin and stride rules.

## `sources/graphics/mesa/src/gallium/include/frontend/drm_driver.h`
- **Purpose:** Descriptor for DRM-based Gallium driver modules used by pipe-loader.
- **Important symbols/config:** `drm_driver_descriptor` fields:
  - `driver_name` (binary prefix/suffix identity).
  - Optional driconf option table (`driconf`, `driconf_count`).
  - `create_screen(drm_fd, config)` factory.
  - Optional `probe_nctx` for virtgpu native-context capability probing.
- **Dependencies:** `util/compiler.h`, `winsys_handle.h`, forward-declared Gallium/virgl types.
- **Integration role:** Plugin-style registration and screen construction entrypoint for kernel DRM fd-backed drivers.
- **Risks/footguns:**
  - `create_screen` wrapping responsibilities (trace/rbug/debug) can be inconsistently applied.
  - Optional hooks require robust null checks in loader.
- **Study notes:** Inspect pipe-loader driver discovery and how `probe_nctx` gates virtgpu paths.

## `sources/graphics/mesa/src/gallium/include/frontend/opencl_interop.h`
- **Purpose:** Function-pointer typedefs for OpenCL/DRI event interop resolved dynamically (`dlsym`).
- **Important symbols/config:** `_add_ref`, `_release`, `_wait(timeout)`, `_get_fence` typedefs for CL event objects.
- **Dependencies:** `bool`, `uint64_t`, and `pipe_fence_handle` must be visible via includer chain (not included here directly).
- **Integration role:** Loose coupling to OpenCL driver: fence/event synchronization without hard link-time dependency.
- **Risks/footguns:**
  - Runtime symbol resolution failures if names/signatures drift.
  - Header relies on transitive includes for fundamental types.
- **Study notes:** Find the `dlsym` site and failure fallback behavior (feature disable vs hard error).

## `sources/graphics/mesa/src/gallium/include/frontend/sw_driver.h`
- **Purpose:** Descriptor for software Gallium drivers and their winsys constructors.
- **Important symbols/config:**
  - `create_screen(ws, config, sw_vk)` (software Vulkan flag included).
  - Flexible `winsys[]` table with named entries and union of constructor signatures:
    - plain, wrapped-screen, DRI-loader, KMS-DRI variants.
- **Dependencies:** `util/compiler.h`, forward declarations (`sw_winsys`, `drisw_loader_funcs`, `pipe_screen`).
- **Integration role:** Enables runtime selection of software winsys backend and matching screen creation.
- **Risks/footguns:**
  - Unioned function pointers depend on correct dispatch by winsys name/type.
  - Flexible array ABI conventions must match producer/consumer exactly.
- **Study notes:** Locate static descriptor instances to see actual `winsys[]` termination and selection logic.

## `sources/graphics/mesa/src/gallium/include/frontend/sw_winsys.h`
- **Purpose:** Main software rasterizer window-system interface (`sw_winsys`) for display-target lifecycle and presentation.
- **Important symbols/config:**
  - `sw_displaytarget` opaque object.
  - Capability query: `is_displaytarget_format_supported`.
  - Allocation/import/export: `displaytarget_create`, `_from_handle`, `_get_handle`, `_create_mapped`.
  - CPU access: `displaytarget_map/unmap`.
  - Present and teardown: `displaytarget_display`, `displaytarget_destroy`, plus winsys `destroy/get_fd`.
- **Dependencies:** `util/format/u_formats.h`, `frontend/winsys_handle.h`, `pipe_box`, Gallium resource/context/screen types.
- **Integration role:** Contract that lets softpipe/llvmpipe-style components remain mostly self-contained while delegating OS/display specifics.
- **Risks/footguns:**
  - Map/unmap and display ordering errors can corrupt or tear output.
  - Handle import/export paths need consistent stride/offset/modifier interpretation.
- **Study notes:** Review implementations for each platform winsys to compare synchronization and buffer ownership models.

## `sources/graphics/mesa/src/gallium/include/frontend/winsys_handle.h`
- **Purpose:** Cross-API transport struct for external resource handles used by `resource_from_handle` / `resource_get_handle`.
- **Important symbols/config:**
  - Handle type constants (`SHARED`, `KMS`, `FD`, `SHMID`, `D3D12_RES`, `WIN32_NAME`, `UNBACKED`).
  - `winsys_handle` fields for layer/plane selection, native handle, strides, offset, DRM format/modifier, COM/name union, size.
- **Dependencies:** `_WIN32` conditional `HANDLE`; C/C++ linkage guards.
- **Integration role:** Unifies dma-buf/flink/win32/d3d12-style sharing metadata across frontends and drivers.
- **Risks/footguns:**
  - `WINSYS_HANDLE_TYPE_WIN32_NAME` and `WINSYS_HANDLE_TYPE_UNBACKED` share value `5`; interpretation is context-dependent.
  - Non-Windows `handle` is `unsigned`; code must treat as fd-like value carefully.
  - Partial initialization can leak stale metadata across paths.
- **Study notes:** Check per-driver validation of `type`, `modifier`, and plane/layer usage before import/export.

## `sources/graphics/mesa/src/gallium/include/frontend/xlibsw_api.h`
- **Purpose:** Xlib-specific data contract for software winsys front-buffer flushing.
- **Important symbols/config:** `struct xlib_drawable { Visual *visual; int depth; Drawable drawable; }`.
- **Dependencies:** `frontend/sw_winsys.h`, `<X11/Xlib.h>`.
- **Integration role:** Defines expected payload placed in `context_private`/`private` channel for Xlib-based flush/present logic.
- **Risks/footguns:**
  - Struct layout/field validity must match producer expectations exactly.
  - Xlib object lifetime/thread constraints can affect presentation correctness.
- **Study notes:** Track where this struct is allocated/passed into `flush_frontbuffers`-equivalent code to confirm ownership and thread model.

