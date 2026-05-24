# Research: sources/graphics/vulkan-validation-layers/layers/sync/sync_access_context.cpp

Source group: `group-022060-471f1271581a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_context.cpp`
- **Purpose:** Implements `AccessContext` state propagation, barrier application, subpass dependency resolution, and range-based access map updates for sync validation.
- **Important symbols/configuration:**
  - `AccessContext::InitFrom(...)` (subpass/external barrier wiring), `Resolve*` family (recursive DAG resolution), `DoUpdateAccessState(...)` (core range update algorithm).
  - Global barrier cache: `kMaxGlobaBarrierDefCount = 8`, `global_barrier_defs_`, `global_barriers_`, `ApplyGlobalBarriers`.
  - Barrier functors: `ApplySingleBufferBarrierFunctor`, `ApplySingleImageBarrierFunctor`, `CollectBarriersFunctor`.
  - `SortedFirstAccesses` precomputes lookup structures after `Finalize()`.
  - `AttachmentViewGen` builds/caches image range generators (including depth/stencil split behavior).
- **Dependencies:** `sync_access_context.h`, `sync_image.h`, `sync_validation.h`, buffer/renderpass/video state trackers, format helpers (`vkuFormat*`).
- **Integration role:** Acts as the central “resource history context” used by command recording/subpass transitions/submit-time sync logic; orchestrates `AccessMap` + `AccessState` interactions.
- **Risks:**
  - Explicit TODO in `InitFrom(const AccessContext&)`: copied `subpass_barriers_`/`dst_external_` may still reference old context.
  - Recursive gap/subpass resolution is complex; subtle iterator/range bugs can produce missed or duplicated synchronization.
  - Global barrier def cap (8) triggers flush/reset path; correctness depends on consistent deferred-application semantics.
- **Study notes:** Track lifecycle invariants (`finalized_`, `next_global_barrier_index`, queue/tag semantics) first; then follow one end-to-end path: update -> barrier apply -> resolve -> hazard query.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_context.h`
- **Purpose:** Declares `AccessContext` API and helper functors/types for range updates, barrier application, subpass actions, and hazard detection entry points.
- **Important symbols/configuration:**
  - `AccessContext::DetectOptions` (`kDetectPrevious`, `kDetectAsync`).
  - `SubpassBarrier`, `ApplySubpassBarrierAction`, `ApplySubpassTransitionBarrierAction`.
  - `AttachmentViewGen` and `SortedFirstAccesses`.
  - Templated traversal/update adapters: `UpdateMemoryAccessState`, `ResolveFromContext`, `EraseIf`, `ActionToOpsAdapter`.
- **Dependencies:** `sync_common.h`, `sync_access_map.h`, `sync_access_state.h`, Vulkan state forward declarations.
- **Integration role:** Contract surface between recording-time state mutation and hazard detection logic; encapsulates map/state internals and exposes structured operations to higher sync validator code.
- **Risks:** API surface is broad and heavily templated; misuse of invariants (must be non-finalized for mutation, valid iterators/ranges) can silently skew state.
- **Study notes:** Read together with `.cpp`; header comments encode important semantic distinctions (single vs multiple independent barriers, layout-transition-specific infill behavior).

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_flags.h`
- **Purpose:** Defines compact 192-bit `SyncAccessFlags` replacement for prior `std::bitset` usage.
- **Important symbols/configuration:**
  - `kWordCount = 3`, `kBitCount = 192`.
  - Bit ops: `set/reset`, `|`, `&`, `~`, `[]`, `none/any`, `HashCombine`.
  - `operator<<` currently constrained by assert to specific internal use pattern.
- **Dependencies:** `utils/hash_util.h`, `<cstring>`.
- **Integration role:** Fundamental bitmask type used across barrier scopes, valid accesses, hazard checks, and hashing.
- **Risks:** Hard-coded width and asserted assumptions in shift operator can break if access index space or usage patterns evolve.
- **Study notes:** This file is small but performance-critical; many higher-level algorithms assume its operations are cheap and exact.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_map.cpp`
- **Purpose:** Implements non-overlapping range map mechanics (`AccessMap`) and traversal helpers (`TAccessMapLocator`, `ParallelIterator`).
- **Important symbols/configuration:**
  - Core map ops: `Insert`, `Split`, `InfillGap(s)`, `LowerBound`, `Erase`, `Assign`.
  - Utility algorithms: free `Split(...)`, `Consolidate(...)`.
  - Locator/iterator mechanics: `TrySeekLocal` optimization, `ComputeDelta`, `NextRange`, mutation-aware reseek.
- **Dependencies:** `sync_access_map.h`.
- **Integration role:** Provides the low-level interval data structure that `AccessContext` uses for all resource-range state tracking and merge/resolve operations.
- **Risks:** Correctness depends on strict non-overlap invariants and precise split behavior; iterator invalidation after modification is explicitly called out.
- **Study notes:** Understand this before `AccessContext::Resolve*`; most complexity there is coordinating two `AccessMap`s via `ParallelIterator`.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_map.h`
- **Purpose:** Declares range-map abstraction and generic infill/update traversal template.
- **Important symbols/configuration:**
  - `AccessMapCompare` comparator supports both range-range and point(lower_bound)-range semantics.
  - `AccessMap` API and invariant comments.
  - `TAccessMapLocator`, `ParallelIterator`.
  - `InfillUpdateRange(...)` template (shared traversal skeleton used by multiple action functors).
- **Dependencies:** `sync_common.h`, `sync_access_state.h`, range/container utilities, STL map/algorithms.
- **Integration role:** Core infrastructure layer between raw address ranges and high-level sync state transitions.
- **Risks:** Comparator semantics are non-trivial; any misuse can corrupt ordering assumptions globally.
- **Study notes:** `InfillUpdateRange` is the generic “engine”; many seemingly different operations in `AccessContext` are specialized uses of this pattern.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_state.cpp`
- **Purpose:** Implements hazard detection, access-state updates/merge, barrier/semaphore application, and pending-barrier machinery.
- **Important symbols/configuration:**
  - Hazard APIs: `DetectHazard(...)`, `DetectAsyncHazard(...)`, `DetectBarrierHazard(...)`, `DetectMarkerHazard`.
  - Update/merge: `Update`, `Resolve`, `SetWrite`, `MergeReads`, `UpdateFirst`.
  - Barrier processing: `ApplyBarrier`, `CollectPendingBarriers`, `PendingBarriers::Apply`, `ApplyBarriers(...)`.
  - Ordering registry: `kOrderingRules`, `GetLayoutOrderingBarrierLookup`.
  - Hazard labeling helpers: `string_SyncHazardVUID`, `GetSyncHazardInfo`.
- **Dependencies:** `sync_access_state.h`, `sync_stats.h`, hashing utilities, algorithm/STL.
- **Integration role:** Encodes the actual synchronization semantics per access/write/read/barrier; `AccessContext` mostly orchestrates these primitives over ranges and context graphs.
- **Risks:**
  - Complex special cases: layout transitions, input attachments, present semantics, queue-order constraints, event scope logic.
  - Manual dynamic memory for multi-read state (`new[]/delete[]`) increases maintenance risk.
  - Several comments indicate approximation/tradeoff areas (possible false positives/ordering simplifications).
- **Study notes:** Read in this order: `Update`/state model -> `ApplyBarrier` semantics -> core `DetectHazard` variants -> `Resolve`; then revisit edge-case branches.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_access_state.h`
- **Purpose:** Declares data model and APIs for per-range access history and hazard evaluation.
- **Important symbols/configuration:**
  - Hazard enums/types: `SyncHazard`, `SyncHazardInfo`, `HazardResult`.
  - Ordering/attachment model: `SyncOrdering`, `AttachmentAccess`, `OrderingBarrier`.
  - Access records: `ReadState`, `WriteState`, `FirstAccess`.
  - Deferred barrier structures: `PendingBarriers` and related structs.
  - `AccessState` members include lazy global-barrier cursor `next_global_barrier_index`.
- **Dependencies:** `sync_common.h`, `sync_barrier.h`, span utilities, optional/string/memory support.
- **Integration role:** Defines semantics contracts consumed by `AccessContext` and barrier construction code.
- **Risks:** State object has many coupled fields/invariants (reads/writes/first_access/barrier chains); partial updates can desynchronize model if not done through provided methods.
- **Study notes:** Header comments are dense and valuable; they explain why model tracks “one read per stage”, first-access closure, and pending barriers.

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_barrier.cpp`
- **Purpose:** Implements conversion from Vulkan stage/access masks to internal sync scopes and constructs `SyncBarrier`.
- **Important symbols/configuration:**
  - Access expansion: `ExpandAccessFlags`, `AccessScopeByStage`, `AccessScopeByAccess`, `AccessScope`.
  - Stage closure: `WithEarlierPipelineStages`, `WithLaterPipelineStages`.
  - `SyncExecScope::MakeSrc/MakeDst` and `SyncBarrier` constructors (including `VkSubpassDependency2` parsing, pNext `VkMemoryBarrier2` support).
  - Special handling for AS copy/build stage/access compatibility and `ALL_COMMANDS` including layout-transition bit.
- **Dependencies:** `sync_barrier.h`, `utils/sync_utils.h`, Vulkan struct helper.
- **Integration role:** Normalizes external Vulkan sync definitions into internal bit-level forms consumed by `AccessState` barrier/hazard logic.
- **Risks:** Any mismatch between spec interpretation and mapping tables/expansion rules propagates system-wide as false positives/false negatives.
- **Study notes:** Validate mental model against `syncAccessMaskByStageBit`/`syncAccessMaskByAccessBit` sources and stage relation tables (`syncLogicallyEarlierStages`, `syncLogicallyLaterStages`).

## FILE: `sources/graphics/vulkan-validation-layers/layers/sync/sync_barrier.h`
- **Purpose:** Declares barrier/scope primitives used by sync validation core.
- **Important symbols/configuration:**
  - `SyncExecScope` (`mask_param`, `exec_scope`, `valid_accesses`).
  - `SyncBarrier` (src/dst exec + access scopes, original Vulkan access masks).
  - `BarrierScope` (adds queue/tag constraints for source-scope checks).
  - `SemaphoreScope` extends `SyncExecScope` with queue id.
- **Dependencies:** `sync_common.h`.
- **Integration role:** Shared contract between barrier construction (`sync_barrier.cpp`) and access-state checks (`ReadState/WriteState::InBarrierSourceScope`, hazard logic).
- **Risks:** Queue/tag defaults (`kQueueIdInvalid`, `kInvalidTag`) are intentional semantic switches; misuse changes matching behavior for record-time vs submit/event-time flows.
- **Study notes:** Keep distinction clear: `SyncBarrier` is barrier definition; `BarrierScope` is runtime filtering context for applying/checking that definition.

