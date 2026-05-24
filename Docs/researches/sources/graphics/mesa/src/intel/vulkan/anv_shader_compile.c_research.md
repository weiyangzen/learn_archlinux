# Research: sources/graphics/mesa/src/intel/vulkan/anv_shader_compile.c

Source group: `group-021559-59aa52083314`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_queue.c`
- **Purpose:** Core `VkQueue` lifecycle for ANV queues, including backend engine creation/destruction and optional debug/companion sync setup.
- **Key symbols:** `anv_create_engine`, `anv_destroy_engine`, `anv_queue_init`, `anv_queue_finish`.
- **Configuration/selection:** Dispatches by `device->info->kmd_type` to `i915` vs `xe` queue-engine implementations.
- **Dependencies:** `anv_private.h`, backend-specific `i915/anv_queue.h` and `xe/anv_queue.h`, Vulkan queue/sync helpers (`vk_queue_init`, `vk_sync_create`, `vk_queue_finish`), async submit helpers.
- **Integration role:** Bridges generic Vulkan queue object (`queue->vk`) to Intel kernel backend engines and ANV submission path (`queue->vk.driver_submit = anv_queue_submit`).
- **Behavior details:** Creates extra `queue->sync` under debug/tracing flags (`DEBUG_SYNC`, `SHADER_PRINT`, BVH debug), and `companion_sync` for copy/compute engines.
- **Risks:** Cleanup relies on partially initialized state correctness; debug-conditional sync creation can alter timing behavior; backend switch must stay exhaustive with future KMD types.
- **Study notes:** Trace where `init_submit/init_companion_submit` are created and how companion sync is consumed in submit paths.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_rmv.c`
- **Purpose:** Emits RMV (Radeon Memory Visualizer-style) memory/resource trace tokens for ANV device objects and memory events.
- **Key symbols:** `anv_memory_trace_init`, `anv_rmv_fill_device_info`, many `anv_rmv_log_*` functions, `capture_trace`.
- **Configuration:** Runtime gated by `device->vk.memory_trace_data.is_enabled`; capture callback set via `device->vk.capture_trace`.
- **Dependencies:** Vulkan RMV helpers (`vk_memory_trace_init`, `vk_rmv_emit_token`, `vk_dump_rmv_capture`, resource-id helpers), ANV BO/state/image/buffer/query/cmd structures, mutex + dynarray utilities.
- **Integration role:** Instrumentation layer used around object create/bind/destroy, VM binds, GTT map/unmap, sparse residency, descriptor/event creation.
- **Important mechanics:** Most emitters lock `token_mtx`; resource IDs derived from object pointer values; emits both resource lifecycle tokens and virtual alloc/free/page-table update tokens.
- **Risks:** Hardcoded/device-info placeholders (`pcie_family_id`, VRAM clocks/bandwidth) may reduce trace fidelity; incorrect lock usage would corrupt token stream; assumptions on heap indices and visibility are platform-sensitive.
- **Study notes:** Compare emitted token coverage against all ANV object lifecycles; inspect whether `anv_memory_trace_finish` intentionally no-op or missing flush/finalization logic.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_rmv.h`
- **Purpose:** Public RMV tracing interface and lightweight call-site guard macro.
- **Key symbols:** `ANV_RMV(func, device, ...)` macro and declarations for all `anv_rmv_log_*` + init/fill/finish functions.
- **Configuration:** Macro checks `device->vk.memory_trace_data.is_enabled` before calling logging functions.
- **Dependencies:** Forward declarations for ANV object types and Vulkan core types.
- **Integration role:** Central include for other ANV modules to add low-overhead trace hooks without duplicating enabled checks.
- **Risks:** Macro depends on `device` being valid and evaluating safely; mismatched prototypes vs implementation would break compile/link.
- **Study notes:** Audit call sites of `ANV_RMV(...)` to verify consistent object lifetime ordering (create/bind/destroy).

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_sampler.c`
- **Purpose:** Vulkan sampler creation/destruction and custom border color handling, including descriptor-buffer capture/replay support.
- **Key symbols:** `anv_CreateSampler`, `anv_DestroySampler`, `border_color_load`, `anv_GetSamplerOpaqueCaptureDescriptorDataEXT`, `anv_RegisterCustomBorderColorEXT`, `anv_UnregisterCustomBorderColorEXT`.
- **Configuration/features:** Handles static Vulkan border colors and custom colors; supports `VK_SAMPLER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT`.
- **Dependencies:** ANV state pools (`dynamic_state_pool`, `custom_border_colors`), format helpers/swizzles, generated sampler state emitter (`emit_sampler_state`).
- **Integration role:** Converts Vulkan sampler state into hardware sampler state and bindless-aligned copies, with optional persistent custom-border-color index replay.
- **Important mechanics:** Custom border color storage uses reserved array pool; format-aware swizzle of color values for single-plane non-identity formats.
- **Risks:** Error path after `border_color_load` failure appears to return without destroying allocated `sampler` object (potential leak unless handled elsewhere); bindless allocation is best-effort (`if map`) and may silently reduce capability.
- **Study notes:** Verify cleanup/error behavior in `anv_CreateSampler`; inspect how zero `bindless_state.map` is handled by descriptor paths.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_shader.c`
- **Purpose:** Shader object lifecycle, serialization/deserialization, relocation application, shader dump/disassembly, executable introspection, and RT replay handle support.
- **Key symbols:** `anv_shader_create`, `anv_shader_destroy`, `anv_shader_serialize`, `anv_shader_deserialize`, `anv_shader_set_relocs`, `anv_replay_rt_shader_group`, executable query callbacks.
- **Configuration/features:** Debug dump paths gated by `ANV_DEBUG(SHADER_DUMP)` / `DEBUG_SHADERS_LINENO`; optional capture of NIR internal representation.
- **Dependencies:** BRW ISA/disasm, shader heap allocator/uploader, VK shader framework ops, NIR XFB serialization helpers, embedded sampler refs, relocation utilities.
- **Integration role:** Final stage from compiled shader data to device-resident executable kernels with per-device address fixups and Vulkan pipeline executable reporting.
- **Important mechanics:** Relocation values encode many driver VA bases and optional features (printf buffer, bindless resume SBT, descriptor view handles); RT replay lazily allocates `replay_kernel` under mutex.
- **Risks:** Relocation correctness tightly coupled to VA layout assumptions; assert-heavy paths may mask recoverable errors in non-debug builds; replay offset handling is critical for capture/replay determinism.
- **Study notes:** Trace `BRW_SHADER_RELOC_*` IDs against backend expectations; review shader dump archive naming/filter interactions for multi-variant FS shaders.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_shader.h`
- **Purpose:** Shared shader compile/create data structures and shader command emission helper macros.
- **Key symbols:** `anv_shader_add`, `anv_shader_emit`, `anv_shader_emitn`, `anv_shader_emit_tmp`, `anv_shader_emit_merge`, `struct anv_shader_data`, function declarations.
- **Configuration:** Macros encode command packing behavior and state length tracking.
- **Dependencies:** `anv_private.h`, `anv_nir.h`, NIR XFB info, command pack macros from genxml ecosystem.
- **Integration role:** Contract between compile pipeline (`anv_shader_compile.c`) and shader object creation (`anv_shader.c`), including key/prog_data/bind_map payload.
- **Risks:** Macro-heavy packing paths are easy to misuse; `anv_shader_data` has many coupled fields that must be coherently populated.
- **Study notes:** Map which `anv_shader_data` fields are producer-owned vs consumed downstream to avoid partial initialization bugs.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_shader_compile.c`
- **Purpose:** Main shader compile pipeline from NIR preprocessing/lowering through backend compile for graphics/compute/raytracing stages.
- **Key symbols:** `anv_shader_compile`, `anv_shader_lower_nir`, per-stage key populators (`populate_*_prog_key`), per-stage compile funcs (`anv_shader_compile_*`), subgroup/workaround logic.
- **Configuration/features:** Extensive behavior keyed by device generation, robustness state, pipeline dynamic state, instance knobs, debug flags, and shader create flags.
- **Dependencies:** NIR passes, BRW/Jay compiler paths, Vulkan pipeline state structs, descriptor layout lowering, RT lowering/linking, debug archiver, BLAKE3 hashing.
- **Integration role:** Core orchestrator used by Vulkan runtime shader ops; outputs populated `vk_shader` objects via `anv_shader_create`.
- **Important mechanics:** Stage ordering/remapping, cross-stage linking, bind/push map computation, non-uniform lowering, subgroup-size fixups, game-specific shader hash workarounds, fragment RT binding synthesis.
- **Risks:** Very high complexity and pass-order sensitivity; many platform/feature conditionals can cause subtle regressions; workaround hash matching is brittle; key/hash mismatches can poison cache reuse.
- **Study notes:** Build a pass-order checklist for compute vs graphics vs RT; focus on transitions where info is recomputed (`nir_shader_gather_info`, post-lower linkage adjustments).

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_shader_heap.c`
- **Purpose:** Virtual-address-managed shader code heap with chunked BO backing and upload/free APIs.
- **Key symbols:** `anv_shader_heap_init`, `anv_shader_heap_alloc`, `anv_shader_heap_upload`, `anv_shader_heap_free`, `anv_shader_heap_finish`, `shader_bo_index`.
- **Configuration:** Heap layout controlled by `start_pot_size`, `base_pot_size`, VA range; allocation direction differs for capture/replay (`alloc_high`).
- **Dependencies:** VMA heap allocator, device BO allocation/release APIs, mutex, DMR instrumentation hooks.
- **Integration role:** Provides stable shader kernel placement and backing BO provisioning for normal and replay shader allocations.
- **Important mechanics:** Allocator ensures overfetch padding (3584B) coverage when deciding required backing BOs; maps VA to variable BO topology near edges/center.
- **Risks:** `anv_shader_heap_upload` uses `memcpy(..., data, copy_size)` without advancing `data` by `data_offset`, which looks incorrect for multi-BO uploads; could copy wrong bytes when allocation spans BO boundaries.
- **Study notes:** Validate multi-BO upload correctness with targeted tests; inspect whether current VA/chunk strategy usually avoids split uploads, potentially masking bug.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_slab_bo.c`
- **Purpose:** Slab allocator for small/medium ANV BOs, with heap selection based on allocation flags and memory locality/caching traits.
- **Key symbols:** `anv_slab_bo_alloc`, `anv_slab_bo_free`, `anv_slab_bo_init`, `anv_slab_bo_deinit`, `anv_bo_alloc_flags_to_slab_heap`, slab callbacks (`anv_slab_alloc/free`).
- **Configuration:** Disabled via `ANV_DEBUG(NO_SLAB)` or missing mmap capabilities; heap classes vary by VRAM presence and KMD type.
- **Dependencies:** `pb_slabs` infrastructure, ANV BO alloc/map/unmap APIs, device backend flag translation, aux-map alignment query.
- **Integration role:** Fast-path allocator reducing fragmentation and overhead for frequent BO allocations, including specialized heaps (batch, descriptor pool, dynamic visible pool).
- **Important mechanics:** Parent slab BO typically 2MB+ (THP-friendly); children are lightweight `anv_bo` views with shared GEM handle and offset slicing.
- **Risks:** Feature/flag filtering is strict and easy to misclassify; slab reclaim depends on refcount correctness; AUX alignment guard intentionally bypasses slab for memory-pressure reasons.
- **Study notes:** Trace all alloc flag combinations used by call sites to ensure intended slab heap routing and fallback behavior.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_slab_bo.h`
- **Purpose:** Public interface for slab BO allocator lifecycle and alloc/free operations.
- **Key symbols:** `anv_slab_bo_init`, `anv_slab_bo_deinit`, `anv_slab_bo_alloc`, `anv_slab_bo_free`.
- **Dependencies:** `anv_private.h` for core types.
- **Integration role:** Minimal API boundary consumed by device memory allocation paths.
- **Risks:** None in header itself beyond API misuse (freeing non-slab BOs, skipping init/deinit order).
- **Study notes:** Pair this with allocator call graph to see where slab attempts occur before generic BO allocation fallback.

