# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/post_process_descriptor_indexing.cpp

Source group: `group-022035-e4b339fa7b7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/buffer_device_address.cpp`
- **Purpose:** Registers GPU-AV runtime handling for buffer device address (BDA) checks: descriptor binding updates, per-submit BDA snapshot upload, and error-message decoding.
- **Important symbols/config:** `RegisterBufferDeviceAddressValidation`, `BufferDeviceAddressCbState`, error groups/subcodes `kErrorGroup_InstBufferDeviceAddress`, `kErrorSubCode_BufferDeviceAddress_*`, binding `glsl::kBindingInstBufferDeviceAddress`, setting gate `gpuav_settings.shader_instrumentation.buffer_device_address`.
- **Dependencies:** `CommandBufferSubState` callback lists, `gpu_resources_manager` buffer alloc/copy helpers, `DeviceState::GetBufferAddressRanges*`, SPIR-V helpers (`FindOpStructFromBDA`), error header constants.
- **Integration role:** Injects one common descriptor source (pointer to BDA table), refreshes table once per command-buffer submission to avoid concurrent submit hazards, and emits VUID-specific text for unallocated-reference and alignment failures.
- **Risks/edge cases:** Uses reinterpret-casts into error payload words; relies on exact shader-side packing. If CB records no action commands, state may be absent (handled). Struct-read diagnostic quality depends on available SPIR-V/source metadata.
- **Study notes:** Follow the data path: device-state BDA ranges -> host-cached table -> device-local pointer buffer -> instrumentation binding slot consumed by instrumented shaders.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/descriptor_checks.cpp`
- **Purpose:** Implements runtime descriptor validity/OOB checks support: descriptor-id heap allocation, bound-set SSBO population, pre-submit descriptor encoding refresh, and detailed error decoding for multiple descriptor error groups.
- **Important symbols/config:** `DescriptorHeap`, `DescriptorChecksOnFinishDeviceSetup`, `RegisterDescriptorChecksValidation`, `DescriptorChecksCbState`, settings gate `shader_instrumentation.descriptor_checks`.
- **Dependencies:** Physical device descriptor indexing properties, `DescriptorSetBindings` command history, descriptor set/layout state APIs (`GetBinding*`, flags/count helpers), drawdispatch VUID builders, `glsl::BoundDescriptorSetsSSBO`.
- **Integration role:** Provides GPU-visible descriptor-init bitmap (`DescriptorHeap`) and per-bind-command descriptor encoding pointers so instrumented shader checks can map runtime accesses back to set/binding/index and emit action-specific VUIDs.
- **Risks/edge cases:** Two TODO-marked fallbacks indicate buffer/heap mode may miss `on_update_bound_descriptor_sets`, forcing dummy buffers. Several `assert(false)` branches can hide graceful handling in non-debug expectations. Heap capacity exhaustion returns id `0` (invalid), requiring callers to tolerate this.
- **Study notes:** Distinguish two logger families: descriptor indexing group (`kErrorGroup_InstDescriptorIndexingOOB`) vs descriptor class bounds group (`kErrorGroup_InstDescriptorClass`).

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/descriptor_checks.h`
- **Purpose:** Declares descriptor-check instrumentation support types and registration entry points.
- **Important symbols/config:** `DescriptorId`, `DescriptorHeap` (bitmap + id allocator), `DescriptorIdTracker` RAII wrapper, `DescriptorChecksOnFinishDeviceSetup`, `RegisterDescriptorChecksValidation`.
- **Dependencies:** `vko::Buffer` wrapper, `VulkanTypedHandle`, `vvl::unordered_map`, mutex for thread-safe id allocation/deletion.
- **Integration role:** Forms the API contract used by command-buffer instrumentation setup and descriptor substate objects to track descriptor lifetime validity cheaply on GPU.
- **Risks/edge cases:** `DescriptorIdTracker` always calls `DeleteId(id)`; correctness depends on `id` semantics when allocation fails (`0` invalid id is expected to map to clear bit behavior in caller usage).
- **Study notes:** The design explicitly trades per-descriptor parent-node tracking for scalable bindless bitmap checks.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/gpuav_instrumentation.cpp`
- **Purpose:** Central per-command setup/teardown for instrumentation resources and runtime error dispatch across descriptor modes (classic, descriptor buffer, descriptor heap).
- **Important symbols/config:** `PreCallSetupShaderInstrumentationResources*`, `PostCallSetupShaderInstrumentationResources*`, `UpdateInstrumentationDescSet/Buffer/Heap`, `LogInstrumentationError`, `WasInstrumented`, `CreateInstrumentationPipelineLayout`.
- **Dependencies:** `LastBound` pipeline/shader-object state, descriptor mode selection, command-buffer substate callback vectors, Vulkan descriptor update/bind APIs, instrumented-shader map for debug context.
- **Integration role:** Bridges instrumented shaders and runtime data: binds/updates buffers containing error output, action/resource indices, and feature-specific common descriptors; registers a unified command error logger closure per action command.
- **Risks/edge cases:** Complex compatibility handling for shader objects vs classic pipelines; temporary pipeline layout creation/destruction in hot paths may have overhead. Warning path when instrumentation set would override app set skips binding (validation blind spot for that command). Assumes at least one registered error logger handles each record (`assert(error_found)`).
- **Study notes:** Track three descriptor transport models separately; same logical bindings are populated via different API mechanisms.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/gpuav_instrumentation.h`
- **Purpose:** Public declarations for pre/post command instrumentation resource setup.
- **Important symbols/config:** `PreCallSetupShaderInstrumentationResources`, `PostCallSetupShaderInstrumentationResources`.
- **Dependencies:** Forward declarations only (`Validator`, `CommandBufferSubState`, `LastBound`, `Location`).
- **Integration role:** Thin interface consumed by command recording hooks elsewhere.
- **Risks/edge cases:** None in header itself; behavior complexity is fully in `.cpp`.
- **Study notes:** Use as entry points to follow runtime command instrumentation lifecycle.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/gpuav_shader_instrumentor.cpp`
- **Purpose:** Core GPU-AV shader instrumentation engine: device setup, descriptor layout/pipeline-layout injection, shader/pipeline/shader-object SPIR-V rewriting, lifecycle cleanup, and debug info/error utilities.
- **Important symbols/config:** `GpuShaderInstrumentor` methods (`FinishDeviceSetup`, `Pre/PostCallRecordCreate*`, `InstrumentShader`, `NeedPipelineCreationShaderInstrumentation`, `AddDescriptorHeapMappings`), descriptor mode setup (`SetupClassicDescriptor`, `SetupDescriptorBuffers`, `SetupDescriptorHeap`), feature gates in `gpuav_settings.shader_instrumentation.*`.
- **Dependencies:** Chassis interception state, Vulkan dispatch wrappers, state_tracker pipeline/shader/layout models, many SPIR-V passes (`DescriptorIndexingOOBPass`, `BufferDeviceAddressPass`, `TraceRayPass`, `SanitizerPass`, etc.), SPIRV-Tools validation, debug report naming.
- **Integration role:** This is the instrumentation control plane. It mutates create infos before driver calls, records mapping from internal shader IDs to original SPIR-V and object handles, and ensures runtime loggers can resolve source locations and object context.
- **Risks/edge cases:**  
  - Hard limits (`kMaxInstrumentedShaders`, instruction offset bit budget) can disable instrumentation for large workloads.  
  - Multiple warning/error branches intentionally continue for compatibility (possible partial instrumentation).  
  - Descriptor-buffer setup temporarily mutates shared `instrumentation_bindings_` types and reverts later; correctness depends on ordering.  
  - Deferred ray tracing pipeline path relies on deferred-operation callback ordering assumptions (asserted in comments).  
- **Study notes:** Read in this sequence: device setup -> pipeline/shader create interception -> `InstrumentShader` pass pipeline -> post-create metadata map population -> runtime debug message generation.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/gpuav_shader_instrumentor.h`
- **Purpose:** Declares the `GpuShaderInstrumentor` class and shared instrumentation data structures/constants.
- **Important symbols/config:** `InstrumentedShader`, `kPipelineStageInfoHandle`, `kMaxAdjustedBoundDescriptorSet`, public interception overrides for pipeline/shader/device lifecycle, state fields (`instrumented_shaders_map_`, descriptor layouts/pipeline layouts, mode-specific buffer sizing).
- **Dependencies:** `vvl::DeviceProxy`, descriptor mode/types, chassis metadata structs, SPIR-V interface types, concurrent containers.
- **Integration role:** Defines the long-lived validation object that orchestrates all GPU shader instrumentation and stores cross-call state.
- **Risks/edge cases:** Large mutable surface (`aborted_`, mode-specific layouts, maps, selected shader set) increases coupling with chassis/state_tracker call ordering.
- **Study notes:** Header is the quickest map of responsibilities; implementation details are spread across many pre/post-call hooks.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/mesh_shading.cpp`
- **Purpose:** Registers mesh-shading-specific runtime error decoding for instrumented shaders.
- **Important symbols/config:** `RegisterMeshShadingValidation`, error group `kErrorGroup_InstMeshShading`, subcodes for `SetMeshOutputs` and `TaskPayloadAlways`, setting gate `shader_instrumentation.mesh_shading`.
- **Dependencies:** Error code/header constants and command-buffer error logger registration.
- **Integration role:** Adds targeted VUID mapping and explanatory text for mesh/task shader misuse at runtime.
- **Risks/edge cases:** VUID selection for `OpSetMeshOutputsEXT` is computed from runtime values; correctness depends on encoded payload assumptions. Variable-name/source enrichment is still TODO.
- **Study notes:** Messages include language-specific guidance (GLSL vs HLSL/Slang), making this module useful for developer-facing ergonomics.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/post_process_descriptor_indexing.cpp`
- **Purpose:** Implements post-submission descriptor validation by collecting shader-recorded descriptor accesses and validating them on CPU with descriptor validator logic.
- **Important symbols/config:** `RegisterPostProcessingValidation`, `PostProcessingCbState`, per-CB map `bound_desc_sets_to_pp_buffer_map`, binding `glsl::kBindingInstPostProcess`, setting gate `shader_instrumentation.post_process_descriptor_indexing`.
- **Dependencies:** `DescriptorSetBindings` command history, staging buffers and synchronized copies, `DescriptorValidator`, instrumented shader map (`unique_shader_id -> original SPIR-V / pipeline or shader object`), command error logger metadata.
- **Integration role:** Acts as a second-phase validator: GPU marks what descriptors were actually accessed; CPU then validates only those accesses with accurate command location/object context after completion.
- **Risks/edge cases:**  
  - TODO indicates dummy-buffer fallback issue in buffer/heap modes due to missing bound-set update callback path.  
  - Relies on shader-side metadata packing (`error_logger_i`, `variable_id`, instruction offset).  
  - If command index overflows internal limit, reports generic overflow and cannot validate specific access.  
- **Study notes:** Key flow is pre-submit LUT build -> optional device-to-host staging copy -> completion-time per-access CPU validation.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/register_validation.h`
- **Purpose:** Central declaration hub for instrumentation feature registration/update functions.
- **Important symbols/config:** Registration functions for BDA, post-process descriptor indexing, mesh shading, sanitizer, vertex fetch OOB, shared memory race, trace ray; plus `UpdateAccelerationStructureGpuState`.
- **Dependencies:** `Validator`, `CommandBufferSubState`, `Location`, Vulkan AS build info type.
- **Integration role:** Provides a stable include point for wiring all feature modules into command-buffer setup.
- **Risks/edge cases:** Header only; coordination risk is in callers ensuring all desired registrations are invoked consistently.
- **Study notes:** Useful checklist when auditing which instrumentation families are enabled/connected.

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/sanitizer.cpp`
- **Purpose:** Decodes sanitizer instrumentation errors (undefined/invalid SPIR-V operation conditions) into human-readable diagnostics and pseudo-VUIDs/SPIR-V references.
- **Important symbols/config:** `RegisterSanitizer`, `GetSpirvSpecLink`, error group `kErrorGroup_InstSanitizer`, multiple sanitizer subcodes (divide-by-zero, image gather component, pow/atan2/fminmax domain issues, cooperative matrix alignment), setting gate `shader_instrumentation.sanitizer`.
- **Dependencies:** SPIR-V opcode names (`string_SpvOpcode`), GLSL.std.450 enums, error header constants.
- **Integration role:** Supplies runtime message layer for sanitizer pass results from instrumented shaders.
- **Risks/edge cases:** Some payload decoding uses pointer casts for floats; comments note C++20 `bit_cast` preferred. Vector diagnostics are partial (scalar-only detail in some cases).
- **Study notes:** This module maps to spec guidance rather than Vulkan VUIDs by design (explicit WG rationale in comments).

## `sources/graphics/vulkan-validation-layers/layers/gpuav/instrumentation/shared_memory_data_race.cpp`
- **Purpose:** Registers runtime decoding for shared-memory race detections emitted by instrumentation.
- **Important symbols/config:** `RegisterSharedMemoryDataRaceValidation`, error group `kErrorGroup_SharedMemoryDataRace`, race subcodes (`RaceOnStore`, `RaceOnLoad`, `RaceOnLoadStoreVsAtomic`, `RaceOnAtomic`), packed metadata constants (`kSharedMemoryDataRace_*`).
- **Dependencies:** SPIR-V logging helpers (`FindGlobalName`, `FindShaderSource`), shader constants/error headers, instrumented shader original SPIR-V.
- **Integration role:** Converts compact race metadata into actionable reports: variable name, current invocation, probable conflicting invocation, and conflicting instruction source location when available.
- **Risks/edge cases:** Conflicting instruction offset may be unavailable/sentinel; message degrades gracefully. Correctness depends on exact bit packing and size limits in shader pass (documented in comments).
- **Study notes:** Good example of hybrid signal quality: always reports race type, optionally enriches with source-level second-access location.

