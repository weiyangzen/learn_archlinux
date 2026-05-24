# Research: sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_object_state.cpp

Source group: `group-022052-0377a78ecab1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_module.h`
- **Purpose**: Defines the SPIR-V internal state model used by validation layers to parse shader binaries and derive validation-ready metadata (entry points, interfaces, decorations, execution modes, resource usage).
- **Important symbols/configuration**: `spirv::Module`, `Module::StaticData`, `EntryPoint`, `VariableBase` and derived variable structs, `ExecutionModeSet`, `DecorationSet`, `TypeStructInfo`, `AccessBit`, `ResourceInterfaceVariable::Info`, sentinels (`kInvalidValue`, `kRuntimeArray`, `kSpecConstant`).
- **Dependencies**: Vulkan core types, SPIR-V enums (`spirv.hpp`), state tracker instruction abstraction (`shader_instruction.h`), custom containers, sampler state, limits.
- **Integration role**: Core substrate for pipeline/shader-object validation paths; feeds `ShaderStageState` and descriptor/static-use checks via parsed `EntryPoint` and resource/interface variable vectors.
- **Risks**: Heavy reliance on sentinel values and static-use approximations; comments note known limitations for descriptor indexing and GPU-AV interaction; substantial complexity and many cached fields increase consistency risk if parse/update paths diverge.
- **Study notes**: Follow constructors and helpers in corresponding `.cpp` for `EntryPoint`, `ResourceInterfaceVariable`, and `Module::StaticData`; these drive most validation decisions and hash/revalidation behavior.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_object_state.cpp`
- **Purpose**: Implements `vvl::ShaderObject` construction for `VK_EXT_shader_object`.
- **Important symbols/configuration**: `GetSetLayouts`, `ShaderObject::ShaderObject`, flags `VK_SHADER_CREATE_INDEPENDENT_SETS_BIT_KHR` and `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`, embedded sampler counting.
- **Dependencies**: `DeviceState` object lookup (`Get<DescriptorSetLayout>`), `ShaderStageState`, active-slot helpers from shader-stage code, SPIR-V module state.
- **Integration role**: Materializes shader-object state into the shared pipeline-style stage representation (`stage`) and precomputes descriptor usage (`active_slots`, `max_active_slot`) for compatibility checks.
- **Risks**: Behavior depends on presence/absence of SPIR-V backing (`spirv_module` can be null); descriptor-heap mode branches can affect later validation paths.
- **Study notes**: Cross-read with `PostCallRecordCreateShadersEXT` in `state_tracker` implementation to see ownership, lifecycle, and when this constructor is invoked.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_object_state.h`
- **Purpose**: Declares state object for `VkShaderEXT` plus extensible per-layer substate hook type.
- **Important symbols/configuration**: `ShaderObject` fields (`safe_create_info`, `set_layouts`, `set_compat_ids`, `stage`, `active_slots`), `SubStateManager<ShaderObjectSubState>`, `IsGraphicsShaderState()`.
- **Dependencies**: `StateObject`, `ShaderStageState`, pipeline layout compatibility IDs, descriptor set layout list abstractions.
- **Integration role**: Unifies shader-object tracking with pipeline-style compatibility and descriptor-use logic; serves as canonical state node in device maps.
- **Risks**: `active_slots` is marked “almost const” with mutable internals elsewhere; potential concurrency assumptions need careful auditing.
- **Study notes**: Track how `linked_shaders` and substate extension points are consumed by other validation objects/proxies.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_stage_state.cpp`
- **Purpose**: Implements stage-level helpers shared by pipelines and shader objects, especially descriptor static-use extraction and descriptor-heap usage detection.
- **Important symbols/configuration**: `GetActiveSlots(...)` overloads, `GetMaxActiveSlot`, `ShaderStageState` ctor, `ResourceHeapIsUsed()`, `SamplerHeapIsUsed()`.
- **Dependencies**: `spirv::EntryPoint::resource_interface_variables`, pNext parsing (`FindStructInPNextChain`), descriptor mapping enums/sources, utility helpers (`IsValueIn`).
- **Integration role**: Bridges parsed SPIR-V resource metadata to runtime validation structures (`ActiveSlotMap`, heap-use booleans) used in binding/layout checks.
- **Risks**: Heap-use determination combines shader metadata and mapping-chain inspection; incorrect mapping interpretation could produce false positives/negatives.
- **Study notes**: Verify `IsResourceVaribleInMapping` semantics and mapping-source coverage against current extension spec behavior.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_stage_state.h`
- **Purpose**: Declares normalized per-stage state wrapper applicable to both pipeline and shader-object creation paths.
- **Important symbols/configuration**: `ShaderStageState` members (`module_state`, `spirv_state`, dual create-info pointers, `entrypoint`, `descriptor_heap_mode`, heap-use booleans), `HasSpirv()`, `DescriptorRequirement`, `ActiveSlotMap`.
- **Dependencies**: Vulkan stage/create-info safe wrappers, SPIR-V module/entrypoint metadata, custom map types.
- **Integration role**: Common handoff type so later validation can operate uniformly regardless of shader source path.
- **Risks**: Dual-source create-info model increases conditional branching and nullability hazards.
- **Study notes**: Keep this file paired with `.cpp` TODO notes; it explicitly calls out design debt around mixed pipeline/shader-object responsibilities.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/special_supported.h`
- **Purpose**: Centralized struct for “supported-but-not-necessarily-enabled” feature/extension gates that influence VU behavior.
- **Important symbols/configuration**: `SpecialSupported` booleans for robustness variants, descriptor indexing update-after-bind capabilities, `vk_khr_format_feature_flags2`, `has_maintenance9`.
- **Dependencies**: Consumed by broader state tracker/device setup logic.
- **Integration role**: Provides a compact capability snapshot used to guard validation paths where spec language hinges on support rather than enablement.
- **Risks**: Stale population logic can silently misgate checks across many call sites.
- **Study notes**: Find where `DeviceState::special_supported` is populated during device initialization to understand authoritative sources.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/state_object.cpp`
- **Purpose**: Implements generic lifecycle, parent graph maintenance, and invalidation propagation for all state objects.
- **Important symbols/configuration**: `Destroy()`, `Invalidate()`, `NotifyInvalidate()`, `InUse()`, parent map copy/move via `GetParentsForInvalidate`.
- **Dependencies**: Lock helpers from `StateObject` header; recursive parent traversal through weak/shared pointers.
- **Integration role**: Fundamental backbone for safe teardown/in-use checks and dependency invalidation across all tracked Vulkan objects.
- **Risks**: Recursive invalidation across object graphs can be subtle under concurrent teardown; correctness depends on strict lock discipline and weak_ptr validity checks.
- **Study notes**: Compare with derived overrides of `NotifyInvalidate` to see where custom child-invalid behavior exists.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/state_object.h`
- **Purpose**: Declares base state-object abstraction, refcounted variant, and generic substate manager.
- **Important symbols/configuration**: `StateObject` (handle wrapper + parent graph + `destroyed_` flag + unique `id_`), `RefcountedStateObject` (`in_use_`), `SubStateManager<T>`.
- **Dependencies**: Vulkan typed handles, generated object types, lock utilities, small-vector/container helpers.
- **Integration role**: Shared base class for nearly all tracked objects; supports handle identity, parent-child relations, use tracking, and optional per-layer substate attachment.
- **Risks**: `shared_from_this()` constraints require strict two-phase initialization (`LinkChildNodes`); misuse can cause runtime failures.
- **Study notes**: The parent graph is keyed by `VulkanTypedHandle` rather than pointer identity; this affects how parent lookups and duplicate suppression behave.

## FILE: `sources/graphics/vulkan-validation-layers/layers/state_tracker/state_tracker.h`
- **Purpose**: Declares the main instance/device state-tracker classes, typed state map infrastructure, and a very large set of Vulkan hook record/validate methods.
- **Important symbols/configuration**: map/trait macros (`VALSTATETRACK_MAP_AND_TRAITS*`, `VALSTATETRACK_STATE_OBJECT`), `InstanceState`, `DeviceState`, `DeviceProxy`, typed `Get/Add/Destroy` templates, many per-object concurrent maps, `special_supported`, descriptor/buffer/address tracking structures.
- **Dependencies**: Broadly depends on nearly every state class, chassis dispatch/validation base classes, Vulkan utility safe structs, custom concurrent containers and range maps.
- **Integration role**: Central coordination layer for object lifecycle, synchronization-related bookkeeping, shader/pipeline/shader-object creation tracking, descriptor and address-space tracking, and proxy notifications to other validation modules.
- **Risks**: Extremely high surface area; template/map indirection plus large callback set makes regressions easy when adding new object types/extensions; lock granularity and map snapshots are performance/correctness critical.
- **Study notes**: For targeted understanding, trace one path end-to-end (e.g., `CreateShadersEXT` or `CreateGraphicsPipelines`) from pre-call validation to post-call record, including map insertion and child-linking.

