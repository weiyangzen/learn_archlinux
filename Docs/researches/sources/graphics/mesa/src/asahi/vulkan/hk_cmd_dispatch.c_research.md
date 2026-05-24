# Research: sources/graphics/mesa/src/asahi/vulkan/hk_cmd_dispatch.c

Source group: `group-020807-9802f32cb543`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/asahi/vulkan/hk_buffer.c`
- **Purpose:** Implements Vulkan buffer lifecycle and binding for Asahi (`Create/DestroyBuffer`, memory requirements, bind, external memory props, device-address capture/replay handling).
- **Important symbols/config:** `hk_get_buffer_alignment` (usage/flag-dependent alignment, including 16 KiB for sparse/capture-replay), `hk_get_bda_replay_addr` (reads pNext replay addresses), `hk_bind_scratch` (maps RW+RO shadow VA), `hk_buffer_address` (RO shadow remap for sparse buffers).
- **Dependencies:** `vk_buffer_*` helpers, AGX VA/BO APIs (`agx_va_alloc/free`, `agx_bo_bind`), DRM Asahi bind flags, Vulkan extension structs.
- **Integration role:** Bridges Vulkan buffer semantics to AGX virtual-address model, especially sparse-like behavior via dual mappings and zero-page shadowing.
- **Risks:** `hk_bind_scratch` return value is not checked in `hk_CreateBuffer`; sparse/capture paths are alignment- and VA-fragility-sensitive; unsupported external handle types fall back to minimal compatibility only.
- **Study notes:** Track how `buffer->va` acts as the switch between “direct BO VA” and “reserved sparse VA + shadow mapping” modes.

### `sources/graphics/mesa/src/asahi/vulkan/hk_buffer.h`
- **Purpose:** Defines `hk_buffer` wrapper and address helper API.
- **Important symbols/config:** `struct hk_buffer { struct vk_buffer vk; struct agx_va *va; }`, `hk_buffer_address_{rw,ro}`, `hk_buffer_addr_range`.
- **Dependencies:** `vk_buffer` core object, AGX zero-page constants, device-memory types.
- **Integration role:** Central address translation layer used by draw/dispatch paths to request RW or RO addresses safely.
- **Risks:** `range == 0` or `buffer == NULL` intentionally returns zero-page pointer; callers must understand this robustness shortcut.
- **Study notes:** `hk_buffer_addr_range` is key to avoiding per-call robustness checks in higher layers.

### `sources/graphics/mesa/src/asahi/vulkan/hk_buffer_view.c`
- **Purpose:** Implements buffer-view creation/destruction and buffer-format feature reporting.
- **Important symbols/config:** `hk_get_buffer_format_features`, `hk_CreateBufferView` (builds packed AGX texture+PBE descriptors), 16-byte head/tail offset split for alignment workaround.
- **Dependencies:** format utilities (`util_format_*`, `ail_pixel_format`), AGX packing (`agx_pack`), buffer address helpers (`hk_buffer_address_rw/ro`).
- **Integration role:** Converts Vulkan texel-buffer views into hardware descriptors for both sampling (RO texture descriptor) and image/store-like writes (RW PBE descriptor).
- **Risks:** strict texel-alignment assertion for tail offset; depth/stencil swizzle handling is special-cased and easy to regress.
- **Study notes:** The “head in address + tail in element offset” pattern is a recurring hardware-alignment workaround.

### `sources/graphics/mesa/src/asahi/vulkan/hk_buffer_view.h`
- **Purpose:** Declares buffer-view format query API and packed runtime representation.
- **Important symbols/config:** `struct hk_buffer_view` with `vk_buffer_view`, `agx_texture_packed tex`, `agx_pbe_packed pbe`.
- **Dependencies:** AGX pack types, Vulkan buffer-view base type.
- **Integration role:** Carry-on object used directly during descriptor emission/binding.
- **Risks:** None obvious in header; correctness depends on creation path populating both descriptors coherently.
- **Study notes:** This object is effectively precompiled descriptor state.

### `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_buffer.c`
- **Purpose:** Core command-buffer lifetime, upload allocation, descriptor-root mutation, control-stream management, and cross-queue orchestration helpers.
- **Important symbols/config:** `hk_create/reset/destroy_cmd_buffer`, `hk_pool_alloc_internal`, `merge_control_streams`, `hk_bind_descriptor_sets`, push-descriptor flow, `hk_upload_usc_words`, `hk_cs_init_graphics`, `hk_ensure_cs_has_space`, `hk_optimize_empty_vdm`.
- **Dependencies:** cmd-pool allocators, descriptor-set/layout structures, AGX control-stream and USC builders, libagx precompiled dispatch, image clear helpers.
- **Integration role:** The stateful glue between Vulkan command recording and AGX stream emission (VDM/CDM), including root descriptor upload and scratch/sampler-heap requirements.
- **Risks:** coarse barrier strategy (`CmdPipelineBarrier2` ends compute+graphics) can be expensive; many hardcoded size heuristics (`0x2000`, chunk sizes); OOM paths rely on command-buffer error propagation.
- **Study notes:** Follow dataflow `descriptor mutations -> root upload -> USC words -> dispatch/draw` to understand most state bugs.

### `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_buffer.h`
- **Purpose:** Defines command-buffer state model and key inline helpers/macros.
- **Important symbols/config:** `hk_root_descriptor_table`, `hk_descriptor_state`, `hk_graphics_state`/`hk_compute_state`, `hk_cs`, dirty bits, CS helpers (`hk_cmd_buffer_get_cs*`, `hk_cmd_buffer_end_*`), shader selection helpers (`hk_bound_hw_vs/sw_vs`).
- **Dependencies:** Vulkan dynamic-state structs, AGX ABI/pack/linker/tilebuffer types, descriptor and shader abstractions.
- **Integration role:** Contract surface for nearly all Vulkan command implementations; captures the driver’s ABI between record-time logic and emitted GPU packets.
- **Risks:** Large mutable state + many dirty flags increases coupling and regression risk; root descriptor layout is ABI-critical.
- **Study notes:** `hk_root_descriptor_table` offsets are intentionally consumed by shaders/USC builders; treat field order as stable ABI.

### `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_clear.c`
- **Purpose:** Implements image clears for color/depth/stencil, including compressed metadata-aware fast-clear paths.
- **Important symbols/config:** `hk_clear_image`, `hk_CmdClearColorImage`, `hk_CmdClearDepthStencilImage`.
- **Dependencies:** AIL layout queries, `util_format_pack_rgba`, libagx kernels (`libagx_fast_clear`, `libagx_fill_uint4`).
- **Integration role:** Shared clear backend used both direct clear commands and render-path optimizations (empty-VDM clear substitution).
- **Risks:** format reinterpretation for depth/stencil is subtle; relies on alignment and metadata-stride invariants via asserts.
- **Study notes:** Distinguish “logical compression metadata clear” vs “raw fill” branches; this impacts correctness/perf on tiled images.

### `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_dispatch.c`
- **Purpose:** Compute dispatch recording/execution for direct and indirect paths.
- **Important symbols/config:** `dispatch`, `hk_CmdDispatchBase`, `hk_CmdDispatchIndirect`, `hk_dispatch_with_usc(_launch)`, `hk_cdm_cache_flush`.
- **Dependencies:** compute shader state (`hk_api_shader`), root descriptors, AGX CDM launch packers, libagx statistics helpers.
- **Integration role:** Turns Vulkan dispatch commands into CDM launches with proper root setup, optional statistics increments, and cache barriers.
- **Risks:** `hk_cmd_buffer_begin_compute` is empty (intentional placeholder but easy to overlook); every dispatch emits a CDM barrier flush, which may trade simplicity for perf.
- **Study notes:** Direct dispatch is intentionally normalized toward indirect-like root data (`group_count_addr`) to reduce shader key variation.

### `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_draw.c`
- **Purpose:** Main graphics path: dynamic rendering begin/end, draw command lowering, shader linking/caching, tess/GS/XFB handling, and VDM packet emission.
- **Important symbols/config:** `hk_CmdBeginRendering/EndRendering`, `hk_build_bg_eot`, `hk_flush_gfx_state`, `hk_flush_dynamic_state`, `hk_draw`, `hk_launch_tess`, `hk_launch_gs_prerast`, fast-link cache helpers (`hk_get_fast_linked*`), indirect-count lowering (`hk_draw_indirect_count`).
- **Dependencies:** AGX compiler/linker/USC/PPP/VDM stack, libagx compute helpers (prefix sum, decompress, predicate indirect, IA stats), Vulkan dynamic-state/blend/format helpers.
- **Integration role:** Central translation layer from Vulkan graphics API state to mixed VDM+CDM execution, including pre-raster compute passes for advanced stages/features.
- **Risks:** Very high complexity and state coupling; multiple TODO/stub paths (`CmdDrawIndirectByteCountEXT`, conditional rendering stubs); behavior workarounds (`STORE_OP_NONE`, forced Z/S store logic) may hide edge-case debt.
- **Study notes:** Analyze in slices: `render pass setup`, `shader/descriptor linking`, `draw lowering (direct/indirect/tess/GS)`, then `packet emission`. The per-draw dirty-state gate is the key performance/correctness choke point.

