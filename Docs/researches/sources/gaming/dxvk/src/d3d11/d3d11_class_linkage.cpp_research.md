# Research: sources/gaming/dxvk/src/d3d11/d3d11_class_linkage.cpp

Source group: `group-017796-4620ccbf2e5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/dxvk/src/d3d11/d3d11.def`
- **Purpose:** Windows module-definition file for DXVK’s `D3D11.DLL` exports.
- **Important symbols/config:** Exports exactly 4 entry points with fixed ordinals: `D3D11CoreCreateDevice` `@18`, `D3D11CreateDevice` `@22`, `D3D11CreateDeviceAndSwapChain` `@23`, `D3D11On12CreateDevice` `@24`.
- **Dependencies:** PE/COFF linker behavior on Windows.
- **Integration role:** Provides ABI surface expected by applications and loaders importing `d3d11.dll`.
- **Risks:** Ordinal/name mismatch breaks binary compatibility with callers expecting canonical D3D11 exports.
- **Study notes:** Keep in sync with implementation and with `d3d11.sym` visibility rules.

## `sources/gaming/dxvk/src/d3d11/d3d11.sym`
- **Purpose:** ELF symbol version/visibility script for non-Windows builds.
- **Important symbols/config:** Marks the same 4 public symbols as `global`; everything else is `local: *;`.
- **Dependencies:** GNU/Clang linker symbol version script support.
- **Integration role:** Ensures only D3D11 API entry points are externally visible from the shared object.
- **Risks:** Missing symbol here causes runtime loader failures; over-exporting can create accidental ABI surface.
- **Study notes:** Mirrors `.def`; both files encode the external contract.

## `sources/gaming/dxvk/src/d3d11/d3d11_annotation.cpp`
- **Purpose:** Implements `IDXVKUserDefinedAnnotation` for D3D11 contexts, translating D3D annotations into Vulkan debug labels.
- **Important symbols/config:** `RegisterUserDefinedAnnotation<true/false>` (magic ordinals `28257/28258` in `d3d9.dll`), `BeginEvent`, `EndEvent`, `SetMarker`, `GetStatus`, explicit template instantiation for deferred/immediate contexts.
- **Dependencies:** `D3D11DeferredContext`/`D3D11ImmediateContext`, `DxvkContext`, debug flag `DxvkDebugFlag::Markers`, Win32 `LoadLibraryA`/`GetProcAddress`.
- **Integration role:** Hooks user markers into command stream (`EmitCs`) so GPU capture/debug tools can see labeled regions.
- **Risks:** Reliance on undocumented ordinal exports in `d3d9.dll`; missing module/function silently degrades with logs; event depth mismatch handling is minimal (`EndEvent` returns `0` when empty).
- **Study notes:** Annotation registration is only for immediate context (`!IsDeferred`) and only when markers are enabled.

## `sources/gaming/dxvk/src/d3d11/d3d11_annotation.h`
- **Purpose:** Declares templated annotation wrapper class for D3D11 context types.
- **Important symbols/config:** `D3D11UserDefinedAnnotation<ContextType>`, `IsDeferred` constexpr type trait, state fields `m_eventDepth`, `m_annotationsEnabled`.
- **Dependencies:** `IDXVKUserDefinedAnnotation`, `DxvkDevice` debug flags, forward-declared context classes.
- **Integration role:** Shared interface implementation reused for immediate and deferred contexts.
- **Risks:** Lifetime/refcount delegates to owning context (`m_container`), so correctness depends on container COM behavior.
- **Study notes:** Thin wrapper by design; most behavior is in `.cpp`.

## `sources/gaming/dxvk/src/d3d11/d3d11_blend.cpp`
- **Purpose:** Implements D3D11 blend-state object creation, normalization, validation, and Vulkan translation.
- **Important symbols/config:** `NormalizeDesc`, `PromoteDesc`, `DecodeBlendMode/Factor/Op/LogicOp`, `Validate*` helpers, D3D10 compatibility interface via `m_d3d10`.
- **Dependencies:** Vulkan blend/logic op enums, DXVK state structs (`DxvkBlendMode`, `DxvkMultisampleState`, `DxvkLogicOpState`), D3D11/D3D10 interfaces.
- **Integration role:** Converts API-level blend descriptors into normalized Vulkan pipeline state consumed during bind/pipeline compilation.
- **Risks:** D3D11 vs Vulkan semantic gaps (notably per-target logic ops; warning logged); invalid descriptors rejected with `E_INVALIDARG`; defaults applied when blend disabled.
- **Study notes:** With independent blend disabled, all RT states are forced to RT0 semantics to match Vulkan/global constraints.

## `sources/gaming/dxvk/src/d3d11/d3d11_blend.h`
- **Purpose:** Declares `D3D11BlendState` object and its translation/validation API.
- **Important symbols/config:** `DescType = D3D11_BLEND_DESC1`, accessors for blend/multisample/logic-op state, `PromoteDesc`, `NormalizeDesc`.
- **Dependencies:** DXVK device/state types, D3D10 blend wrapper, destruction notifier.
- **Integration role:** State-object container node used by device/context state binding.
- **Risks:** Header signature typo in `ValidateBlendOperations` parameter name (`SestBlend`) is harmless for ABI but can reduce readability and increase maintenance error risk.
- **Study notes:** Exposes both D3D11 and D3D10-facing interfaces from one underlying state object.

## `sources/gaming/dxvk/src/d3d11/d3d11_buffer.cpp`
- **Purpose:** Implements D3D11 buffer resource creation, validation, view compatibility checks, memory policy, and D3D11on12 import path.
- **Important symbols/config:** Constructor maps `BindFlags/MiscFlags/Usage/CPUAccessFlags` to `DxvkBufferCreateInfo`; `NormalizeBufferProperties`; `GetMemoryFlags`; `GetDescFromD3D12`; `CreateSoCounterBuffer`; sequence tracking support.
- **Dependencies:** DXVK device/buffer/sparse allocator, Vulkan usage/access/stage flags, D3D12 interop (`ID3D12Resource`), D3D10/DXGI wrappers, context debug-name injection.
- **Integration role:** Core translation layer from D3D11 buffer semantics to Vulkan buffer allocation and synchronization capabilities.
- **Risks:** Complex flag matrix means behavior depends heavily on descriptor combinations; sparse/tile pool paths are specialized; `SetEvictionPriority` is stubbed.
- **Study notes:** Supports imported Vulkan buffer handles (11on12), stream-output counter side-buffer, and format-feature gating for SRV/UAV style views.

## `sources/gaming/dxvk/src/d3d11/d3d11_buffer.h`
- **Purpose:** Declares D3D11 buffer wrapper class and helper APIs used across context/resource code.
- **Important symbols/config:** `D3D11_COMMON_BUFFER_MAP_MODE`, `D3D11SOCounter`, slice helpers (`GetBufferSlice*`), sequence-number tracking (`HasSequenceNumber`, `TrackSequenceNumber`, `GetSequenceNumber`), `Get11on12Info`.
- **Dependencies:** DXVK CS/device/resource allocation types, D3D10 buffer compatibility, D3D11on12 structures.
- **Integration role:** Resource object used by view creation, command recording, synchronization heuristics, and interop surfaces.
- **Risks:** Many inline helpers assume valid underlying `m_buffer`; correctness depends on descriptor normalization and lifetime discipline.
- **Study notes:** Sequence-number path is selectively enabled (host-visible, non-indirect, unbound buffers) for hazard tracking.

## `sources/gaming/dxvk/src/d3d11/d3d11_class_linkage.cpp`
- **Purpose:** Implements dynamic shader class linkage and class instance objects, including interface-slot encoding for shader interface dispatch.
- **Important symbols/config:** `D3D11InterfaceInfo::{AddType,AddSlotInfo,EncodeInstanceData}`, `D3D11ClassInstance` ref/private-ref model, `D3D11ClassLinkage::{CreateClassInstance,GetClassInstance,AddType,AddInstance}`.
- **Dependencies:** `dxbc_interface` instance-data encoding (`dxbc_spv::dxbc::InstanceData`), D3D11 class linkage COM interfaces, internal mutex/map storage.
- **Integration role:** Bridges runtime class-instance requests to shader metadata/function table indices used by translated DXBC shaders.
- **Risks:** No dedup/persistent object identity (explicitly noted), so repeated requests yield distinct COM objects; type-name matching uses prefix compare (`strncmp` with type-name length), which may be permissive.
- **Study notes:** Uses lazy/default instance data when app queries instance before shader metadata is known.

## `sources/gaming/dxvk/src/d3d11/d3d11_class_linkage.h`
- **Purpose:** Declares class-linkage data structures and COM objects for D3D11 dynamic shader linking.
- **Important symbols/config:** `D3D11ClassTypeInfo`, `D3D11InterfaceType/Slot`, `D3D11InstanceData`, classes `D3D11InterfaceInfo`, `D3D11ClassInstance`, `D3D11ClassLinkage`.
- **Dependencies:** thread/mutex utilities, hash/map containers, D3D11 device-child base infrastructure.
- **Integration role:** Defines the state model that shader creation/binding code populates and that runtime class-instance APIs consume.
- **Risks:** Shared maps guarded by mutex; contention and ordering correctness matter under multithreaded API use.
- **Study notes:** Distinguishes public COM refcount and private linkage ownership refcount in `D3D11ClassInstance`.

## `sources/gaming/dxvk/src/d3d11/d3d11_cmd.h`
- **Purpose:** Defines lightweight command metadata types for D3D11 command-stream chunk bookkeeping.
- **Important symbols/config:** `enum class D3D11CmdType` (`Draw*` variants), `D3D11CmdDrawIndirectData { offset, count, stride }`.
- **Dependencies:** D3D11 include types only.
- **Integration role:** Shared command descriptors likely used by command recording/execution layers for indirect draw packaging.
- **Risks:** Minimal type set; extension requires careful compatibility with chunk encoding/decoding sites.
- **Study notes:** Pure header-only data declarations, no logic.

## `sources/gaming/dxvk/src/d3d11/d3d11_cmdlist.cpp`
- **Purpose:** Implements deferred command-list container and replay logic onto DXVK CS thread.
- **Important symbols/config:** `AddChunk`, `AddCommandList` (concatenation with chunk-id rebasing), `EmitToCsThread` (dispatch + query finalize + resource seq tracking), `TrackResourceUsage`, `TrackResourceSequenceNumber`.
- **Dependencies:** `D3D11Query`, chunk dispatch callback, resource wrappers (`D3D11Buffer`, `D3D11Texture*` common texture accessors), flush hints (`GpuFlushType`).
- **Integration role:** Enables deferred context command recording and later execution while preserving resource hazard tracking by sequence numbers.
- **Risks:** Correctness depends on sorted/consistent `m_resources` vs chunk order assumptions; command lists are assumed non-empty when merged (comment notes this).
- **Study notes:** Uses stronger implicit flush hints when tracked resources are associated with a chunk to reduce hazard latency.

## `sources/gaming/dxvk/src/d3d11/d3d11_cmdlist.h`
- **Purpose:** Declares `D3D11CommandList` API and internal storage for recorded chunks, queries, and resource tracking metadata.
- **Important symbols/config:** `D3D11ChunkDispatchProc` signature returns sequence number; internal `ChunkEntry`/`TrackedResource`; public methods for append/merge/emit/track.
- **Dependencies:** `d3d11_context.h` types (`DxvkCsChunkRef`, `GpuFlushType`, `D3D11ResourceRef`).
- **Integration role:** Structural container bridging deferred recording and immediate replay.
- **Risks:** Internal vectors grow with recording size; no visible chunk compaction in this unit.
- **Study notes:** Resource tracking is explicit per `(resource, subresource, chunkId)`, then translated to sequence numbers at emit time.

