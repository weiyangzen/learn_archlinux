# Research: sources/graphics/mesa/src/vulkan/runtime/vk_pipeline_layout.h

Source group: `group-021831-189e8ca3a2e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline.c`
- **Purpose:** Core Vulkan runtime pipeline implementation for graphics/compute/ray-tracing: stage hashing, NIR conversion, precompile/compile flows, cache integration, binary import/export, bind/destroy entrypoints, and executable introspection.
- **Important symbols/configuration:** `vk_pipeline_stage`, `vk_pipeline_precomp_shader`, `vk_graphics_pipeline_compile_info`, `vk_rt_pipeline_compile_info`; key helpers `vk_pipeline_shader_stage_to_nir`, `vk_set_subgroup_size`, `vk_pipeline_hash_shader_stage_blake3`, `vk_pipeline_robustness_state_fill`; uses `VkPipelineCreateFlags2KHR` bits heavily (`FAIL_ON_PIPELINE_COMPILE_REQUIRED`, `LINK_TIME_OPTIMIZATION`, `LIBRARY`, `RETAIN_LINK_TIME_OPTIMIZATION_INFO`, pipeline binary bits).
- **Dependencies:** NIR (`nir_serialize`, deserialize, optimization passes), SPIR-V-to-NIR (`vk_spirv_to_nir`), shader backend ops (`device->shader_ops`), descriptor heap lowering (`vk_nir_lower_descriptor_heaps`), pipeline cache object APIs, descriptor set layout/pipeline layout hashes, Vulkan KHR pipeline binary and executable-properties extensions.
- **Integration role:** Central orchestrator between Vulkan API entrypoints (`Create*Pipelines`, `CmdBindPipeline`, pipeline binary APIs) and lower layers (shader compiler backend + cache + command buffer state).
- **Risks:** Hash correctness is critical; missing any compile-affecting input can cause stale/wrong cache hits. Complex partition/link logic (graphics + RT groups) is easy to regress. Weak spots include many ownership/refcount transitions and deserialize paths. Notable code smell: duplicated `VK_PIPELINE_CREATION_FEEDBACK_VALID_BIT` assignment in graphics create loop appears redundant.
- **Study notes:** Trace one full path per pipeline type (precomp hash -> cache lookup -> NIR load -> compile -> cache insert -> bind). Pay special attention to how shader keys include layout/state/features and when linked RT shaders are re-hashed.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline.h`
- **Purpose:** Public runtime interface for pipeline helpers and base pipeline object/ops abstraction.
- **Important symbols/configuration:** `struct vk_pipeline`, `struct vk_pipeline_ops`, `struct vk_pipeline_robustness_state`; inline flag extractors `vk_{compute,graphics,rt}_pipeline_create_flags`; helper declarations for stage null/identifier checks, NIR conversion, subgroup sizing, shader-stage hashing.
- **Dependencies:** Vulkan extension structs in `pNext`, `vk_object`, `vk_util`, NIR/SPIR-V option types.
- **Integration role:** Contract layer consumed by runtime and driver-specific code; defines polymorphic hooks (`destroy`, `cmd_bind`, executable queries, `get_shader`).
- **Risks:** `vk_pipeline_robustness_state` is documented as mem-comparable/hashable; padding/layout changes would silently break hash stability.
- **Study notes:** Treat as API surface map before reading `vk_pipeline.c`; most higher-level behavior hangs off `vk_pipeline_ops`.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline_cache.c`
- **Purpose:** Generic pipeline cache engine: in-memory object set, optional disk-cache backing, object serialization/deserialization, import/export, merge, and NIR blob helpers.
- **Important symbols/configuration:** `vk_pipeline_cache_lookup_object`, `vk_pipeline_cache_add_object`, `vk_pipeline_cache_create_and_insert_object`, `vk_pipeline_cache_object_unref`; raw fallback type `vk_raw_data_cache_object_ops`; locking via `simple_mtx` unless externally synchronized flag is set; `weak_ref` mode behavior.
- **Dependencies:** util `blob`, `set`, `disk_cache`, atomics; device physical import-op tables for type tagging during cache data export/import.
- **Integration role:** Shared infrastructure used by pipeline compilation to deduplicate and persist shader/pipeline artifacts; backs both app-visible caches and internal mem cache.
- **Risks:** Weak-ref mode has strict lifetime assumptions (owner cache must outlive objects). Lazy deserialization means key collisions across object types are dangerous. Concurrent lookup/replace logic is subtle; regressions can cause leaks or use-after-free.
- **Study notes:** Understand three storage forms: fully formed object, raw blob object, disk blob. Follow replacement path when raw object is upgraded to typed object on first lookup.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline_cache.h`
- **Purpose:** Type definitions and contracts for pipeline cache objects and cache behavior.
- **Important symbols/configuration:** `vk_pipeline_cache_object_ops` (`serialize`, `deserialize`, `destroy`), `vk_pipeline_cache_object` metadata (`ref_cnt`, `weak_owner`, key/data size), `vk_pipeline_cache_create_info` knobs (`force_enable`, `weak_ref`, `skip_disk_cache`, custom `disk_cache`).
- **Dependencies:** Vulkan object model, atomic ops, mutex, forward declarations for blob/NIR/set/disk cache.
- **Integration role:** ABI-like interface between generic cache core and driver-specific cacheable objects.
- **Risks:** Alignment contract (`VK_PIPELINE_CACHE_BLOB_ALIGN`) must be respected by all serializers; violating it can corrupt deserialization on strict-alignment platforms.
- **Study notes:** Read comments on weak-ref limitations and lazy deserialize behavior; they explain many invariants enforced in `.c`.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline_layout.c`
- **Purpose:** Pipeline layout object construction/destruction and reference management setup.
- **Important symbols/configuration:** `vk_pipeline_layout_init` populates set-layout refs, `dynamic_descriptor_offset[]`, `push_descriptor_idx`, push constant ranges, and default destroy callback.
- **Dependencies:** descriptor set layout runtime (`vk_descriptor_set_layout_ref/unref`), device allocator/object base helpers.
- **Integration role:** Supplies descriptor/push-constant metadata consumed during shader compile keying and command-time descriptor handling.
- **Risks:** Push-descriptor assumption is single-set (`assert` on second push descriptor set). Lifetime is refcount-based, so misuse in drivers can leak or prematurely free shared layouts.
- **Study notes:** The `dynamic_descriptor_offset` precompute is important for fast descriptor indexing in command paths.

## `sources/graphics/mesa/src/vulkan/runtime/vk_pipeline_layout.h`
- **Purpose:** Struct/API declaration for runtime pipeline layouts.
- **Important symbols/configuration:** `struct vk_pipeline_layout` fields: `set_layouts`, `dynamic_descriptor_offset`, `push_ranges`, `create_flags`, `push_descriptor_idx`, refcount, destroy callback; inline `vk_pipeline_layout_ref/unref`.
- **Dependencies:** descriptor layout type, Vulkan limits/constants, object base.
- **Integration role:** Canonical shared representation used by pipeline creation, descriptor updates, and shader compile setup.
- **Risks:** Refcount discipline is critical because descriptor sets may outlive user-visible layout handles; comments explicitly justify this coupling.
- **Study notes:** Header comments give rationale for storing layout pointers instead of copying descriptor metadata into sets.

## `sources/graphics/mesa/src/vulkan/runtime/vk_query_pool.c`
- **Purpose:** Minimal common query-pool runtime helpers and begin/end query wrappers.
- **Important symbols/configuration:** `vk_query_pool_init/create/destroy`; stores query type/count/stat flags and optional video encode feedback flags from `VkQueryPoolVideoEncodeFeedbackCreateInfoKHR`.
- **Dependencies:** object base/alloc helpers, device dispatch table, command buffer handle casting.
- **Integration role:** Provides generic object bookkeeping; actual query behavior remains driver-dispatched (`CmdBeginQueryIndexedEXT` / `CmdEndQueryIndexedEXT`).
- **Risks:** Relies on indexed query entrypoints always being available in dispatch table; incorrect dispatch wiring would break basic query commands.
- **Study notes:** `vk_common_CmdBeginQuery/EndQuery` are thin adapters that normalize non-indexed commands onto indexed EXT forms with index `0`.

## `sources/graphics/mesa/src/vulkan/runtime/vk_query_pool.h`
- **Purpose:** Query pool object definition and lifecycle API declarations.
- **Important symbols/configuration:** `struct vk_query_pool` stores `query_type`, `query_count`, `pipeline_statistics`, `encode_feedback_flags`.
- **Dependencies:** Vulkan object base and device forward usage.
- **Integration role:** Shared data container for driver-specific query pool implementations.
- **Risks:** Semantics depend on `query_type`; consumers must respect that some fields are meaningful only for specific query types.
- **Study notes:** Keep in sync with `vk_query_pool_init` rules; this header is intentionally small and policy-light.

