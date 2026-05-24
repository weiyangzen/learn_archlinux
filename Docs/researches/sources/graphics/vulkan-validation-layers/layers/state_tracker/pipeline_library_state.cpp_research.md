# Research: sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_library_state.cpp

Source group: `group-022050-6471b05bf008`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/image_state.h`
- **Purpose:** Declares core state objects for `VkImage` and `VkImageView`, including memory binding/aliasing, layout tracking, subresource normalization, and object-graph linkage for validation.
- **Important symbols/configuration:** `vvl::Image`, `vvl::ImageView`, `ImageSubState`, `ImageViewSubState`; `safe_create_info` + guarded getters for create-info fields; alias helpers (`HasAliasFlag`, `CanAlias`, `IsCompatibleAliasing`); shared `layout_map` + `layout_map_lock`; `subresource_encoder` and range normalization helpers; tracker variant (`Bindable*MemoryTracker`).
- **Dependencies:** `device_memory_state.h`, `image_layout_map.h`, Vulkan safe structs/types, `Swapchain`, `VideoProfileDesc`, subresource adapter utilities, `StateObject`/`Bindable` infra.
- **Integration role:** Central image/view state used by command buffer validation, layout transitions, descriptor/image usage checks, swapchain image handling, and alias-sensitive synchronization logic.
- **Risks:** Layout map sharing across aliasing images is correctness-critical; create-info shadowing (`usage`/`flags` possibly overridden via `pNext`) can cause subtle validation bugs if callers bypass provided fields; swapchain alias grouping depends on index-aware comparisons.
- **Study notes:** Focus on how `full_range`, `NormalizeSubresourceRange`, `GetRangeGeneratorRange`, and `layout_map` interact; review alias traversal templates (`AnyAliasBindingOf`, `AnyImageAliasOf`) for cross-image hazard checks.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/last_bound_state.cpp`
- **Purpose:** Implements “effective bound state” resolution at command time, merging static pipeline state and dynamic state for draw/dispatch validation.
- **Important symbols/configuration:** `LastBound::BindPipeline`, `BindShaderObject`, `Reset`; many `Is*`/`Get*` helpers for depth/stencil/blend/rasterization/multisample/topology; descriptor mode resolution (`GetActionDescriptorMode`, `DescribeInvalidDescriptorMode`); shader-object tracking arrays.
- **Dependencies:** `pipeline_state.h`, `cmd_buffer_state.h`, `shader_object_state.h`, `descriptor_sets.h`, generated dynamic state helpers, SPIR-V entrypoint metadata (`execution_mode`).
- **Integration role:** Used by validation paths to answer “what state is active now?” regardless of classic pipeline vs shader object workflows.
- **Risks:** Frequent index-based access into dynamic arrays (`color_write_enabled[i]`, blend vectors) relies on upstream bounds guarantees; logic branches between pipeline/shader-object paths must stay behaviorally aligned; defaults (`true`/`false`) are easy regression points.
- **Study notes:** Trace topology flow (`GetVertexInputAssemblerTopology` → `ClipSpaceTopology` → `GetRasterizationInputTopology`) and sample shading implicit-enable detection from fragment input decorations.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/last_bound_state.h`
- **Purpose:** Declares per-bind-point (`graphics`/`compute`) “last bound” cache for pipeline, shader objects, descriptor slots, and dynamic-state-aware query helpers.
- **Important symbols/configuration:** `LastBound` struct; `DescriptorSetSlot` cache fields (`validated_set*`, compat id); descriptor mode history (`descriptor_mode`, `previous_descriptor_mode` and source commands); shader-object validity tracking via `shader_object_bound`.
- **Dependencies:** `pipeline_layout_state.h`, `descriptor_mode.h`, shader utilities, generated dynamic/error helpers, forward-declared command/pipeline/descriptors.
- **Integration role:** Shared mutable state inside command buffer tracking used heavily during draw/dispatch validation and descriptor compatibility checks.
- **Risks:** Mode-switch invalidation is subtle (classic/buffer/heap); stale per-slot validation caches can cause false positives/negatives if change counters are mishandled by callers.
- **Study notes:** Pair header with `.cpp` to understand invariants for `descriptor_mode` transitions and push descriptor replacement flow.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_layout_state.cpp`
- **Purpose:** Implements canonicalization and compatibility logic for pipeline layouts, descriptor set layouts, and push constant ranges.
- **Important symbols/configuration:** Global canonical dictionaries (`pipeline_layout_set_layouts_dict`, `pipeline_layout_compat_dict`, `push_constant_ranges_dict`); `PipelineLayoutCompatDef::{hash,operator==,DescribeDifference}`; `GetCompatForSet`; push-constant sorting canonicalizer.
- **Dependencies:** `pipeline_layout_state.h`, `state_tracker.h`, descriptor set layout state, hash dictionaries/utilities, error-string helpers.
- **Integration role:** Provides fast identity/compat checks for bound descriptor sets vs pipeline/shader expectations, and high-quality mismatch diagnostics.
- **Risks:** Global dictionaries are thread-safe but lifetime/cross-device assumptions are explicitly noted as historical risk; independent-sets compatibility has special null-layout behavior that can hide mismatches if misunderstood.
- **Study notes:** Read comments around independent sets and shader-object compatibility; this file encodes the semantic definition of “compatible for set N”.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_layout_state.h`
- **Purpose:** Declares canonical ID types and `PipelineLayout` state model used by descriptor/pipeline compatibility code.
- **Important symbols/configuration:** `PipelineLayoutCompatDef`; canonical ID typedefs (`PushConstantRangesId`, `PipelineLayoutCompatId`, etc.); `vvl::PipelineLayout` fields (`set_layouts`, `push_constant_ranges_layout`, `set_compat_ids`, `has_descriptor_buffer`, `is_independent_set`).
- **Dependencies:** `state_object.h`, `descriptor_set_layouts.h`, hash utilities, span container.
- **Integration role:** Core layout metadata object consumed by pipeline creation, descriptor binding, shader-object compatibility, and error reporting.
- **Risks:** Compatibility semantics depend on canonical IDs rather than raw handles; callers must not treat pointer equality of layout objects as compatibility.
- **Study notes:** Understand how `set_compat_ids` is precomputed and reused as the fast path in bound-set checks.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_library_state.cpp`
- **Purpose:** Builds per-library graphics pipeline state partitions (vertex input, pre-raster, fragment shader, fragment output) for GPL and normal pipelines.
- **Important symbols/configuration:** `VertexInputState` constructor populating binding/location maps and divisors; `PreRasterState` stage/module discovery and `last_stage`; `FragmentShaderState::SetFragmentShaderInfo*`; `ToSafe*` conversion helpers.
- **Dependencies:** `pipeline_state.h`, `shader_module.h`, `DeviceState` lookups, pipeline cache module retrieval, SPIR-V creation from inlined `VkShaderModuleCreateInfo`, module identifier extension path.
- **Integration role:** Feeds `Pipeline` with normalized library state and shader module/entrypoint info, including fallback data paths for maintenance5 and module identifiers.
- **Risks:** Multiple shader-source pathways (handle, cache, inlined SPIR-V, identifier) are complex and can diverge; comments note some copies are “needless,” suggesting potential performance/memory overhead.
- **Study notes:** Track how stage info is resolved in order and how mesh shader presence suppresses vertex-input relevance.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_library_state.h`
- **Purpose:** Declares data structures representing the four GPL partitions and supporting vertex attribute/binding state.
- **Important symbols/configuration:** `PipelineLibraryState`; `VertexAttrState`/`VertexBindingState`; `VertexInputState`, `PreRasterState`, `FragmentShaderState`, `FragmentOutputState`; `GetGraphicsLibType` helper.
- **Dependencies:** `pipeline_layout_state.h`, Vulkan safe structs/helpers, API utility helpers, shader module forward declarations.
- **Integration role:** Shared type layer used by `Pipeline` construction and validation logic to reason about incomplete/linked graphics pipelines.
- **Risks:** Mixed use of raw safe-struct pointers and owned copies requires careful lifetime assumptions (especially template constructors receiving non-safe vs safe create infos).
- **Study notes:** `FragmentOutputState` template comments clarify a key GPL nuance: when to preserve raw pointers that safe wrappers would normally strip.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_state.cpp`
- **Purpose:** Implements `vvl::Pipeline` construction and derived metadata across graphics, compute, ray tracing, and data graph pipelines.
- **Important symbols/configuration:** `MakeGraphicsCreateInfo`, `GetStageStates`/`GetRayTracingStageStates`/`GetDataGraphStageStates`; dynamic-state derivation (`GetGraphicsDynamicState`, `GetIgnoredDynamicState`); topology-at-rasterizer derivation; robustness checks; GPL state creation/linking; merged layout creation.
- **Dependencies:** pipeline/library/layout/render-pass/cmd-buffer/shader stage states, SPIR-V utilities, generated dynamic-state mapping, extension structures in `pNext`.
- **Integration role:** Primary normalization point: turns raw create infos plus linked libraries into a uniform pipeline state consumed by nearly all draw/dispatch validation.
- **Risks:** Large branchy logic across pipeline types and GPL ownership/linking makes regression-prone edge cases; dynamic-state filtering must match spec subset ownership exactly; TODO comments indicate known incompletenesses.
- **Study notes:** Review constructor initialization lists for each pipeline type; many validation-time fast paths rely on fields computed there (`active_shaders`, `dynamic_state`, `ignore_color_attachments`, `active_slots`).

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/pipeline_state.h`
- **Purpose:** Declares `Pipeline`/`PipelineCache` state objects and the API for querying effective pipeline state and library composition.
- **Important symbols/configuration:** variant-backed `create_info`; precomputed fields (`stage_states`, `active_shaders`, dynamic/ignored flags, robustness booleans); state accessors (`RasterizationState`, `DepthStencilState`, `PipelineLayoutState`, etc.); GPL trait helpers and `OwnsLibState`.
- **Dependencies:** `pipeline_library_state.h`, dynamic-state helper, state tracker core, shader stage state.
- **Integration role:** Central contract between pipeline creation tracking and all downstream validators needing quick, uniform state access.
- **Risks:** Accessor behavior often depends on GPL ownership and linked state; misuse can read incomplete state. `GetCreateInfoPNext()` currently handles gfx/compute/rt but not data graph explicitly.
- **Study notes:** The `HasFullState()` logic is important for deciding when a pipeline is executable vs partial library.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/push_constant_data.h`
- **Purpose:** Minimal POD-like container for recorded push constant writes.
- **Important symbols/configuration:** `PushConstantData` fields: `layout`, `stage_flags`, `offset`, and raw `values` (`std::vector<std::byte>`).
- **Dependencies:** Vulkan core types, `<vector>`, `<cstddef>`.
- **Integration role:** Lightweight payload likely used by command/state tracking to retain push constant update data for later validation/instrumentation.
- **Risks:** No explicit size/overlap semantics here; correctness depends on external code interpreting `offset` and `values` consistently with pipeline layout ranges.
- **Study notes:** Look for writers/readers in command buffer state to understand lifecycle and merge semantics.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/query_state.cpp`
- **Purpose:** Implements query pool state transitions, result classification, and per-query result-size computation.
- **Important symbols/configuration:** `QueryPool` constructor initializes per-query/performance-pass state vectors; `SetQueryState`/`GetQueryState` with shared mutex; `GetQueryResultType`; `GetQuerySize` by `queryType`; `QueryCount` multiview-aware query multiplicity.
- **Dependencies:** `query_state.h`, command buffer/render pass state, math utils (`CountSetBits`), Vulkan query enums/flags.
- **Integration role:** Supports validation of query command ordering, reset/wait semantics, buffer size requirements, and multi-pass performance queries.
- **Risks:** Query-size rules are extension/type-specific and easy to drift from spec; per-pass state indexing assertions rely on correct upstream performance-pass setup.
- **Study notes:** `GetQueryResultType` encodes subtle WAIT/PARTIAL/AVAILABILITY behavior; valuable for diagnosing host query retrieval errors.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/query_state.h`
- **Purpose:** Declares query-related enums and state objects for pool-level and in-flight query tracking.
- **Important symbols/configuration:** `QueryState`, `QueryResultType`; `vvl::QueryPool`; `QueryObject` identity fields (`pool`, `slot`, `perf_pass`) plus payload metadata (`inside_render_pass`, `subpass`, indices); `QueryMap`; `QueryCount`; hash/equality operators.
- **Dependencies:** `state_object.h`, `small_vector`, Vulkan safe structs, forward declarations for command buffer/video profile.
- **Integration role:** Shared representation used by command buffer state and query validation paths for active query bookkeeping.
- **Risks:** `QueryObject` hash/equality intentionally ignore payload fields, so callers must treat those fields as mutable metadata, not identity.
- **Study notes:** The copy ctor variant (`QueryObject(obj, perf_pass_)`) is designed for per-pass replication; important for performance query workflows.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/queue_state.cpp`
- **Purpose:** Implements queue submission tracking, async retirement thread, synchronization object lifecycle transitions, and host wait/notify behavior.
- **Important symbols/configuration:** `QueueSubmission::{BeginUse,EndUse}`; `Queue::PreSubmit`, `PostSubmit`, `Notify`, `Wait`, `NotifyAndWait`; async worker loop (`ThreadFunc`, `NextSubmission`, `Retire`); timeline wait scan optimization; present-only queue progress heuristic.
- **Dependencies:** queue/cmd-buffer/state tracker/image/wsi states, semaphore/fence state, profiling hooks, STL threading/futures.
- **Integration role:** Backbone for submit-time and post-submit validation consistency, ensuring state transitions occur in retirement order and synchronizing external waits.
- **Risks:** Concurrency correctness is critical (lock ordering, atomics, promise/future signaling); present-only retirement heuristic is conservative and assumption-based; timeout path logs internal errors if retirement stalls.
- **Study notes:** Read lock-inversion avoidance comment in `FindTimelineWaitWithoutResolvingSignal`; it explains queue/semaphore synchronization design constraints.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/queue_state.h`
- **Purpose:** Declares queue submission data models and `vvl::Queue` state object with threading and synchronization interfaces.
- **Important symbols/configuration:** `CommandBufferSubmission` (includes GPU-AV label stack snapshot), `QueueSubmission` (CBs, semaphores, fence, swapchain, sequencing); `Queue` fields for sequence tracking, worker thread, label mismatch diagnostics, usage mode flags (`presentation` vs `regular_submits`); `GetCondWaitTimeout`.
- **Dependencies:** state object/fence/semaphore/error-location/dispatch/config headers, STL threading primitives.
- **Integration role:** API used by `PreCallRecordQueueSubmit*` / `PostCallRecordQueueSubmit*` paths and by subsystems extending queue behavior via `QueueSubState`.
- **Risks:** External synchronization assumptions are explicit for some fields (label tracking); timeout behavior differs debug vs release and can affect diagnostics/perceived hangs.
- **Study notes:** `QueueSubState` hooks (`PreSubmit/PostSubmit/Retire`) are extension points for layered state systems (e.g., sync validation or GPU-AV adjunct logic).

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/ray_tracing_state.cpp`
- **Purpose:** Implements `AccelerationStructureKHR` lifecycle/state for both legacy and address-range-based creation flows.
- **Important symbols/configuration:** Dual create-info variant (`CreateInfo1` vs `safe_VkAccelerationStructureCreateInfo2KHR`); `device_address_range` derivation; parent linkage to backing buffer; build info capture (`Build`, `UpdateBuildRangeInfos`); getters (`GetCreateFlags`, `GetSize`, `GetType`, effective address range).
- **Dependencies:** `ray_tracing_state.h`, `state_tracker.h`, buffer lookup/device-address helpers, Vulkan RT structs.
- **Integration role:** Provides canonical AS state for RT validation: memory backing, build parameters, type/size, and address-range-based buffer resolution.
- **Risks:** Address-based buffer recovery (`GetFirstValidBuffer`) depends on current buffer address map and usage flags; invalid/stale address mappings can impact diagnostics.
- **Study notes:** Distinguish behavior between CreateInfo1 (buffer handle + offset) and CreateInfo2 (raw address range), especially for parent relationships and address validation paths.

