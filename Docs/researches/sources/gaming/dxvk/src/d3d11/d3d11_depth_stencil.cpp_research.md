# Research: sources/gaming/dxvk/src/d3d11/d3d11_depth_stencil.cpp

Source group: `group-017798-1ea0b81196b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk/src/d3d11/d3d11_context.h`
- **Purpose:** Core templated D3D11 context implementation (`D3D11CommonContext<ContextType>`) shared by immediate and deferred contexts; declares nearly all ID3D11DeviceContext methods and internal state/binding/copy/update helpers.
- **Important symbols/config:**
  - `D3D11ContextObjectForwarder<false/true>`: immediate context moves objects; deferred context copies objects so recorded CS chunks can be reused safely.
  - `StagingBufferSize = 256 KiB`, `DebugLazyBinding = Tristate::Auto`.
  - Command emission helpers: `EmitCs`, `EmitCsCmd`, `FlushCsChunk`; chunk rollover optionally triggers `ConsiderFlush` on immediate contexts.
  - State tracking members: `m_state`, `m_csChunk`, `m_csDataType`, `m_estimatedCost`, lazy binding helpers, hazard-resolution helpers.
- **Dependencies:** Heavy coupling to DXVK core (`DxvkDevice`, `DxvkContext`, CS chunks, staging), D3D11 resource/view/state wrappers, and D3D10 multithread lock wrapper.
- **Integration role:** Base execution/state engine for both context types; child classes provide lock behavior and chunk submission (`EmitCsChunk`, flush behavior, sequence tracking).
- **Risks:** Very large API surface + many templated helpers increase maintenance risk; correctness depends on strict dirty-bit and hazard tracking discipline; deferred/immediate behavior divergence is subtle.
- **Study notes:** Read alongside `d3d11_context.cpp` (not included here) for method bodies; focus on dirty-binding pipeline and resource hazard paths first.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_def.cpp`
- **Purpose:** Deferred-context implementation (`D3D11DeferredContext`) for command-list recording, deferred `Map` behavior, and query lifecycle handling.
- **Important symbols/config:**
  - `ExecuteCommandList`/`FinishCommandList`: reset/restore context state around command-list merge/finalization.
  - `Map` only supports `WRITE_DISCARD` and `WRITE_NO_OVERWRITE`; other map modes reject.
  - `MapBuffer` allocates a new slice and records `invalidateBuffer`; `MapImage` chooses direct storage or staging update path.
  - `FinalizeQueries` auto-ends open scoped queries before finishing command list.
- **Dependencies:** `D3D11CommandList`, `D3D11Query`, buffer/texture wrappers, common context helpers (`EmitCs`, `Reset*State`, `AllocStagingBuffer`, `UpdateImage`).
- **Integration role:** Converts API calls into reusable CS chunks plus metadata (resource usage/chunk ids) for later execution by immediate context.
- **Risks:** `Unmap` is no-op (commit-at-map model), so app assumptions about unmap timing can be tricky; map-entry tracking is linear search in vector (fine usually, but can grow with pathological usage).
- **Study notes:** Validate behavior against D3D11 deferred-context rules, especially query begin/end edge cases and `NO_OVERWRITE` precondition enforcement.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_def.h`
- **Purpose:** Deferred-context class declaration and its deferred-only tracking structures.
- **Important symbols/config:**
  - `D3D11DeferredContextMapEntry` stores `ResourceCookie` + mapped pointer metadata.
  - `m_commandList`, `m_mappedResources`, `m_queriesBegun`, `m_chunkId`.
  - `LockContext()` returns default `D3D10DeviceLock()` (effectively no multithread lock enforcement here).
- **Dependencies:** Inherits `D3D11CommonContext<D3D11DeferredContext>`, relies on `d3d11_cmdlist.h`.
- **Integration role:** Declares deferred-specific overrides required by COM API and command-list recording path.
- **Risks:** Lock is nominal/no-op at this layer; thread-safety relies on external usage contract. Parameter typo `Coookie` in declaration is harmless but indicates minor API hygiene issue.
- **Study notes:** Compare with immediate-context header to understand which behaviors are intentionally unsupported on deferred contexts.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_ext.cpp`
- **Purpose:** Implements `ID3D11VkExtContext1` extension methods for both immediate/deferred contexts.
- **Important symbols/config:**
  - Multi-draw methods (`MultiDraw*`) bind argument/count buffers, apply dirty graphics bindings, emit indirect draw commands.
  - `SetDepthBoundsTest`, `SetBarrierControl` push DXVK-specific state.
  - `LaunchCubinShaderNVX` builds `CubinShaderLaunchInfo`, copies params, collects read/write resources, emits CUDA kernel launch command.
  - Explicit `AddCost(GpuCostEstimate::Dispatch)` for launch cost accounting.
- **Dependencies:** Context lock API, DXVK context commands, `d3d11_cuda.h`, device options for barrier controls.
- **Integration role:** Vendor/extension bridge exposing non-core D3D11 features while reusing common context command stream.
- **Risks:** Raw-cast `IUnknown*` to `CubinShaderWrapper*` assumes caller correctness; resource arrays passed as `void* const*` are weakly typed.
- **Study notes:** Extension methods carefully capture by value for deferred contexts; this is a key lifetime safety pattern.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_ext.h`
- **Purpose:** Template declaration of extension-context COM wrapper.
- **Important symbols/config:** Methods for multi-draw indirect/count, depth-bounds, barrier control, and `LaunchCubinShaderNVX`; stores `ContextType* m_ctx`.
- **Dependencies:** `d3d11_interfaces.h` (defines `ID3D11VkExtContext1`).
- **Integration role:** Thin interface adapter forwarding extension calls into context implementation.
- **Risks:** Template interface has minimal validation itself; safety mostly delegated to `.cpp` and caller contracts.
- **Study notes:** Instantiated for both deferred and immediate contexts in `d3d11_context_ext.cpp`.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_imm.cpp`
- **Purpose:** Immediate-context execution engine: command submission, flush scheduling, synchronization, map/unmap semantics, and state swapping.
- **Important symbols/config:**
  - Constructor initializes CS thread recording and default barrier control; destructor forces flush/sync (except module-detach special case).
  - Query handling (`GetData/Begin/End`) integrates stall detection and implicit flush hints.
  - `ExecuteFlush` handles callback fence signaling, debug label reason, command-list flush, staging-memory fencing, and tracker updates.
  - Mapping logic is sophisticated: discard/no-overwrite fast paths, readback paths for mapped images, optional invalidate+preserve to avoid GPU stalls.
  - Memory pressure controls: `ThrottleDiscard`, `ThrottleAllocation`, staging fence stats.
- **Dependencies:** `DxvkCsThread`, sync fences, `D3D10Multithread`, command lists, texture/buffer wrappers, flush tracker/policy.
- **Integration role:** Runtime-critical path that converts D3D11 immediate operations into GPU submissions with heuristics for performance and correctness.
- **Risks:** Flush heuristics and map synchronization are complex and sensitive; wrong sequence tracking can deadlock/stall; many behavior branches depend on resource map mode and usage flags.
- **Study notes:** Prioritize `WaitForResource`, `ExecuteFlush`, and map/unmap image paths when debugging performance or synchronization bugs.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_imm.h`
- **Purpose:** Immediate-context declaration, including synchronization, flush-control, and mapping internals.
- **Important symbols/config:**
  - Core members: `m_csThread`, sequence counters, submission/staging fences, flush tracker, multithread lock object, unresolved-pass flag.
  - Public interop hooks: `Acquire11on12Resource`, `Release11on12Resource`, CS injection helpers.
  - Private methods mirror `.cpp` core flow: `ExecuteFlush`, `ConsiderFlush`, `WaitForResource`, dirty-null application.
- **Dependencies:** `d3d11_context.h`, state-object support, video context, sync/time utilities.
- **Integration role:** Defines immediate context’s ownership of command-thread and flush lifecycle.
- **Risks:** Many mutable counters/fences must stay coherent; friend-heavy design increases coupling.
- **Study notes:** Read together with `d3d11_context_state.h` to understand what “dirty/null bindings” means structurally.

### `sources/gaming/dxvk/src/d3d11/d3d11_context_state.h`
- **Purpose:** Data model for all D3D11 context state and lazy-binding bookkeeping.
- **Important symbols/config:**
  - Per-stage container `D3D11ShaderStageState<T>` and concrete binding structs for CBV/SRV/UAV/samplers.
  - Pipeline state groups: IA, OM, RS, SO, predication, indirect-draw buffers.
  - `D3D11LazyBindings` tracks used/dirty shader stages and binding masks.
  - `D3D11ContextState` aggregates full context state; `D3D11MaxUsedBindings` packs usage ceilings.
- **Dependencies:** Almost all D3D11 wrapper object types (buffers, views, shaders, states, queries).
- **Integration role:** Central backing store used by common/immediate/deferred context methods for Get/Set behavior and incremental rebinding.
- **Risks:** Manual reset loops based on tracked max counts can hide stale state bugs if max counters are wrong; bitmask-based dirty tracking requires careful slot math.
- **Study notes:** This file defines invariants for state restoration and lazy application; understanding it is prerequisite for binding/hazard debugging.

### `sources/gaming/dxvk/src/d3d11/d3d11_cuda.cpp`
- **Purpose:** CUDA NVX interop helpers: wrapper lifetime management and launch-resource collection.
- **Important symbols/config:**
  - `CubinShaderWrapper` destructor destroys `VkCuFunctionNVX` then `VkCuModuleNVX`.
  - `QueryInterface` only supports `IUnknown`.
  - `CubinShaderLaunchInfo::insertResource` detects texture/buffer and inserts unique entries with access flags.
- **Dependencies:** DXVK device/vulkan dispatch, common buffer/texture helpers.
- **Integration role:** Backend helper used by extension context (`LaunchCubinShaderNVX`) to prepare and execute CUDA kernels in DXVK command stream.
- **Risks:** Interface surface is intentionally narrow; unsupported COM QI requests warn only. Resource uniqueness is O(n) vector scan (usually small).
- **Study notes:** Validate lifetime assumptions around NVX objects and ensure driver extension availability is handled upstream.

### `sources/gaming/dxvk/src/d3d11/d3d11_cuda.h`
- **Purpose:** Declarations for CUDA shader wrapper and kernel launch payload.
- **Important symbols/config:**
  - `CubinShaderWrapper` stores `DxvkDevice`, module/function handles, and block dimensions.
  - `CubinShaderLaunchInfo` includes move constructor that repairs internal pointer fields (`params.data()`, `paramSize`, `pExtras`) after move.
  - Resource lists: vectors of `(Rc<DxvkBuffer/Image>, DxvkAccessFlags)`.
- **Dependencies:** DXVK memory/sparse APIs, COM utilities, D3D11 buffer/texture wrappers.
- **Integration role:** Defines transport object captured into CS lambdas for deferred-safe CUDA launches.
- **Risks:** Pointer fix-up in custom move ctor is correctness-critical; any future field changes must keep move invariants intact.
- **Study notes:** Good example of “movable object with self-referential pointers” handling for command capture.

### `sources/gaming/dxvk/src/d3d11/d3d11_depth_stencil.cpp`
- **Purpose:** Implements D3D11 depth-stencil state object creation, normalization, validation, and Vulkan-state translation.
- **Important symbols/config:**
  - Constructor maps D3D11 descriptor to `DxvkDepthStencilState` and normalizes.
  - `NormalizeDesc` enforces canonical defaults when depth/stencil disabled and validates enum ranges.
  - Decode helpers map D3D11 compare/stencil ops to Vulkan ops/state.
  - COM QI supports D3D11, D3D10 compatibility interface, and destruction notifier.
- **Dependencies:** `D3D11StateObject` infrastructure, D3D10 shim class, device child utilities.
- **Integration role:** Immutable pipeline-state object consumed by context OM/depth-stencil binding paths.
- **Risks:** Validation is permissive by range checks; semantic mismatches rely on caller correctness and later pipeline behavior.
- **Study notes:** Useful reference for how DXVK canonicalizes D3D11 descriptors before pipeline use.

### `sources/gaming/dxvk/src/d3d11/d3d11_depth_stencil.h`
- **Purpose:** Declaration of `D3D11DepthStencilState` state object and helper APIs.
- **Important symbols/config:**
  - Exposes `Desc()`, `GetState()` (DXVK-native state), D3D10 iface accessor.
  - Static `NormalizeDesc` + private validators/decoders.
  - Stores original descriptor + translated `DxvkDepthStencilState`.
- **Dependencies:** DXVK device, D3D10 compatibility layer, D3D11 utility/device-child base classes.
- **Integration role:** Type contract used by device creation and context binding code for depth/stencil state.
- **Risks:** Dual-interface support (D3D10 + D3D11) adds COM surface area to maintain.
- **Study notes:** Pair with `.cpp` to understand descriptor normalization rules and interop behavior.

