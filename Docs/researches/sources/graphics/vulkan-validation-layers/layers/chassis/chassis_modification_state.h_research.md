# Research: sources/graphics/vulkan-validation-layers/layers/chassis/chassis_modification_state.h

Source group: `group-022005-d03b326b8382`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/vulkan-validation-layers/layers/chassis/chassis.h`
- **Purpose:** Public/manual chassis entry-point declarations used by generated chassis code. Defines the function pointer typing metadata used for proc-addr routing.
- **Important symbols/config:** `ApiFunctionType` (`Inst`/`Pdev`/`Dev`), `function_data { function_type, funcptr }`, and manual Vulkan interceptor declarations (`CreateInstance`, `CreateDevice`, pipeline/shader/buffer/descriptor/present/tooling/validation-cache functions).
- **Dependencies:** Vulkan C API (`<vulkan/vulkan.h>`); generated `chassis.cpp` references these declarations.
- **Integration role:** Contract boundary between generated dispatch/proc map logic and hand-written implementations in `chassis_manual.cpp`.
- **Risks:** Signature drift versus Vulkan headers or generated call sites; incorrect `function_type` mapping causes bad `vkGet*ProcAddr` behavior.
- **Study notes:** Treat as ABI surface for the layer; changes here ripple into proc lookup tables and loader interaction.

### `sources/graphics/vulkan-validation-layers/layers/chassis/chassis_handle_data.h`
- **Purpose:** Defines compact per-handle auxiliary data passed through `ErrorObject`/`RecordObject`.
- **Important symbols/config:** `CommandBufferData { bool is_secondary; }`; `union HandleData` currently containing only `command_buffer`.
- **Dependencies:** Consumed by chassis/manual interceptors and validation objects; no external includes.
- **Integration role:** Lets stateless and stateful validators share chassis-tracked handle context without each layer recomputing it.
- **Risks:** Union extensibility requires careful initialization/active-member discipline.
- **Study notes:** Current use is in `vkBeginCommandBuffer` to expose secondary-CB state.

### `sources/graphics/vulkan-validation-layers/layers/chassis/chassis_manual.cpp`
- **Purpose:** Hand-written implementations for special Vulkan interceptors where generated generic flow is insufficient.
- **Important symbols/config:**  
  - Proc routing: `GetDeviceProcAddr`, `GetInstanceProcAddr`, `GetPhysicalDeviceProcAddr`, `GetNameToFuncPtrMap()`.  
  - Lifecycle: `CreateInstance/DestroyInstance`, `CreateDevice/DestroyDevice`, `ApplicationAtExit`.  
  - Manual extension/type warnings: `InstanceExtensionWhitelist`, `DeviceExtensionWhitelist`, `OutputLayerStatusInfo`.  
  - Special API paths with shared temp state and parameter mutation fallback: pipeline/shader/buffer/descriptor/present/tooling/validation-cache methods.  
  - Locking model: per-validation-object `ReadLock()` in validate, `WriteLock()` in record/post-record.
- **Dependencies:** `dispatch_object.h`, `validation_object.h`, generated intercept IDs/vectors, state tracker descriptors, core checks, profiling/Tracy macros, safe structs, `chassis_modification_state.h`, dispatch utilities.
- **Integration role:** Central “manual chassis” pipeline: `PreCallValidate -> PreCallRecord -> Dispatch -> PostCallRecord`, with dispatch-object lookup (`GetDispatchInstance/Device`) and per-layer object fanout.
- **Risks:**  
  - Concurrency/ordering bugs from mixed lock scopes and dispatch-object lifetime transitions.  
  - Parameter mutation fallback paths can diverge behavior if modified and original calls differ semantically.  
  - `atexit` cleanup is defensive but sensitive to unusual shutdown sequences.  
  - Intercept vector selection mistakes can skip validators/recorders.  
  - Manual special-casing increases maintenance burden as Vulkan APIs/extensions evolve.
- **Study notes:** This file is the best place to learn non-uniform call handling patterns and how GPU-AV/state tracker/core checks share transient state.

### `sources/graphics/vulkan-validation-layers/layers/chassis/chassis_modification_state.h`
- **Purpose:** Defines stack/transient “bridge” structs to carry data across the four chassis phases for APIs needing mutation, instrumentation, or cached analysis.
- **Important symbols/config:** `CreateShaderModule`, `ShaderObject`, `CreateGraphicsPipelines`, `CreateComputePipelines`, `CreateRayTracingPipelinesKHR`, `CreateDataGraphPipelinesARM`, `CreatePipelineLayout`, `CmdBindDescriptorBuffers`, `ShaderBinaryData`, `CreateBuffer`, plus shader instrumentation metadata types.
- **Dependencies:** SPIR-V module/state types (`state_tracker/shader_module.h`), Vulkan safe structs (`vk_safe_struct`), API utility constants (`kCommonMaxGraphicsShaderStages`).
- **Integration role:** Shared per-call payload used by manual interceptors and validation objects, especially GPU-AV instrumentation paths.
- **Risks:**  
  - Lifetime/ownership mistakes when pointers switch from original to modified safe-struct buffers.  
  - Implicit single-layer assumptions (noted in `CreatePipelineLayout`) can break if multiple layers mutate same state.  
  - Extra transient allocations on hot paths if not carefully bounded.
- **Study notes:** Key to understanding why manual interceptors exist: generated code alone cannot preserve these cross-phase, per-call mutation artifacts.

### `sources/graphics/vulkan-validation-layers/layers/chassis/dispatch_object.h`
- **Purpose:** Core chassis state containers and global dispatch-object registry for instances/devices; also handle wrapping/unwrapping infrastructure.
- **Important symbols/config:**  
  - `StatelessDeviceData` with API version, enabled extensions/features, core/device extension properties, special support flags.  
  - `DispatchInstance` and `DispatchDevice` classes, generated method includes, object dispatch vectors, intercept vectors.  
  - Global map API: `Set/Get/FreeDispatchInstance`, `Set/Get/FreeDispatchDevice`, `FreeAllDispatchObjects`.  
  - `HandleWrapper` with unique-id wrapping, concurrent maps, `HashedUint64`.  
  - `Settings` aggregating global/GPU-AV/sync/gpu-dump knobs and enable/disable masks.
- **Dependencies:** Vulkan headers, generated feature/extension/dispatch tables, logging, custom containers, settings modules, state tracker helpers.
- **Integration role:** Backbone for all interceptor execution: every intercepted call resolves to one of these objects for state, dispatch table access, and validation object fanout.
- **Risks:**  
  - High centrality means lifetime or map corruption is catastrophic.  
  - Handle wrapping correctness depends on global map coherence and unique ID generation.  
  - Concurrency complexity across multiple concurrent maps/mutexes.  
  - Potential typo risk in member naming (`host_imape_copy_props_copy_dst_layouts`) complicates maintenance/searchability.
- **Study notes:** Read alongside constructors/destructors in corresponding `.cpp` to see initialization ordering guarantees for stateless/stateful validation data.

