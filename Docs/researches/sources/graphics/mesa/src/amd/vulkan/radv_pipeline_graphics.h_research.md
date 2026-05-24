# Research: sources/graphics/mesa/src/amd/vulkan/radv_pipeline_graphics.h

Source group: `group-020773-5cd03a6c4d39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_compute.c`
- **Purpose:** Implements RADV compute pipeline creation, hashing, compile/import, shader metadata extraction, and Vulkan entrypoints for compute PSO lifecycle.
- **Important symbols/configuration:** `radv_get_compute_resource_limits`, `radv_get_compute_shader_metadata`, `radv_compile_cs`, `radv_compute_pipeline_hash`, `radv_compute_pipeline_compile`, `radv_compute_pipeline_import_binary`, `radv_compute_pipeline_create`, `radv_CreateComputePipelines`.
- **Dependencies:** NIR lowering/optimization (`nir_*`, `radv_nir_*`), shader args/ABI (`radv_declare_shader_args`), shader compiler backend (`radv_shader_nir_to_asm`, ACO/AC headers), pipeline cache (`radv_pipeline_cache_*`), pipeline binary serialization (`radv_shader_deserialize`), Vulkan helpers (`vk_*`).
- **Integration role:** Compute path counterpart to graphics/RT paths; shares pipeline hashing/caching/debug infrastructure and feeds pipeline base fields (`push_constant_size`, descriptor/push-constant requirements) used at bind/draw/dispatch time.
- **Risks:** Heavy branching around cache/binary import/compile-required behavior; subtle SGPR location packing (`push_const_sgpr` split upload/inline); potential mismatch risks if stage key/hash inputs drift from actual compile inputs.
- **Study notes:** Trace flow from `radv_compute_pipeline_create` → `*_compile`/`*_import_binary` → `radv_compute_pipeline_init`; compare with graphics/RT for common cache/hash patterns and feedback handling.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_compute.h`
- **Purpose:** Declares compute pipeline structs, metadata layout, and public/internal compute pipeline APIs.
- **Important symbols/configuration:** `struct radv_compute_pipeline`, `struct radv_compute_pipeline_metadata`, `RADV_DECL_PIPELINE_DOWNCAST(compute, ...)`, compile/create/hash/destroy function declarations.
- **Dependencies:** `radv_pipeline.h` base pipeline type system; shader/device forward declarations.
- **Integration role:** Contract boundary between compute implementation and other RADV modules (command emission, pipeline management, RT pipeline code that reuses compute base).
- **Risks:** Metadata field packing assumptions (`push_const_sgpr`, heap/indirect SGPR indices) must stay synchronized with command buffer programming.
- **Study notes:** Read alongside command emission sites that consume `radv_compute_pipeline_metadata`.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_graphics.c`
- **Purpose:** Core RADV graphics pipeline implementation: state import/merge, key/hash generation, shader compilation/linking/creation, GPL/fast-link handling, binary import, dynamic state materialization, and Vulkan graphics pipeline entrypoints.
- **Important symbols/configuration:** Dynamic-state mapping (`radv_dynamic_state_mask`, `radv_pipeline_needed_dynamic_state`), shader pipeline key generation (`radv_generate_graphics_state_key`, `radv_generate_graphics_pipeline_key`), NIR pipeline (`radv_graphics_shaders_compile`, varying link optimization, NGG decisions), compile/create flow (`radv_generate_graphics_pipeline_state`, `radv_graphics_pipeline_compile`, `radv_graphics_pipeline_init`, `radv_CreateGraphicsPipelines`).
- **Dependencies:** Vulkan pipeline state helpers (`vk_graphics_pipeline_state_fill/merge`), NIR and AC/ACO backends, pipeline cache/binary modules, layout module, shader module, ASIC-family/gfx-level feature logic.
- **Integration role:** Main graphics PSO engine coordinating frontend Vulkan state, mid-level NIR transforms, backend ISA compilation, cache behavior, and final RADV pipeline runtime state.
- **Risks:** Very high combinatorial complexity (GPL, dynamic rendering, dynamic states, NGG vs legacy GS, mesh/task, HW generations); many correctness-sensitive heuristics/workarounds; cache-skip conditions can affect perf/debug reproducibility.
- **Study notes:** Follow top-down control path first (`radv_graphics_pipeline_create/init/compile`), then study focused subsystems: dynamic-state pruning, shader key construction, NGG gating, and GPL fast-link retention/import logic.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_graphics.h`
- **Purpose:** Defines graphics pipeline data structures, retained shader/library structs, and many inline translation/helper utilities used by graphics pipeline compile and state setup.
- **Important symbols/configuration:** `struct radv_graphics_pipeline`, `struct radv_dynamic_state`, `struct radv_vertex_input_state`, `struct radv_graphics_lib_pipeline`, primitive/blend/stencil translation inlines, `radv_ps_epilog_state`, `radv_vgt_shader_key`.
- **Dependencies:** AMD register constants (`amdgfxregs.h`), descriptor/layout/shader headers, Vulkan graphics-state types.
- **Integration role:** Shared type/utility layer for graphics compilation and command setup; centralizes conversions from Vulkan enums/state to hardware encodings.
- **Risks:** Inline helpers encode HW-specific semantics; any drift from hardware docs or call-site assumptions causes silent rendering bugs; bitfield-heavy state structs are error-prone.
- **Study notes:** Pair inline translation helpers with call sites in `radv_pipeline_graphics.c` and PM4 emission code to verify end-to-end meaning.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_layout.c`
- **Purpose:** Implements Vulkan pipeline layout object lifecycle, descriptor-set aggregation, dynamic offset bookkeeping, and layout hashing.
- **Important symbols/configuration:** `radv_pipeline_layout_init`, `radv_pipeline_layout_add_set`, `radv_pipeline_layout_hash`, `radv_CreatePipelineLayout`, `radv_DestroyPipelineLayout`.
- **Dependencies:** Descriptor set layout refcounting, Vulkan object allocation/base helpers, BLAKE3 hashing.
- **Integration role:** Provides stable layout identity and dynamic-offset indexing used by compute/graphics/RT pipeline hash and runtime descriptor setup.
- **Risks:** `dynamic_offset_start/count` correctness is critical; independent-sets flag affects hash/compatibility behavior.
- **Study notes:** Verify how `layout->hash` participates in per-pipeline hash functions across compute/graphics/RT modules.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_layout.h`
- **Purpose:** Declares `radv_pipeline_layout` structure and layout API.
- **Important symbols/configuration:** `set[MAX_SETS]` with `dynamic_offset_start`, `dynamic_offset_count`, `dynamic_shader_stages`, `independent_sets`, `hash`.
- **Dependencies:** `radv_constants.h`, `vk_object.h`, BLAKE3 type.
- **Integration role:** Shared layout contract used by pipeline creation and descriptor binding logic.
- **Risks:** Fixed-size set array and stage bitfields require consistency with descriptor-set limits and stage enums.
- **Study notes:** Map these fields to descriptor binding command paths to understand how dynamic offsets are indexed at draw/dispatch.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_rt.c`
- **Purpose:** Implements RADV ray tracing pipeline construction: stage/group keying, handle generation, optional capture-replay relocation, NIR lowering/compilation modes, traversal shader/prolog generation, stack sizing, cache/hash integration, binary import, and Vulkan RT entrypoints.
- **Important symbols/configuration:** `handle_from_stages`, `radv_generate_ray_tracing_state_key`, `radv_rt_compile_shaders`, `radv_rt_nir_to_asm`, `radv_rt_pipeline_compile`, `compute_rt_stack_size`, `compile_rt_prolog`, `radv_rt_pipeline_create`, `radv_GetRayTracingShaderGroupHandlesKHR`.
- **Dependencies:** RT-specific NIR passes/builders (`radv_nir_rt_*`, traversal builder), shader cache/binary APIs, pipeline layout/compute pipeline reuse, capture-replay shader arena utilities, Vulkan RT structs/flags.
- **Integration role:** RT pipeline path layered on compute pipeline base, integrating with common RADV cache/hash/debug infrastructure while adding RT-specific stage/group/link semantics.
- **Risks:** Complex mode switching (monolithic vs CPS vs function calls), library import offsets, capture-replay relocation races/synchronization, stack size accounting correctness, and binary/header compatibility.
- **Study notes:** Start with state-key generation and group/stage mapping, then follow compile path including traversal/prolog assembly; separately review capture-replay flow and handle namespace logic.

---

### FILE: `sources/graphics/mesa/src/amd/vulkan/radv_pipeline_rt.h`
- **Purpose:** Declares RT pipeline core structs, group handles, stage/group metadata, state key container, and RT pipeline API surface.
- **Important symbols/configuration:** `struct radv_ray_tracing_pipeline`, `struct radv_pipeline_group_handle`, `struct radv_ray_tracing_group`, `struct radv_ray_tracing_stage_info`, `struct radv_ray_tracing_stage`, `struct radv_ray_tracing_state_key`, `struct radv_ray_tracing_binary_header`.
- **Dependencies:** Compute pipeline base (`radv_pipeline_compute.h`), shader types, CPS arg bitset (`aco_nir_call_attribs.h`).
- **Integration role:** Defines data model used by RT compile/import/cache code and Vulkan RT query entrypoints.
- **Risks:** ABI-sensitive serialized header (`radv_ray_tracing_binary_header`) and handle layout must stay stable with import/export code; bitfield/enum state validity is critical for traversal specialization.
- **Study notes:** Cross-check struct fields with serialization/deserialization in `radv_pipeline_rt.c` to understand compatibility constraints.

