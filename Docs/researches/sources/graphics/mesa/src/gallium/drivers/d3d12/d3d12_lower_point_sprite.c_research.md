# Research: sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_lower_point_sprite.c

Source group: `group-021016-3ef319d22035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_interop_public.h`
- **Purpose:** Public C interop ABI between Gallium frontends and the d3d12 driver for device/resource exposure and queue-priority/video encode coordination.
- **Important symbols/config:**  
  - `d3d12_interop_device_info`, `d3d12_interop_device_info1` (device, queue, adapter LUID).  
  - `d3d12_interop_resource_info` (resource + offset).  
  - `d3d12_context_queue_priority_manager` callback contract (`register/unregister/set/get`).  
  - Video callbacks: `set_video_encoder_max_async_queue_depth`, `get_video_enc_last_slice_completion_fence`.
- **Dependencies:** Forward-declared D3D12 COM interfaces and Gallium types (`pipe_context`, `pipe_video_buffer`, `pipe_resource`, fences/codecs).
- **Integration role:** Frontend passes callback managers; driver returns capability hooks and uses them while creating/tearing down queues and video codecs.
- **Risks:** Lifetime/thread-safety ownership is caller-managed and easy to violate; register/unregister mismatch can leak stale queue state; priority enums are passed as raw `uint32_t` casts.
- **Study notes:** Confirm all call sites honor “call once per queue” rules and cleanup on `pipe_context` destruction.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_lower_image_casts.c`
- **Purpose:** NIR pass that rewrites image load/store format semantics when app-visible format differs from actual bound view format.
- **Important symbols/config:**  
  - `convert_value()` handles packed/unorm/snorm/float/int conversions.  
  - Explicit handling for `R10G10B10A2_*` and `R11G11B10_FLOAT`.  
  - `d3d12_lower_image_casts()` updates intrinsic format/type and image variable format metadata.
- **Dependencies:** NIR builder/format ops, `util_format_description`, D3D12 compiler conversion table (`d3d12_image_format_conversion_info_arr`).
- **Integration role:** Applied in shader-lowering pipeline before DXIL emission so runtime image ops match D3D12 resource typing constraints.
- **Risks:** Assert-heavy assumptions (32-bit shader values, equal block size) can fail on unsupported formats; alpha fill defaults (`1` for missing alpha) may change semantics for unusual cases.
- **Study notes:** Trace how `driver_location` maps to conversion entries and when `PIPE_FORMAT_NONE` is selected.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_lower_point_sprite.c`
- **Purpose:** Lowers GS point output into quad-expanded triangle strips and synthesizes point coordinates.
- **Important symbols/config:**  
  - `lower_state` tracks captured outputs, point size, generated texcoord outputs, and sprite origin mode.  
  - `get_scaled_point_size()` uses state var `(1/w, 1/h, pt_size, max_size)` and clamps per-vertex size.  
  - Rewrites `store_deref`, `emit_vertex`, drops original `end_primitive`.
- **Dependencies:** NIR builder, dynarray, Mesa state vars, D3D12 constants (`D3D12_MAX_POINT_SIZE`).
- **Integration role:** Geometry-stage compatibility shim for OpenGL-style point sprites on D3D12 pipeline rules.
- **Risks:** Assumes GS point primitive (`assert`); stream handling is effectively for stream 0 expansion path; pass mutates `vertices_out` and stream mask, so ordering with other GS passes matters.
- **Study notes:** Verify interaction with `point_coord_enable`, `next_inputs_read`, and downstream varying linkage.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_nir_passes.c`
- **Purpose:** Main collection of D3D12-specific NIR lowerings for coordinate systems, state vars, IO shape fixes, primitive handling, and multisampling behavior.
- **Important symbols/config:**  
  - State var loader: `d3d12_get_state_var()`.  
  - Passes: `d3d12_lower_yflip`, `d3d12_lower_depth_range`, `d3d12_lower_compute_state_vars`, `d3d12_lower_load_draw_params`, `d3d12_lower_load_patch_vertices_in`, `d3d12_nir_invert_depth`, `d3d12_lower_state_vars`, `d3d12_lower_triangle_strip`, `d3d12_disable_multisampling`, `d3d12_split_needed_varyings`, etc.
- **Dependencies:** NIR infra, Mesa state tokens, DXIL helper headers, D3D12 shader metadata structs.
- **Integration role:** Core shader adaptation layer bridging GL/Gallium semantics to D3D12/DXIL expectations.
- **Risks:** Pass ordering is critical; metadata preservation varies per pass; known TODO (`xfb + flat shading + last_pv`) in triangle-strip lowering; `d3d12_add_missing_dual_src_target` appears to store outputs without setting `progress=true` locally.
- **Study notes:** Build a pass-order map from compiler entrypoint and validate stage guards for each lowering.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_nir_passes.h`
- **Purpose:** Public declarations for D3D12 NIR lowering functions.
- **Important symbols/config:** Function prototypes for all passes and `d3d12_get_state_var`.
- **Dependencies:** `nir.h`, `nir_builder.h`, forward declarations for d3d12 compiler structs.
- **Integration role:** Contract between compiler front-end orchestration and pass implementations.
- **Risks:** `d3d12_get_state_var` is declared twice identically (header hygiene issue).
- **Study notes:** Keep declarations synchronized with implementation and remove duplicate prototype.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_pipeline_state.cpp`
- **Purpose:** Constructs and caches D3D12 graphics/compute PSOs from Gallium/D3D12 state snapshots.
- **Important symbols/config:**  
  - Semantic mapping: `get_semantic_name()`.  
  - SO declaration builder: `fill_so_declaration()`.  
  - Format tweaks: `d3d12_rtv_format()` for logic-op compatibility.  
  - Cache entry structs and get/init/invalidate/destroy functions.
- **Dependencies:** D3D12 pipeline stream APIs, shader/NIR metadata, Mesa hash tables and primitive helpers.
- **Integration role:** Hot-path state object factory keyed by `d3d12_gfx_pipeline_state` / `d3d12_compute_pipeline_state`.
- **Risks:** `memcmp`-based key equality is sensitive to struct padding/init discipline; graphics PSO creation failure uses `std::_Exit(hr)` (hard process termination); invalidation correctness depends on safe hash-table iteration/removal behavior.
- **Study notes:** Audit initialization of all key fields and failure-path policy consistency across gfx/compute.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_pipeline_state.h`
- **Purpose:** Defines PSO key/state structs and cache APIs.
- **Important symbols/config:**  
  - State structs: `d3d12_vertex_elements_state`, `d3d12_rasterizer_state`, `d3d12_blend_state`, `d3d12_depth_stencil_alpha_state`.  
  - Key structs: `d3d12_gfx_pipeline_state`, `d3d12_compute_pipeline_state`.
- **Dependencies:** Gallium `pipe/p_state.h`, common D3D12 header types.
- **Integration role:** Shared ABI between context state tracking and PSO cache implementation.
- **Risks:** Bitfield packing/padding can affect hash/equality semantics if not zero-initialized; stage array excludes compute by design (`MESA_SHADER_STAGES - 1`), easy to misuse.
- **Study notes:** Compare every field with what actually contributes to D3D12 PSO creation to avoid stale-cache bugs.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_public.h`
- **Purpose:** External/public entrypoints for creating D3D12-backed `pipe_screen`s.
- **Important symbols/config:** `d3d12_create_dxgi_screen`, `d3d12_create_dxcore_screen`, and device-based `dxcore` constructor (Windows).
- **Dependencies:** Gallium `pipe_screen`, `sw_winsys`, Windows `LUID`/`IUnknown` types.
- **Integration role:** Loader-facing API surface for selecting adapter/device-backed screens.
- **Risks:** Platform-gated declarations can cause build/use mismatches if caller assumptions differ by OS.
- **Study notes:** Verify which frontend path uses DXGI vs DXCore in this tree.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_query.cpp`
- **Purpose:** Implements Gallium query lifecycle, result resolve, and predication on D3D12.
- **Important symbols/config:**  
  - Query mapping helpers (`num_sub_queries`, heap/type mapping).  
  - CPU accumulate path (`accumulate_subresult_cpu`, `accumulate_result_cpu`).  
  - GPU resolve via compute transforms (`accumulate_subresult_gpu`, `accumulate_result_gpu`).  
  - Active query management (`suspend/resume/validate`) and render condition/predication.
- **Dependencies:** Context/screen/resource/fence modules, compute transform subsystem, suballocator, threaded context utilities.
- **Integration role:** Hooks into `pipe_context` query callbacks and command list submission.
- **Risks:** Readiness path can block via fence completion wait; correctness depends on `fence_value` sentinel transitions and active-subquery toggling when GS/XFB state changes.
- **Study notes:** Follow where `query->fence_value` is set during batch submission to confirm async behavior.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_query.h`
- **Purpose:** Declares query structures/APIs shared by context and query implementation.
- **Important symbols/config:** `MAX_SUBQUERIES`, `d3d12_query_impl`, `d3d12_query` (includes async `fence_value` contract and predicate resource).
- **Dependencies:** Common D3D12/resource headers and threaded query wrapper.
- **Integration role:** Data model for query objects referenced by batch/query/context paths.
- **Risks:** Manual COM/resource ownership and fence lifecycle are error-prone if any path skips cleanup or state update.
- **Study notes:** Validate initialization defaults and refcount behavior for threaded query destruction.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_residency.cpp`
- **Purpose:** GPU memory residency manager with LRU eviction, pressure-based trimming, OS trim callbacks, and permanent-residency promotion.
- **Important symbols/config:**  
  - Trimming/eviction: `evict_aged_allocations`, `evict_to_fence_or_budget`, periodic trim callback path.  
  - Batch residency: `d3d12_process_batch_residency`.  
  - Policy knobs: grace-period min/max, pressure threshold (`0.7`), batch size (`128`).  
  - Promotion API: `d3d12_promote_to_permanent_residency`.
- **Dependencies:** Batch/bufmgr/resource/screen modules, fence/queue synchronization, Mesa set/list utilities.
- **Integration role:** Called during submission and memory-pressure notifications to keep resources resident enough for execution while respecting budgets.
- **Risks:** Concurrency sensitivity around residency list (callback thread vs submit thread); eviction policy errors can cause thrash or stalls; assert-heavy assumptions about residency state transitions.
- **Study notes:** Track `last_used_fence/timestamp/periodic_notification_index` updates to reason about eviction fairness.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_residency.h`
- **Purpose:** Public residency management interface.
- **Important symbols/config:** init/deinit, per-batch processing, and permanent promotion with optional async fence out-params.
- **Dependencies:** `d3d12_screen`, `d3d12_batch`, `d3d12_resource`.
- **Integration role:** Thin header used by submission/resource code to invoke residency workflows.
- **Risks:** C++ default arguments (`NULL` defaults) imply C++ compilation expectations for this header.
- **Study notes:** Confirm all includers are C++ TUs or guarded appropriately.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_resource.cpp`
- **Purpose:** End-to-end resource subsystem: creation/import/export, mapping/unmapping, staging copies, planar/YUV and depth-stencil special handling, memobj interop.
- **Important symbols/config:**  
  - Creation paths: `init_buffer`, `init_texture`, `d3d12_resource_create_or_place`.  
  - Sharing/import: `d3d12_resource_from_handle`, `d3d12_resource_get_handle`, `d3d12_resource_from_memobj`.  
  - Transfer pipeline: `d3d12_transfer_map/unmap`, buffer-image copy helpers, `read_zs_surface` / `write_zs_surface`.  
  - Planar helpers: `convert_planar_resource`, per-plane dimension/stride/offset adjustment.
- **Dependencies:** D3D12 API, Gallium PB managers and transfer APIs, util format/zs helpers, winsys/interop handles, batch state transitions.
- **Integration role:** Core screen/context resource callbacks; foundational for rendering, video interop, staging uploads/downloads, and external sharing.
- **Risks:** Very high complexity with many format/usage branches; synchronous waits in map paths can hurt latency; planar/YUV contiguous-map behavior is fragile and caller-assumption dependent.
- **Study notes:** Focus on map flag matrix and plane math invariants (`overall_format`, `plane_slice`, `first_plane`) when debugging corruption.

## `sources/graphics/mesa/src/gallium/drivers/d3d12/d3d12_resource.h`
- **Purpose:** Defines D3D12 resource/memory/transfer structs and helper inlines.
- **Important symbols/config:**  
  - `d3d12_resource` metadata (BO, DXGI/pipe format, planar links, valid range, bind counts, logicop proxy).  
  - `d3d12_memory_object`, `d3d12_transfer`.  
  - Inlines for underlying `ID3D12Resource`, GPU VA, and layer-use rules.
- **Dependencies:** D3D12 bufmgr/common types, util range/transfer/threaded context.
- **Integration role:** Shared low-level contract across context, query, residency, and pipeline modules.
- **Risks:** Exposes many mutable internals across modules; offset/base-resource correctness relies on consistent use of helper inlines.
- **Study notes:** When adding features, prefer helper accessors over direct BO/resource assumptions to preserve suballocation correctness.

