# Research: sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_validation_pipeline.cpp

Source group: `group-022031-9075643f0ec4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav.h`
- **Purpose:** Main public core interface for GPU-AV. Declares instance/device-layer objects (`gpuav::Instance`, `gpuav::Validator`) and most interception hooks used across setup, recording, resource tracking, and validation.
- **Important symbols/config:**
  - `Instance : vvl::InstanceProxy` manages device-creation-time feature/property adjustments (`AddFeatures`, `ReserveBindingSlot`, post-`GetPhysicalDeviceProperties*` hooks).
  - `Validator : GpuShaderInstrumentor` is the device-side orchestrator (buffer creation/bind hooks, draw/dispatch/trace/copy hooks, object `Created(...)` callbacks, protected/unprotected checks).
  - Global internal resources: `shared_resources_cache`, `global_indices_buffer_`, `global_resource_descriptor_buffer_`, `global_resource_descriptor_heap_`, `gpu_resources_manager_`.
  - Descriptor buffer/heap tracking structs (`descriptor_buffer`, `resource_heap`) for `VK_EXT_descriptor_buffer` and `VK_EXT_descriptor_heap`.
- **Dependencies:** State tracker (`vvl::*` objects), chassis modification structs, instrumentation subsystem, descriptor-validation subsystem, VMA-backed resource abstractions (`vko::*`).
- **Integration role:** Central contract tying together feature forcing, command-time instrumentation setup, resource lifecycle, and validation command injection.
- **Risks/notes:**
  - Very broad API surface; behavior is distributed across multiple `.cpp` units, increasing coupling risk.
  - Two `timeline_khr_` flags exist (`Instance` and `Validator`); verify no drift between instance-time decision and device-time use.
  - Lazy global buffers are convenient but require careful teardown ordering (handled elsewhere).

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_constants.h`
- **Purpose:** Shared constants for GPU-AV shader/CPU protocol.
- **Important symbols/config:**
  - `cst::total_internal_descriptors = 64` (internal descriptor reservation budget).
  - Stream output layout offsets:
    - `stream_output_flags_offset = 0`
    - `stream_output_size_offset = 1`
    - `stream_output_data_offset = 2`
  - Flag bit: `inst_buffer_oob_enabled = 0x1`.
- **Dependencies:** Used by shader instrumentation and command-side post-processing logic.
- **Integration role:** Defines ABI-like layout contract for instrumented shader output buffers.
- **Risks/notes:** Offset/schema changes must stay synchronized with shader code and host-side decoding; mismatch would corrupt diagnostics.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_features.cpp`
- **Purpose:** Implements `Instance::AddFeatures`, which opportunistically enables Vulkan features/extensions required by GPU-AV and emits warnings for adjustments.
- **Important symbols/config:**
  - Extension query helpers: `GetAvailableExtensions`, `IsExtensionAvailable`.
  - Feature-chain probing via `VkPhysicalDeviceFeatures2` + many `*Features*` structs in `pNext`.
  - Conditional forcing/addition for timeline semaphore, memory model, BDA, scalar layout, 8/16-bit storage, shader int8, robustness2, cooperative matrix robust access.
  - Uses `gpuav_settings` flags (notably `force_on_robustness`, debug options).
- **Dependencies:** Dispatch layer (`DispatchGetPhysicalDeviceFeatures2`, enumerate extensions), `vku::FindStructInPNextChain`, `vku::AddToPnext`, `vku::AddExtension`.
- **Integration role:** Early mutation of `VkDeviceCreateInfo` so later GPU-AV setup/instrumentation has required capabilities when possible.
- **Risks/notes:**
  - Mutates app-requested feature/extension set; correctness depends on accurate support checks (done defensively).
  - Potential ownership/lifetime sensitivity when creating missing `pEnabledFeatures` structure; relies on surrounding safe wrapper behavior.
  - Warning text is critical for debuggability since behavior can differ from app’s original create info.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_record.cpp`
- **Purpose:** Implements most command/resource record hooks that modify create infos, register validations, and inject pre-action GPU-AV work for draw/dispatch/ray tracing/copy paths.
- **Important symbols/config:**
  - Buffer create-time usage upgrades in `PreCallRecordCreateBuffer` (adds storage/transfer bits for validation needs; aligns index buffers).
  - Descriptor-buffer tracking sets (`resource_handles_`, `resource_memory_handles_`), null-descriptor memory initialization (`SetMemoryWithNullDescriptor`).
  - Central pre-action bridge: `PreCallActionCommand` -> `PreCallSetupShaderInstrumentationResources`.
  - Command hooks call `valcmd::*` validators (`CountBuffer`, `FirstInstance`, `DrawMeshIndirect`, `DispatchIndirect`, `TraceRaysIndirect`, `CopyBufferToImage`, etc.).
  - `PreCallRecordBeginCommandBuffer` registers instrumentation validators and debug subsystems.
  - Protected/unprotected resource checks for buffers/images/tensors.
- **Dependencies:** `valcmd` modules, instrumentation registrars, state tracker (`LastBound`, `CommandBufferSubState`), dispatch calls for map/fill/submit/wait.
- **Integration role:** Main runtime interception layer where per-command validation resources are prepared and specific GPU-side checks are scheduled.
- **Risks/notes:**
  - `PostCallRecordBindBufferMemory2` loop uses `pBindInfos->...` instead of `pBindInfos[i]...`; likely indexing bug (reuses first entry repeatedly).
  - Null-descriptor initialization may block (`QueueWaitIdle` + fence wait), potentially expensive at allocation/bind time.
  - Multiple address-range-based paths currently include TODO links; coverage may be incomplete for edge cases.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_settings.cpp`
- **Purpose:** Implements `GpuAVSettings` behavior helpers, toggles, shader-selection matching, and Tracy logging.
- **Important symbols/config:**
  - Capability aggregators: `IsShaderInstrumentationEnabled`, `IsSpirvModified`, `IsBufferValidationEnabled`.
  - Bulk toggles: `DisableShaderInstrumentationAndOptions`, `SetBufferValidationEnabled`, `SetOnlyDebugPrintf`.
  - Shader name filtering: `SetShaderSelectionRegexes`, `MatchesAnyShaderSelectionRegex`.
  - Diagnostics dump: `TracyLogSettings` under `TRACY_ENABLE`.
- **Dependencies:** `<regex>`, Tracy profiling macros.
- **Integration role:** Policy/control plane consumed by setup/feature/record code paths to decide what instrumentation and validations are active.
- **Risks/notes:**
  - `MatchesAnyShaderSelectionRegex` recompiles regex objects on each call; can be costly for large shader counts.
  - No visible exception handling for invalid regex patterns (`std::regex` construction can throw), so upstream validation of input patterns matters.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_settings.h`
- **Purpose:** Declares full GPU-AV runtime configuration schema and helper APIs.
- **Important symbols/config:**
  - Major toggles: robustness forcing, shader selection, per-feature validation toggles, debug options.
  - Command index buffer model: `invalid_index_command`, `indices_buffer_count`.
  - Nested `ShaderInstrumentation` feature switches (descriptor checks, BDA, mesh, trace ray, sanitizer, etc.).
  - DebugPrintf/DebugDescriptor split controls.
- **Dependencies:** Shared by multiple GPU-AV units; defaults expected to match layer JSON config.
- **Integration role:** Single source of truth for enabling/disabling GPU-AV capabilities and debug behavior.
- **Risks/notes:** Large option surface increases interaction complexity; helper methods in `.cpp` are essential to keep coherent “mode” transitions.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_setup.cpp`
- **Purpose:** Device/setup lifecycle implementation: object substates, VMA bootstrap, feature-gated setting adjustments, internal buffer allocation, teardown support.
- **Important symbols/config:**
  - `Created(...)` overloads attach GPU-AV substate objects to tracked Vulkan objects.
  - VMA dispatch trampolines + `UtilInitializeVma` for allocator creation with BDA flag.
  - `Instance::PreCallRecordCreateDevice` forwards then calls `AddFeatures` (Vulkan 1.1+ gate).
  - `Validator::FinishDeviceSetup` builds instrumentation bindings, initializes parent instrumentor, settings, VMA, descriptor set manager, index buffer, optional transfer queue for null descriptor fills.
  - Lazy allocators: `GetGlobalDescriptorBuffer`, `GetGlobalDescriptorHeap`.
  - `setting::*` strategy objects used in `InitSettings` to disable unsupported options with warnings.
  - `InternalVmaError` hard-disables GPU-AV on internal allocator failure.
- **Dependencies:** State tracker internals, dispatch, VMA, GLSL binding constants, descriptor-check setup.
- **Integration role:** Converts configured/requested GPU-AV behavior into concrete runtime resources and enforces capability-based downgrades.
- **Risks/notes:**
  - Explicitly mutates/limits descriptor-related reported capacities; downstream tools/apps may see adjusted limits.
  - Descriptor-buffer mode with `maxResourceDescriptorBufferBindings == 1` disables major functionality.
  - Teardown ordering is carefully managed (`DestroySubstate` before cache/resource destruction); regressions here can cause use-after-free during leaked-object cleanup.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_validation_pipeline.cpp`
- **Purpose:** Implements helper utilities for GPU-AV internal compute validation pipelines and temporary state restoration around injected work.
- **Important symbols/config:**
  - `internal::CreateComputePipelineHelper` builds DS layout, pipeline layout, shader module, compute pipeline.
  - `internal::DestroyComputePipelineHelper` cleanup counterpart.
  - `internal::GetDescriptorSetHelper` fetches managed descriptor sets from command-buffer GPU resource manager.
  - `internal::BindShaderResourcesHelper` pushes constants, updates descriptors, binds desc set.
  - `RestorablePipelineState::Create/Restore` snapshots and restores pipeline/shader-object bindings, descriptor sets, push descriptors, push constants, and dynamic rendering state.
- **Dependencies:** Dispatch functions, command buffer substate, state tracker (`LastBound`, shader objects, render pass state), GLSL binding constants.
- **Integration role:** Infrastructure enabling GPU-AV to inject compute passes without permanently disturbing app command-buffer state.
- **Risks/notes:**
  - Dynamic rendering handling intentionally partial (`use_dynamic_rendering_inherited` not handled).
  - Restoration correctness is critical; any missed state can cause hard-to-debug app behavior changes.

---

### FILE: `sources/graphics/vulkan-validation-layers/layers/gpuav/core/gpuav_validation_pipeline.h`
- **Purpose:** Declarations/templates for validation compute pipeline helpers and RAII state restoration.
- **Important symbols/config:**
  - `BoundStorageBuffer` helper struct.
  - `internal::*` helper declarations.
  - `template <typename ShaderResources> class ComputePipeline` encapsulates create/destroy and descriptor/push-constant binding for validation shaders.
  - `class RestorablePipelineState` RAII wrapper (captures in ctor, restores in dtor).
- **Dependencies:** Vulkan headers, safe structs, push-constant data structures, command-buffer substate types.
- **Integration role:** Reusable API layer for building many validation commands with minimal boilerplate; keeps pipeline-injection patterns consistent.
- **Risks/notes:**
  - Template contract (`ShaderResources` static/dynamic API shape) is implicit; misuse causes compile-time friction.
  - RAII destructor restoration is convenient but assumes lifetime boundaries align with command injection scopes.

