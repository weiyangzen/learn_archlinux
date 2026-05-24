# Research: sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_instruction.cpp

Source group: `group-022051-3c7125044c32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/ray_tracing_state.h`
- **Purpose**: Declares state-tracker objects for Vulkan acceleration structures (`NV` and `KHR`) plus extensible sub-state hooks.
- **Important symbols/config**
  - `AccelerationStructureNV`: `Bindable` object with queried memory requirements (`object/build scratch/update scratch`), build metadata, and `BindableLinearMemoryTracker`.
  - `AccelerationStructureKHR`: `StateObject` using variant creation info (`CreateInfo1` vs `CreateInfo2KHR`), tracked build info/ranges, opaque handle, atomically stored runtime device address.
  - `BufferAndOffset`: safe ephemeral return for backing buffer lookup.
  - Sub-state types: `AccelerationStructureNVSubState`, `AccelerationStructureKHRSubState` with `Destroy`/`NotifyInvalidate` forwarding.
- **Dependencies**: `device_memory_state.h`, `buffer_state.h`, generated dispatch (`DispatchGetAccelerationStructureMemoryRequirementsNV`), safe Vulkan wrappers.
- **Integration role**: Core AS state model used by validation passes for memory binding, build/update correctness, device-address-based checks, and extensibility via per-feature sub-states.
- **Risks**:
  - `GetFirstValidBuffer` explicitly warns returned buffer may become stale; caching it can create validation bugs.
  - Multiple creation-info paths increase branching and potential mismatch bugs in downstream checks.
  - NV memory requirement checks rely on explicit “checked” booleans; missed toggles can hide/report wrong diagnostics.
- **Study notes**: Follow implementation of `Build`, `LinkChildNodes`, and downstream consumers of `build_geometry_info` / `build_range_infos` to understand exact validation points.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/render_pass_state.cpp`
- **Purpose**: Implements render pass/framebuffer state construction, including dependency DAG, implicit barriers, attachment transition modeling, and dynamic-rendering variants.
- **Important symbols/config**
  - `ImplicitDependencyFromExternal/ToExternal`: spec-derived fallback dependencies.
  - `RecordRenderPassDAG`: builds per-subpass dependency structure, self-dependencies, and async-subpass list.
  - `AttachmentTracker`: computes first/last attachment use (including multiview) and per-subpass/final layout transitions.
  - `IsRenderPassMultiViewEnabled`, `IsRenderPassTileShadingEnabled`: feature detection from create-info or dynamic rendering info.
  - `RenderPass` constructors: classic RP (`vkCreateRenderPass[2]`) and dynamic-rendering proxy objects (`VkRenderingInfo`, inheritance, pipeline rendering CI).
  - `Framebuffer::LinkChildNodes/Destroy`: parent-child graph management with image views.
- **Dependencies**: `render_pass_state.h`, image state, safe struct helpers, math/bit utilities, Android/QCOM extension structs via pNext parsing.
- **Integration role**: Provides normalized RP semantics so validation code can handle classic and dynamic rendering uniformly (attachment usage, view masks, transitions, barriers).
- **Risks**:
  - Constructor-time `const_cast` initialization pattern is subtle; later mutation assumptions must hold.
  - DAG async detection is cubic (`O(N^3)`), acceptable for small N but can regress on pathological subpass counts.
  - Several behaviors intentionally proceed despite invalid dependencies (to keep internal model usable); consumers must not assume spec-valid input.
- **Study notes**: Trace `subpass_dependency_infos`, `attachment_first_subpass/last_subpass`, and `subpass_transitions` consumers in sync/layout validation.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/render_pass_state.h`
- **Purpose**: Declares `RenderPass`/`Framebuffer` state objects and dependency/transition data structures.
- **Important symbols/config**
  - `SubpassDependencyInfo`: explicit + implicit external barriers, map of src→dst deps, async predecessors.
  - `RenderPass` immutable fields: create info, dynamic-rendering flags, multiview/tile-shading flags, dependency/transition caches.
  - Helper API: `UsesColorAttachment`, `UsesDepthStencilAttachment`, `UsesNoAttachment`, dynamic rendering getters.
  - `Framebuffer`: owns create info, associated render pass state, and attachment image-view states.
- **Dependencies**: `state_object.h`, Vulkan safe structs, STL map/vector/smart pointers.
- **Integration role**: Shared contract for pipeline, command buffer, and sync validation logic that needs rendering topology and attachment semantics.
- **Risks**:
  - Dual-mode (`classic` vs `dynamic`) object has many nullable/alternative fields; misuse can cause wrong branch assumptions.
  - `UsesNoAttachment` semantics intentionally differ for dynamic rendering; callers must use helper not ad-hoc checks.
- **Study notes**: Map each accessor to its constructor-populated source field to avoid mixing inherited/dynamic/classic paths.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/sampler_state.cpp`
- **Purpose**: Implements hashing/equality helpers and sampler state object construction/comparison utilities.
- **Important symbols/config**
  - `DescriptorSlot`, `SamplerUsedByImage`: equality + hash for descriptor linkage maps.
  - `vvl::Sampler`: stores safe create info, extracted YCbCr conversion handle, custom border color info.
  - `vvl::SamplerYcbcrConversion`: stores create info, format features, external format; `operator!=` for structural mismatch checks; `Describe()` for diagnostics.
- **Dependencies**: `hash_util`, image utils (`GetExternalFormat`), Vulkan enum string helpers.
- **Integration role**: Enables descriptor/image-sampler compatibility checks and readable error messages for YCbCr conversion mismatch.
- **Risks**:
  - `operator!=` field list must stay in sync with relevant spec constraints; omissions cause false negatives.
  - Border/custom conversion pNext parsing depends on chain correctness at creation time only.
- **Study notes**: Cross-check where `Describe()` is used in validation errors to see which mismatches are surfaced to users.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/sampler_state.h`
- **Purpose**: Declares sampler-related state types shared across descriptor/pipeline tracking.
- **Important symbols/config**
  - Hashable key structs: `DescriptorSlot`, `SamplerUsedByImage` + `std::hash` specializations.
  - `Sampler`: `StateObject` + sub-state manager; captures `VkSamplerCreateInfo`, linked conversion, custom border color.
  - `SamplerSubState`: extension hook pattern with destroy/invalidate callbacks.
  - `SamplerYcbcrConversion`: persistent conversion state with feature/external-format metadata and comparison helpers.
- **Dependencies**: `state_object.h`, safe Vulkan wrappers, C++ hash/string utilities.
- **Integration role**: Common typed objects used by descriptor validation and shader resource analysis for sampler semantics.
- **Risks**:
  - Inline pNext extractors (`GetConversion`, `GetCustomCreateInfo`) silently default when absent; callers must distinguish “unset” vs “set-to-default”.
- **Study notes**: Compare with descriptor set layout checks to understand how `DescriptorSlot`/`SamplerUsedByImage` join shader static use with bound resources.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/semaphore_state.cpp`
- **Purpose**: Implements semaphore state machine for binary/timeline semaphores, queue/host signal-wait tracking, retirement, import/export scope handling, and swapchain linkage.
- **Important symbols/config**
  - Internal helpers: `CanSignalBinarySemaphoreAfterOperation`, `CanWaitBinarySemaphoreAfterOperation`, `GetExportHandleTypes`.
  - `Semaphore::TimePoint`: per-payload pending state (`signal_submit`, waits, acquire op, promise/future sync).
  - Core ops: `EnqueueSignal`, `EnqueueWait`, `EnqueueAcquire`, `RetireWait`, `RetireSignal`, `RetireTimePoint`.
  - Query/validation helpers: `CanBinaryBeSignaled/Waited`, `HasResolvingTimelineSignal`, pending submission/dependency getters, max-diff threshold check.
  - External interop: `Import`, `Export`, scope transitions (`internal`, `external temporary`, `external permanent`), optional Metal-export handling.
- **Dependencies**: queue/device/swapchain state, math/container utils, error logging, futures/promises, shared mutex locking.
- **Integration role**: Central synchronization truth source feeding submit-time and lifetime/in-use validation, including cross-queue progress and host-side operations.
- **Risks**:
  - Complex concurrency + retirement ordering; subtle races avoided via locks/futures but fragile to behavioral changes.
  - External semaphore semantics are intentionally less observable; internal model falls back to conservative assumptions.
  - Binary payload emulation over monotonic timeline map is nontrivial; wrong payload selection can cascade into false VU hits.
- **Study notes**: Follow call sites around queue submission and WSI acquire/present flow to see how `swapchain_wait_info_` and acquire transitions are consumed.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/semaphore_state.h`
- **Purpose**: Declares semaphore state model API and data layout used by queue/sync validation.
- **Important symbols/config**
  - Enums: `OpType` (`none/wait/signal/binary acquire`) and `Scope` (`internal/external temp/external perm`).
  - `SemOp`, `TimePoint`, `SwapchainWaitInfo`, `SemaphoreInfo` lightweight structs.
  - Public API for enqueue/retire/query/import-export/swapchain metadata.
  - Internal state: ordered `timeline_` map keyed by payload, `completed_`, `current_payload_`, `smallest_pending_signal_value_`, lock.
- **Dependencies**: `state_object.h`, submission reference, futures, shared mutex, optional/map.
- **Integration role**: Interface boundary between synchronization trackers and the concrete state machine in `.cpp`.
- **Risks**:
  - API allows both queue-thread and validation-thread waits; callers must pass correct `queue_thread`/location context.
  - Some semantics rely on asserts (e.g., internal invariants) and may degrade in release if misused upstream.
- **Study notes**: Pair each public method with its locking/retirement semantics in `.cpp` before modifying validation sequencing logic.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_instruction.cpp`
- **Purpose**: Implements lightweight SPIR-V instruction abstraction and image-instruction classifier for static analysis and instrumentation.
- **Important symbols/config**
  - `Instruction` constructors parse raw words, infer type/result operand indices (`SetResultTypeIndex`), optional debug mirrors.
  - Inspection helpers: `Describe`, `GetConstantValue`, `GetBitWidth`, `StorageClass`, constant/spec-constant predicates, access-chain predicates.
  - Mutation helpers (GPU-AV/linking): `Fill`, `AppendWord`, `UpdateWord`, `ReplaceResultId`, `ReplaceOperandId`, `ReplaceLinkedId`, `FreezeSpecConstant`, `SetNewOpcode`.
  - `ImageInstruction`: opcode-based flags for dref/sample/offset/signedness behavior and optional image operand bits.
  - `GetCalledFunctionId`: supports normal calls plus selected cooperative-matrix/tensor callback patterns.
- **Dependencies**: SPIR-V headers, generated grammar helper (`OperandInfo`, operand positions), shader module helpers, enum string functions.
- **Integration role**: Foundational utility used by shader-module parsing and GPU-assisted transformations without requiring full IR framework.
- **Risks**:
  - `ReplaceLinkedId` is manual opcode switch; new opcodes can assert/fail until explicitly added.
  - Many helpers assume prior validation/folding (assert-heavy); malformed/unfolded input can break analysis paths.
- **Study notes**: Review generated operand metadata usage to reduce hardcoded operand logic over time.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_instruction.h`
- **Purpose**: Declares `spirv::Instruction` and `ImageInstruction` interfaces used for SPIR-V parsing and targeted rewrites.
- **Important symbols/config**
  - Compact word storage via `small_vector` with tuned inline capacity.
  - APIs for opcode/length/typed operand access, type/result IDs, textual describe, constant/type helpers, mutable rewrite operations.
  - Position tracking (`position_offset_`) preserves original instruction mapping for instrumentation diagnostics.
- **Dependencies**: SPIR-V core header, custom containers/span/small_vector, generated operand info (forward-declared).
- **Integration role**: Core “unit of analysis” consumed by `shader_module.cpp` and GPU-AV logic.
- **Risks**:
  - `GetAsString` assumes valid null-terminated SPIR-V string encoding from upstream validation.
  - Raw-byte access and mutation APIs are powerful; misuse can desync logical invariants (`Length`, operand kinds).
- **Study notes**: Understand which methods are read-only analysis vs GPU-AV mutation to avoid cross-purpose coupling.

## `sources/graphics/vulkan-validation-layers/layers/state_tracker/shader_module.cpp`
- **Purpose**: Main SPIR-V static analysis engine for validation layers: parses module instructions, builds definitions/decorations/execution modes, entrypoint/resource/interface models, and many query utilities.
- **Important symbols/config**
  - Decoration/execution-mode aggregators: `DecorationBase/Set`, `ExecutionModeSet`.
  - Parsing pipeline in `Module::StaticData`:
    - Instruction linear parse and `definitions` table.
    - Collect op-specific indices (variables, entrypoints, image ops, atomics, decorations, debug metadata, capabilities, cooperative/tensor ops).
    - Build function param→arg mapping, variable access maps, type-struct models, static image accesses, entrypoint objects.
  - Entry/resource/interface models:
    - `EntryPoint`: accessible ID closure, stage/resource interface extraction, built-in write detection.
    - `VariableBase`, `StageInterfaceVariable`, `ResourceInterfaceVariable`, `PushConstantVariable`, `TaskPayloadVariable`.
    - Descriptor typing (`GetPotentialDescriptorType`, `GetAllDescriptorTypes`), sampler-image linkage (`samplers_used_by_image`), array/index const-ness tracking.
  - Rich type/introspection utilities:
    - type description/name/decorations, layout/size computations, numeric type and format mapping, tensor compatibility, interface slot accounting, atomic info, storage class checks.
  - Factory bridge: `vvl::CreateSpirvModuleState` honors global settings for SPIR-V storage/parse.
- **Dependencies**: SPIR-V grammar/validation helpers, Vulkan format utils, layer options, hash/math/container utilities, shader debug info extensions.
- **Integration role**: Supplies almost all shader-facing validation with structured semantic data (entrypoint interfaces, descriptors, execution modes, type/layout facts, static accesses).
- **Risks**:
  - High complexity and many extension-specific branches; easy to regress uncommon paths (data graph, tensor, descriptor heap, cooperative ops).
  - Some TODOs/known fallbacks (e.g., spec-const/runtime array sizing returning safe defaults) can reduce precision.
  - Performance-sensitive: single-pass collector grows many side tables; changes can impact pipeline creation latency.
- **Study notes**:
  - Start from `Module::StaticData` build order; many later invariants depend on that sequencing.
  - Track assumptions guarded by `spirv-val` comments/asserts; these define trust boundaries for parser simplifications.


