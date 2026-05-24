# Research: sources/graphics/vulkan-validation-layers/layers/state_tracker/data_graph_pipeline_session_state.cpp

Source group: `group-022048-a3b786cfcf9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/bind_point.h`
- **Purpose:** Defines VVL-internal bind-point indexing (`vvl::BindPoint`) and conversion helpers between Vulkan bind points/shader stages and internal slots.
- **Important symbols/config:** `BindPointGraphics/Compute/RayTracing/DataGraph`, `BindPointCount=4`, `ConvertToVvlBindPoint`, `ConvertStageToBindPoint`, `ConvertStageToVvlBindPoint`.
- **Dependencies:** Vulkan enums (`VkPipelineBindPoint`, `VkShaderStageFlags/Bits`), `kShaderStageAllGraphics`, `kShaderStageAllRayTracing` from `vk_api_utils.h`.
- **Integration role:** Used by `CommandBuffer::lastBound` array and all per-bind-point state bookkeeping.
- **Risks:** Unknown future enum/stage values hit `assert(false)` and then fall back to graphics in release builds, which can mask unsupported-path bugs.
- **Study notes:** `BindPointDataGraph` shows ARM data-graph support is threaded into generic bind-point infrastructure.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/buffer_state.cpp`
- **Purpose:** Implements state objects for buffers, buffer views, and device-address ranges tied to buffers.
- **Important symbols/config:** `Buffer`, `BufferView`, `BufferAddressRange`; helpers `GetExternalHandleTypes`, `GetMemoryRequirements`, `GetBufferUsageFlags`; sparse vs linear memory tracker selection via `VK_BUFFER_CREATE_SPARSE_*`.
- **Dependencies:** `DeviceState`, `Bindable*MemoryTracker`, dispatch call `DispatchGetBufferMemoryRequirements`, pNext parsing via `vku::FindStructInPNextChain`, optional Metal export path.
- **Integration role:** Core state tracker for buffer lifetime, memory requirements, effective usage (`VkBufferUsageFlags2`), child/substate invalidation propagation, and BDA-range validity tracking across aliased buffers.
- **Risks:** `CompareCreateInfo` intentionally compares only selected fields/pNext external handle type (commented simplification), so future rules may require expansion. `BufferAddressRange` validity is conservative when parent buffers are destroyed.
- **Study notes:** GCC 13 warning workaround around `std::variant` emplacement indicates compiler-specific fragility in tracker initialization.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/buffer_state.h`
- **Purpose:** Declares buffer-related state classes and substate extension interfaces.
- **Important symbols/config:** `Buffer` stores `safe_create_info` + referenced `create_info`, immutable `requirements`, normalized `usage`, `deviceAddress`, `supported_video_profiles`; `BufferView::Size()` handles `VK_WHOLE_SIZE`; `BufferAddressRange` models address ranges backed by multiple buffers.
- **Dependencies:** `Bindable`, `StateObject`, `SubStateManager`, memory/range state headers, `small_vector`.
- **Integration role:** Public API used by command-buffer tracking, descriptor/binding validation, and invalidation graph propagation.
- **Risks:** Raw `Buffer*` storage in `BufferAddressRange` needs strict lifetime unlinking; correctness relies on `Destroy()/NotifyInvalidate()` discipline. Create-info alias/reference pattern requires safe wrapper lifetime correctness.
- **Study notes:** Comments capture Vulkan WG decision for overlapping-buffer BDA semantics; behavior is intentionally stricter once full-range parent is destroyed.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/cmd_buffer_state.cpp`
- **Purpose:** Implements command pool/event/command-buffer state tracking, including render pass/dynamic rendering, descriptors, pipelines, dynamic state, queries, image layouts, video coding, and submit-time updates.
- **Important symbols/config:** `CommandPool::{Allocate,Free,Reset,Destroy}`, `CommandBuffer::ResetCBState`, `Record*` methods for most command families, `SetDescriptorMode/InvalidateDescriptorMode`, `UpdateLastBoundDescriptorSets/Buffers`, `RecordBindPipeline`, `GetOrCreateImageLayoutMap`, `Track*FirstLayout`, `SubmitTimeValidate`.
- **Dependencies:** Many state modules (`render_pass`, `pipeline`, `descriptor_sets`, `image_state`, `buffer_state`, `query_state`, `video_session_state`), generated validation metadata (`GetCommandValidationInfo`), pNext parsing utilities, thread guards (`WriteLock`).
- **Integration role:** Central mutable state machine that validation layers consult for “what is currently bound/active/invalidated,” including parent-child object dependency edges and broken binding capture.
- **Risks:** Very high state complexity and cross-feature coupling (dynamic rendering, descriptor modes, multiview invalidation, secondary CB propagation). Numerous assert-based invariants and deferred lambdas for video session updates can be subtle to reason about.
- **Study notes:** This excerpt shows a plugin-like pattern via `sub_states_` hooks, allowing specialized validators to observe shared command-buffer events without duplicating core tracking.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/cmd_buffer_state.h`
- **Purpose:** Declares the full command-buffer state model and extension hook interface (`CommandBufferSubState`).
- **Important symbols/config:** `CbState`, `AttachmentInfo`, `DynamicStateStatus`, large `DynamicStateValue`, `lastBound` array sized by `BindPointCount`, render-pass/dynamic-rendering fields, descriptor-buffer/heap tracking structs, query/video/debug-label tracking, extensive `Record*` API.
- **Dependencies:** `state_object`, `image_layout_map`, `last_bound_state`, `bind_point`, `query_state`, `video_session_state`, dynamic-state helper headers, Vulkan core types.
- **Integration role:** Main contract between core state tracker and higher-level validation logic; exposes state queries and mutation entry points for nearly every recorded command.
- **Risks:** Header reflects a very large mutable aggregate with many interdependent invariants; reset correctness and lock coverage are critical to avoid stale/contradictory state.
- **Study notes:** `CommandBufferSubState` virtuals provide a structured interception layer for feature-specific tracking (sync, queries, video, etc.) around a shared baseline state object.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/data_graph_pipeline_session_state.cpp`
- **Purpose:** Implements ARM data-graph pipeline session state initialization and memory-binding bookkeeping.
- **Important symbols/config:** `DataGraphPipelineSession::InitMemoryRequirements`, `AddBoundMemory`, `FindBindPointRequirement`; protection flag from `VK_DATA_GRAPH_PIPELINE_SESSION_CREATE_PROTECTED_BIT_ARM`.
- **Dependencies:** ARM data-graph Vulkan types and `DispatchGetDataGraphPipelineSessionMemoryRequirementsARM`.
- **Integration role:** Tracks required vs actually bound memory per data-graph bind point for later validation.
- **Risks:** Requirement lookup is linear; maps are append-based with no dedupe. Assumes provided bind-point requirement arrays are valid and stable during init.
- **Study notes:** Memory requirements are gathered per object index for bind points of type `MEMORY`, indicating multi-object bind-point semantics in the extension.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/data_graph_pipeline_session_state.h`
- **Purpose:** Declares state object for `VkDataGraphPipelineSessionARM`.
- **Important symbols/config:** Stores safe/raw create info refs, `session_`, `unprotected_`, `bind_point_reqs_`, `mem_reqs_map_`, `bound_memory_map_`; getters expose read-only maps/vectors.
- **Dependencies:** `StateObject`, `device_memory_state`, STL containers.
- **Integration role:** Persistent per-session state consumed by bind/validation paths for ARM data-graph features.
- **Risks:** Public getters expose container snapshots by reference; consistency depends on call ordering (`InitMemoryRequirements` before validation use).
- **Study notes:** Clear split between “spec-required memory” and “currently bound memory” supports mismatch checks.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/descriptor_mode.h`
- **Purpose:** Defines descriptor binding mode enum across classic descriptors, descriptor buffer, and descriptor heap.
- **Important symbols/config:** `DescriptorModeClassic`, `DescriptorModeBuffer`, `DescriptorModeHeap`, `DescriptorModeCount`, `DescriptorModeUnknown`.
- **Dependencies:** None beyond namespace usage.
- **Integration role:** Used by command-buffer `lastBound` and mode invalidation logic when mixing descriptor paradigms.
- **Risks:** `DescriptorModeUnknown` is intentionally valid in some flows; misuse can defer errors until draw/dispatch-time checks.
- **Study notes:** Commented semantics indicate mode is inferred/invalidated by commands, not just by pipeline bind.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/descriptor_set_layouts.cpp`
- **Purpose:** Implements small helper container for descriptor set layout lists used in SPIR-V interface handling.
- **Important symbols/config:** `DescriptorSetLayoutList(size_t)` pre-sizes list; `FindFromVariable` resolves set number from `spirv::ResourceInterfaceVariable`.
- **Dependencies:** `descriptor_sets.h`, `shader_module.h`, SPIR-V interface variable decorations.
- **Integration role:** Bridges shader resource declarations (`set`) to tracked descriptor set layouts for validation paths shared by pipeline layouts and shader objects.
- **Risks:** Returns raw pointer from shared ownership container; callers must not outlive owning list object.
- **Study notes:** Null-safe/out-of-range-safe lookup intentionally returns `nullptr` to allow graceful higher-level diagnostics.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/descriptor_set_layouts.h`
- **Purpose:** Declares `DescriptorSetLayoutList` abstraction.
- **Important symbols/config:** `std::vector<std::shared_ptr<const DescriptorSetLayout>> list`, default/size constructors, `FindFromVariable`.
- **Dependencies:** Forward declarations for SPIR-V variable and `DescriptorSetLayout`, STL memory/vector.
- **Integration role:** Common data holder reused where SPIR-V analysis needs DSL vectors independent of full `PipelineLayout`.
- **Risks:** Lightweight wrapper only; correctness depends on external population/ordering matching Vulkan set indices.
- **Study notes:** Comments document architectural shift: shader objects require direct DSL lists without requiring a pipeline layout object.

