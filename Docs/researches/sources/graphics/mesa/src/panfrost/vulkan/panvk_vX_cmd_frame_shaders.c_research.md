# Research: sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_frame_shaders.c

Source group: `group-021749-d5f036f78122`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_physical_device.c`
- Purpose: Core physical-device bring-up and capability reporting for PanVK (DRM/kmod open, memory/sync setup, Vulkan `vkGetPhysicalDevice*` behavior, format/image support checks).
- Important symbols/configuration: `panvk_physical_device_init/finish`, `create_kmod_dev`, `get_device_heaps`, `get_device_sync_types`, `get_image_format_properties`; heavy use of debug toggles (`PANVK_DEBUG(...)`, `PAN_I_WANT_A_BROKEN_VULKAN_DRIVER`) and per-arch dispatch (`panvk_arch_dispatch`).
- Dependencies: DRM (`drmGetVersion`, node stat), panfrost/panthor kmod APIs (`pan_kmod_*`), Vulkan helper layers (`vk_*`), format tables (`pan_format_table`, AFBC checks), shader cache (`disk_cache` + BLAKE3).
- Integration role: Bridges kernel GPU properties into Vulkan-visible extensions/features/properties, memory heaps/types, queue families, external memory support, sparse image constraints, and WSI/sync type wiring.
- Risks: Many behavior branches are arch/debug-flag dependent; unsupported combinations are intentionally filtered and can silently reduce features; memory-budget values are heuristic; timeline sync behavior differs by arch/uAPI maturity.
- Study notes: Trace callers of `panvk_physical_device_init`, then compare per-arch `get_physical_device_*` implementations and `panvk_image_can_use_afbc` to understand final feature exposure.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_physical_device.h`
- Purpose: Defines `struct panvk_physical_device` and the public init/query helpers used by the rest of the driver.
- Important symbols/configuration: fields for kmod dev, model, DRM IDs, format tables, memory heaps/types, sync types, WSI device, core masks; APIs like `panvk_get_sample_counts`, `panvk_get_max_resource_size`.
- Dependencies: Vulkan core physical-device structs, kmod headers, WSI common, sync abstractions.
- Integration role: Shared contract between physical-device init code and device/pipeline/cmd paths that consume hardware limits and memory/sync data.
- Risks: Fixed-size arrays (`heaps[1]`, `types[4]`, `sync_types[3]`) assume current model; changes in supported memory/sync models must update these limits.
- Study notes: Keep this header synchronized with logic in `panvk_physical_device.c` and per-arch property code.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_precomp_cache.h`
- Purpose: Interface for per-arch precompiled shader/program cache.
- Important symbols/configuration: `struct panvk_precomp_cache`, `precomp_cache_init/cleanup/get`, `precomp[]` indexed by `LIBPAN_SHADERS_NUM_PROGRAMS`.
- Dependencies: shader types (`panvk_shader.h`), DGC/libpan shader blobs, mutex (`simple_mtx_t`).
- Integration role: Provides fast path for internal precompiled shaders tied to a device.
- Risks: Cache consistency/thread safety hinges on lock discipline and program index correctness.
- Study notes: Inspect arch-specific implementation for population policy and lifetime ownership.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_priv_bo.c`
- Purpose: Internal GPU buffer-object allocator/map/unmap/refcount utility for driver-private allocations.
- Important symbols/configuration: `panvk_priv_bo_create`, `panvk_priv_bo_flush/invalidate`, `panvk_priv_bo_unref`; VM mapping via `pan_kmod_vm_bind`; optional manual VA via `panvk_as_alloc`.
- Dependencies: kmod BO/VM APIs, Vulkan alloc/error helpers, optional pandecode injection.
- Integration role: Fundamental memory primitive used by descriptors, shader code, tracing buffers, and other private GPU data.
- Risks: Multi-step error unwinding is delicate; incorrect map/unmap or VA free ordering can leak VA/BOs; cache sync must match usage.
- Study notes: Follow `PAN_KMOD_VM_FLAG_AUTO_VA` branches and consumers of `priv_bo->addr.host/dev`.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_priv_bo.h`
- Purpose: Declares private BO struct and lifecycle APIs.
- Important symbols/configuration: `struct panvk_priv_bo` (`refcnt`, `bo`, host/dev addresses), inline `panvk_priv_bo_ref`.
- Dependencies: `u_atomic`, list utilities, Vulkan types.
- Integration role: Shared low-level object type for internal allocations across subsystems.
- Risks: Reference counting is manual; misuse can cause use-after-free/leaks.
- Study notes: Audit all `ref/unref` pairs in call sites when debugging memory lifetime issues.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_query_pool.h`
- Purpose: Defines PanVK query-pool memory layout and address helpers.
- Important symbols/configuration: `panvk_query_report`, `panvk_query_available_obj` (arch-dependent), `panvk_query_offset` helpers, `panvk_query_pool` with separate report/availability memory.
- Dependencies: Vulkan query base (`vk_query_pool.h`), private memory abstraction.
- Integration role: Encodes how query results/availability flags are stored and addressed on GPU.
- Risks: Arch split (`PAN_ARCH >= 10` sync object vs raw value) affects producer/consumer assumptions.
- Study notes: Match helper offsets with query write/read command emission paths.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_sampler.h`
- Purpose: Sampler handle/object definition.
- Important symbols/configuration: `PANVK_MAX_DESCS_PER_SAMPLER = 2`, `struct panvk_sampler` with packed hardware descriptors and `desc_count`.
- Dependencies: Vulkan sampler base.
- Integration role: Supports single- or multi-plane/YCbCr sampler descriptor emission.
- Risks: Descriptor count/packing must stay aligned with shader descriptor lowering expectations.
- Study notes: Cross-check with descriptor write code and YCbCr conversion paths.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_shader.h`
- Purpose: Central shader ABI/header: limits, sysval layout, descriptor mapping, shader variant structures, and compile/link interfaces.
- Important symbols/configuration: per-arch resource limits; `panvk_graphics_sysvals`/`panvk_compute_sysvals`; FAU remap macros; `panvk_shader_variant` (code mem + arch-specific state descriptors); descriptor table enums for Bifrost.
- Dependencies: pan compiler headers, descriptor/layout structures, Vulkan shader/pipeline abstractions, NIR helpers.
- Integration role: Defines contract between NIR lowering, compilation, command emission, and runtime shader binding.
- Risks: Sysval offsets/alignment are correctness-critical; any struct/macro drift can silently break shader IO/FAU mapping.
- Study notes: Treat static asserts/macros as ABI guards; trace `shader_use_*` and remap macros into cmd sysval upload code.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_sparse.c`
- Purpose: Sparse-memory support helper for mapping unmapped VA ranges to a reusable “blackhole” BO.
- Important symbols/configuration: `panvk_get_blackhole` (lazy init), `panvk_map_to_blackhole`, local `panvk_vm_binder` batching DRM bind ops.
- Dependencies: panthor DRM uAPI bind ioctl, kmod VM/BO APIs, one-time init utility.
- Integration role: Provides fallback mappings needed by sparse residency/address-space behavior.
- Risks: Partial bind failures trigger unmap rollback; correctness depends on chosen page size and offset math.
- Study notes: Verify page-size selection against `vm->pgsize_bitmap` and sparse image/buffer mapping flows.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_sparse.h`
- Purpose: Public sparse helper declarations.
- Important symbols/configuration: `panvk_map_to_blackhole`, `panvk_get_blackhole`.
- Dependencies: device types/Vulkan result types.
- Integration role: Thin interface consumed by sparse command/memory code.
- Risks: Minimal in header itself; runtime risks live in implementation.
- Study notes: Use as entry points when tracing sparse fault-handling behavior.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_tracepoints.py`
- Purpose: Codegen script defining u_trace tracepoints and emitting C headers/sources (including Perfetto helpers).
- Important symbols/configuration: `begin_end_tp`, `define_tracepoints()` list (cmdbuf/render/dispatch/barrier/sync/flush), `utrace_generate`, `utrace_generate_perfetto_utils`.
- Dependencies: `u_trace` Python module, Vulkan/pan headers referenced in generated code.
- Integration role: Single source of truth for tracepoint schema and payload formatting.
- Risks: Schema changes require regenerating outputs; payload field mismatch can break tracing decode.
- Study notes: Compare generated `panvk_tracepoints*.h/c` when adding/removing arguments.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_utrace.c`
- Purpose: Runtime u_trace buffer management and timestamp/data readback utilities.
- Important symbols/configuration: `panvk_utrace_create_buffer/delete_buffer`, `panvk_utrace_read_ts`, `panvk_utrace_get_data`, `panvk_utrace_delete_flush_data`.
- Dependencies: VMA heap allocator, private BO clone buffer heap in device state, `vk_sync_wait`, timestamp frequency from physical-device props.
- Integration role: Host-side plumbing used by trace processing thread and trace flush lifecycle.
- Risks: Buffer allocation failures depend on fixed clone heap size; sync wait failure logs warning and may produce incomplete timings.
- Study notes: Check device utrace init for clone heap sizing and flush-data ownership (`free_self`, `clone_cs_root`).

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_utrace.h`
- Purpose: u_trace-facing data structures and per-arch tracing API declarations.
- Important symbols/configuration: `panvk_utrace_flush_data`, `panvk_utrace_buf`, arch-gated context init/copy/clone builder APIs for `PAN_ARCH >= 10`.
- Dependencies: `u_trace`, device/mempool types, optional cmd buffer/cs builder types.
- Integration role: Contract between generic tracing core and arch-specific command emission hooks.
- Risks: Conditional compilation paths can hide missing functionality on some arches.
- Study notes: Pair with arch-specific `utrace_context_init` implementation and tracepoint processing code.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_utrace_perfetto.cc`
- Purpose: Converts u_trace begin/end events into Perfetto GPU render-stage packets with clock sync and interned metadata.
- Important symbols/configuration: queue/stage IID setup, event stack per subqueue, `panvk_utrace_perfetto_begin/end_*` callbacks via macro, sequence-scoped GPU clock ID (`64`), periodic clock snapshots.
- Dependencies: Perfetto SDK, Mesa perfetto helpers, pan_kmod timestamp query, generated tracepoint payload helpers.
- Integration role: Backend for exporting PanVK GPU timelines to Perfetto tooling.
- Risks: Stack depth overflow drops events; stale/zero/wrapped timestamps are dropped; correctness depends on timestamp frequency and clock sync assumptions.
- Study notes: Validate queue count vs `PANVK_UTRACE_PERFETTO_QUEUE_COUNT`; inspect dropped-event conditions when traces look sparse.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_utrace_perfetto.h`
- Purpose: Perfetto tracing state definitions and init API.
- Important symbols/configuration: stage enum, per-queue event stack, `panvk_utrace_perfetto` state (`gpu_clock_id`, IID arrays, `base_ts_ns`), compile-time stub when `!HAVE_PERFETTO`.
- Dependencies: C/C++ interop guard, device forward decl.
- Integration role: Shared layout used by device state and `.cc` implementation.
- Risks: Hard-coded queue/stack limits can truncate complex nesting or future queue expansion.
- Study notes: If subqueue count grows, update `PANVK_UTRACE_PERFETTO_QUEUE_COUNT`.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_blend.c`
- Purpose: Builds/chooses blend descriptors and optional generated blend shaders per render target.
- Important symbols/configuration: `blend_needs_shader`, `get_blend_shader` (meta cache + NIR generation), `emit_blend_desc`, `panvk_per_arch(blend_emit_descs)`.
- Dependencies: Vulkan dynamic blend state, pan blend utilities/compiler, meta shader cache, shader info/FS outputs.
- Integration role: Translates Vulkan blend/logic-op state into hardware blend config + push-uniform side data.
- Risks: Complex RT/location remapping and HW-vs-shader blend split is error-prone; arch-specific blend constant limits and descriptor ordering quirks.
- Study notes: The long descriptor reordering comment is critical context for Bifrost+ behavior; keep in sync with FS shader expectations.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_buffer_view.c`
- Purpose: Vulkan buffer-view create/destroy and descriptor emission.
- Important symbols/configuration: `CreateBufferView`, `DestroyBufferView`; emits texture/attrib descriptors depending on arch and usage.
- Dependencies: `vk_buffer_view` helpers, pan buffer descriptor emitters, buffer GPU pointer helper.
- Integration role: Supplies texel-buffer views for descriptor sets/pipelines.
- Risks: Correct format/element count and usage mask handling are essential; arch split changes descriptor layout.
- Study notes: Cross-check with descriptor set write logic and shader-side texel buffer expectations.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_desc_state.c`
- Purpose: Command-buffer descriptor state management (bind sets, push descriptors, dynamic buffer/SSBO tables, resource table prep).
- Important symbols/configuration: `cmd_desc_state_bind_sets`, `cmd_get_push_desc_set`, `cmd_prepare_push_descs`, `CmdBindDescriptorSets2KHR`, `CmdPushDescriptorSet*`; substantial PAN_ARCH split for descriptor table model.
- Dependencies: cmd allocators, descriptor set/layout types, vk command buffer/pool infra.
- Integration role: Maintains per-cmdbuf descriptor bindings and emits GPU-visible tables consumed by shader dispatch/draw paths.
- Risks: Dirty-bit and push-set reuse logic can cause stale descriptors if mishandled; dynamic offset indexing must match layout metadata.
- Study notes: Follow both `<9` and `>=9` paths separately; resource-table packing and driver-set entry are key for Valhall+.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_dispatch.c`
- Purpose: Prepares compute sysvals before dispatch.
- Important symbols/configuration: `cmd_prepare_dispatch_sysvals`; handles direct vs indirect workgroup counts; writes base/local size; marks push uniforms dirty only when used FAUs overlap.
- Dependencies: compute shader variant metadata (`fau.used_sysvals`), cmd buffer compute state.
- Integration role: Lightweight bridge between dispatch params and shader-visible push constants/sysvals.
- Risks: Indirect path relies on shader-side reads; wrong dirty tracking can skip required FAU updates.
- Study notes: Compare with draw sysval preparation to understand shared sysval conventions.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_draw.c`
- Purpose: Sets up dynamic rendering attachment state, load/store/resolve behavior, MSAA/MS2SS handling, and draw-time sysvals plus vertex/index binds.
- Important symbols/configuration: `cmd_init_render_state`, `render_state_set_color_attachment`, `render_state_set_zs_attachments`, `cmd_prepare_draw_sysvals`, `CmdBindVertexBuffers2`, `CmdBindIndexBuffer2`.
- Dependencies: image/image-view helpers, framebuffer layout helpers, pipeline barrier command, shader/sysval macros.
- Integration role: Core graphics command-state assembly that feeds tiler/framebuffer descriptors and per-draw uniforms.
- Risks: Many spec corner cases (load/store none, interleaved Z/S, direct resolve constraints, AFBC quirks on older arch); subtle barriers needed for preload correctness.
- Study notes: Track how `render->fb.*` fields are consumed later in batch emission and frame-shader generation.

## `sources/graphics/mesa/src/panfrost/vulkan/panvk_vX_cmd_frame_shaders.c`
- Purpose: Generates and emits pre/post frame shaders (preload, Z/S preload, resolve) and corresponding draw descriptors.
- Important symbols/configuration: `panvk_frame_shader_key`, `get_frame_shader` (meta cache + NIR lowering), `cmd_emit_dcd`, `cmd_get_frame_shaders`, sysval struct `panvk_fb_sysvals`.
- Dependencies: pan framebuffer shader key/fill helpers, NIR passes, internal shader compiler path, cmd descriptor allocators.
- Integration role: Implements framebuffer load/resolve operations via shader draws when fixed-function path is insufficient or unavailable.
- Risks: Arch-specific DCD/program descriptor differences are large; incorrect location/texture index compaction or mode selection can corrupt preload/resolve behavior.
- Study notes: Study key-building (`pan_fb_*_shader_key_fill`) and mode assignment (`ALWAYS/INTERSECT/EARLY_ZS_ALWAYS`) to understand when extra frame shader passes execute.

