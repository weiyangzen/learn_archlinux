# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_dxgi_xbox_screen.cpp

Source group: `group-021015-0648d8af014d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [d3d12_context_graphics.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_context_graphics.cpp)
- **Purpose:** Core Gallium `pipe_context` graphics/compute state layer for the D3D12 driver: creates/binds/deletes CSOs, tracks dirty state, binds resources, handles clears, stream-output, and hooks all context callbacks.
- **Important symbols/config:** `d3d12_init_graphics_context_functions`, `ctx->state_dirty`, `ctx->cmdlist_dirty`, `ctx->shader_dirty[]`, resource bind count helpers, `d3d12_need_zero_one_depth_range`, fake SO buffer path (`d3d12_enable_fake_so_buffers`/`d3d12_disable_fake_so_buffers`), sampler/view swizzle and wrap metadata for DXIL lowering.
- **Dependencies:** Heavily depends on `d3d12_context`, `d3d12_resource`, `d3d12_surface`, `d3d12_compiler`, `d3d12_compute_transforms`, `d3d12_root_signature`, Gallium util helpers (`u_blitter`, `u_upload_mgr`, `u_pstipple`, etc.), and DXGI/D3D12 enums.
- **Integration role:** This file is the main state gateway between Gallium frontend APIs and downstream draw/dispatch execution (`d3d12_draw_vbo`, `d3d12_launch_grid`) plus pipeline/cache invalidation.
- **Risks:** Many API gaps are explicitly emulated or degraded (`TODO`/`FIXME`, unsupported blend-factor combos, mirror-clamp-to-border fallback, integer cube SRV emulation). Correctness is sensitive to bind-count bookkeeping and dirty-bit propagation. Fake SO copy-back path is complex and likely fragile for query/statistics consistency.
- **Study notes:** Trace lifecycle by category (blend/raster/depth/sampler/view/CBV/SSBO/UAV/framebuffer). Then follow how dirty flags set here are consumed in draw/dispatch submission.

## [d3d12_copy.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_copy.cpp)
- **Purpose:** Implements direct resource copy paths (buffer/texture/subresource), including partial region copy, Y-flip handling, and staging-resource self-copy workaround.
- **Important symbols/config:** `d3d12_direct_copy`, `copy_subregion_no_barriers`, `get_subresource_id`, `create_staging_resource`, `d3d12_resource_copy_region`.
- **Dependencies:** `d3d12_context/resource/format/screen/query`, D3D12 copy commands (`CopyBufferRegion`, `CopyTextureRegion`), Gallium `pipe_box` helpers.
- **Integration role:** Bound into `pipe_context->resource_copy_region` by `d3d12_context_copy_init`; used by higher-level paths (including indirect-dispatch patching in draw code).
- **Risks:** Depth/stencil plane and subresource math is delicate; masking logic (`PIPE_MASK_RGBAZS`) and full-resource fast path assertions are correctness-critical. There is a suspicious conditional mixing `src`/`dst` format checks in stencil setup, worth targeted audit.
- **Study notes:** Validate matrix of cases: buffer vs texture, MSAA, layered targets, depth-stencil formats, negative height (flip), and self-copy behavior.

## [d3d12_debug.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_debug.h)
- **Purpose:** Central debug-flag definitions for driver logging/behavior toggles.
- **Important symbols/config:** Bit flags like `D3D12_DEBUG_VERBOSE`, `D3D12_DEBUG_BLIT`, `D3D12_DEBUG_DEBUG_LAYER`, `D3D12_DEBUG_GPU_VALIDATOR`; global `extern uint32_t d3d12_debug`.
- **Dependencies:** Used broadly across driver sources via `debug_printf` guarded checks.
- **Integration role:** Runtime diagnostics switchboard; influences adapter factory flags and verbose warnings.
- **Risks:** Global mutable flag can create inconsistent diagnostics if modified dynamically without discipline.
- **Study notes:** Map each bit to call sites to understand observability coverage.

## [d3d12_descriptor_pool.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_descriptor_pool.cpp)
- **Purpose:** Descriptor allocation infrastructure for offline heaps/pools with freelist reuse.
- **Important symbols/config:** `d3d12_descriptor_heap` (heap metadata, `next`, `free_list`), `d3d12_descriptor_pool` (list of heaps), alloc/free APIs, `d3d12_descriptor_heap_append_handles`.
- **Dependencies:** D3D12 descriptor heap APIs, Mesa `util_dynarray`, `util/list`.
- **Integration role:** Fundamental allocator used by state setup and draw-time descriptor table population.
- **Risks:** No locking in pool/heap internals (caller-side synchronization required). Pool growth path assumes heap creation succeeds and does not guard `valid_heap == NULL` after allocation attempt. Function name `d2d12_descriptor_heap_get_next_handle` is inconsistent and easy to misuse.
- **Study notes:** Check lifetime boundaries: per-screen pools vs per-batch online heaps, and handle free patterns.

## [d3d12_descriptor_pool.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_descriptor_pool.h)
- **Purpose:** Public interface for descriptor pool/heap/handle management.
- **Important symbols/config:** `d3d12_descriptor_handle`, `d3d12_descriptor_handle_is_allocated`, pool and heap allocation APIs.
- **Dependencies:** `d3d12_common.h`, `d3d12_screen` types.
- **Integration role:** Shared contract between context, draw, and resource/view creation code.
- **Risks:** Header exposes low-level heap APIs; misuse can bypass pool policies and cause fragmentation or stale handles.
- **Study notes:** Pay attention to offline vs shader-visible heap usage split in callers.

## [d3d12_draw.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_draw.cpp)
- **Purpose:** Command recording path for graphics draws and compute dispatches, including descriptor-table filling, root parameter updates, state transitions, and indirect execution.
- **Important symbols/config:** `d3d12_draw_vbo`, `d3d12_launch_grid`, `fill_*_descriptors`, `update_*_root_parameters`, `check_descriptors_left`, indirect patch helpers (`update_draw_auto`, `update_draw_indirect_with_sysvals`, `update_dispatch_indirect_with_sysvals`), `cmd_sig_key` for command signatures.
- **Dependencies:** Pipeline/root-signature caches, descriptor heaps, shader metadata (NIR reflection), transition system, query system, compute transforms.
- **Integration role:** Consumes dirty bits and bound state from context-graphics file, emits D3D12 draw/dispatch/execute-indirect commands.
- **Risks:** High complexity around indirect transforms, descriptor budgeting, and cross-stage dirty synchronization. Stream-output fake-buffer mode and format-conversion surfaces add subtle state interactions.
- **Study notes:** Best reading order: descriptor population -> root params -> draw path -> dispatch path -> cleanup/reset of dirty flags.

## [d3d12_dxcore_screen.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_dxcore_screen.cpp)
- **Purpose:** DXCore-backed adapter discovery and screen initialization.
- **Important symbols/config:** `get_dxcore_factory`, `choose_dxcore_adapter`, `d3d12_create_dxcore_screen`, `MESA_D3D12_DEFAULT_ADAPTER_NAME` (non-Windows path selection).
- **Dependencies:** DXCore APIs, dynamic loading (`util_dl_*`), base screen init/deinit.
- **Integration role:** One of the platform entry points for constructing `pipe_screen` + D3D12 device metadata/memory reporting.
- **Risks:** Adapter-selection policy is simple (preferred integrated, else first). Error paths rely on debug prints; COM object/list release discipline should be reviewed carefully.
- **Study notes:** Compare behavior against DXGI path to understand platform differences and fallback order.

## [d3d12_dxgi_screen.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_dxgi_screen.cpp)
- **Purpose:** DXGI-backed adapter discovery and screen initialization for standard Windows path.
- **Important symbols/config:** `get_dxgi_factory` (optional debug flag), `choose_dxgi_adapter` (LUID/WARP/default adapter), `d3d12_create_dxgi_screen`.
- **Dependencies:** DXGI 1.4 interfaces, debug option plumbing, `d3d12_debug` flags.
- **Integration role:** Primary Windows `pipe_screen` constructor path.
- **Risks:** Adapter selection is coarse (first adapter unless LUID/WARP), may not pick optimal GPU in hybrid systems. Memory-size conversions note possible size_t limitations.
- **Study notes:** Track how `D3D12_DEBUG_DEBUG_LAYER` propagates into DXGI factory flags.

## [d3d12_dxgi_xbox_screen.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_dxgi_xbox_screen.cpp)
- **Purpose:** Xbox-specific DXGI screen init path with preexisting D3D12 device flow.
- **Important symbols/config:** `d3d12_init_dxgi_screen`, `d3d12_create_dxgi_screen`.
- **Dependencies:** Xbox/Windows headers, DXGI adapter query from device.
- **Integration role:** Platform variant of screen bootstrap for Xbox builds.
- **Risks:** `dxgi_get_memory_info` is unimplemented (`assert(0)`), so callers must avoid this path or handle failure. Fewer diagnostics/feature paths than desktop variant.
- **Study notes:** Compare compile-time divergence (`_GAMING_XBOX`) with desktop code to spot capability assumptions.

## [d3d12_fence.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_fence.cpp)
- **Purpose:** Fence object lifecycle, waiting/signaling, shared-fence import, and Gallium fence callbacks.
- **Important symbols/config:** `d3d12_create_fence`, `d3d12_create_fence_raw`, `d3d12_open_fence`, `d3d12_fence_finish`, `d3d12_fence_signal_impl`, `d3d12_fence_wait_impl`.
- **Dependencies:** `d3d12_screen/context`, platform event helpers in `d3d12_fence.h`, pipe reference counting.
- **Integration role:** Synchronization bridge between submitted D3D12 work and Gallium fence API; also used by video fence destruction helper.
- **Risks:** Mixed fence modes (`PIPE_FD_TYPE_NATIVE_SYNC` vs shared) require careful value semantics; finish path triggers batch reset side effects when used with context.
- **Study notes:** Follow refcount ownership and event-handle cleanup paths first.

## [d3d12_fence.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_fence.h)
- **Purpose:** Fence structs/APIs plus cross-platform event abstraction for wait signaling.
- **Important symbols/config:** `d3d12_fence` struct, `NsPerMs`, `MaxTimeoutInNs`, Win32 vs non-Win event functions, `d3d12_unique_fence` C++ deleter.
- **Dependencies:** OS-specific headers (`CreateEvent/WaitForSingleObject` or `eventfd/sync_wait`), D3D12 common types.
- **Integration role:** Shared synchronization contract used by fence implementation and call sites.
- **Risks:** Timeout conversions and infinite-time handling must stay consistent across platforms; non-Windows path relies on libsync behavior.
- **Study notes:** Verify type assumptions for `HANDLE` casting on non-Windows path.

## [d3d12_format.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_format.c)
- **Purpose:** Format translation layer between Gallium `pipe_format` and DXGI formats, including typeless mappings, SRV/RT/depth-stencil special cases, cast-compat lists, swizzle/plane metadata, and video color-space helpers.
- **Important symbols/config:** `formats[]`, `typeless_formats[]`, `d3d12_get_format*`, `d3d12_get_resource_srv_format`, `d3d12_get_format_info`, `d3d12_emulated_vtx_format`, `d3d12_get_format_cast_list`.
- **Dependencies:** Mesa format utilities (`u_formats`, `u_format`), pipe video enums, DXGI format enums.
- **Integration role:** Central compatibility logic consumed by view creation, pipeline setup, copies, and shader lowering.
- **Risks:** Table-driven mappings are maintenance-heavy; missing/incorrect entries can silently misformat resources. Depth/stencil and plane-swizzle rules are subtle and broadly impactful.
- **Study notes:** Validate special-case branches (B8G8R8X8 SRV, stencil plane swizzle, alpha/luminance/intensity emulation).

## [d3d12_format.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_format.h)
- **Purpose:** Public declarations for D3D12 format conversion and metadata helpers.
- **Important symbols/config:** `d3d12_format_info` (swizzle + `plane_slice`), format conversion APIs, video profile and color-space converters.
- **Dependencies:** DXGI headers, Gallium format/video headers.
- **Integration role:** Interface boundary used across resource/view/shader/copy modules.
- **Risks:** API surface is broad; callers must choose the correct helper (`format` vs `typeless` vs `srv/rt`) to avoid state mismatches.
- **Study notes:** Cross-check header contracts against implementation assumptions in `d3d12_format.c`.

## [d3d12_gs_variant.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_gs_variant.cpp)
- **Purpose:** Runtime generation and caching of geometry-shader variants for emulation tasks: passthrough GS, edge-flag handling, fill-mode point/line emission, provoking-vertex/alternate-triangle behavior, optional front-face output.
- **Important symbols/config:** `d3d12_gs_variant_key`, `d3d12_get_gs_variant`, `create_geometry_shader_variant`, NIR builders (`d3d12_make_passthrough_gs`, `d3d12_emit_points/lines/triangles`), hash cache init/destroy.
- **Dependencies:** NIR builder APIs, shader compiler interface (`d3d12_create_shader`), hash table utilities.
- **Integration role:** Supplies on-demand shader variants used during draw-time state selection when fixed-function or API semantics require GS-based emulation.
- **Risks:** Variant-key completeness is critical; omissions can cause incorrect cache reuse. Generated NIR depends on precise varying metadata and flatshade/provoking conventions.
- **Study notes:** Inspect key fields against all branches in emitter creation to verify cache correctness and avoid variant explosion.

