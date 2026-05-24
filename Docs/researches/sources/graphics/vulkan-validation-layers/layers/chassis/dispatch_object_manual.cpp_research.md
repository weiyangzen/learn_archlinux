# Research: sources/graphics/vulkan-validation-layers/layers/chassis/dispatch_object_manual.cpp

Source group: `group-022006-adfab98d6100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-validation-layers/layers/chassis/dispatch_object_manual.cpp`

**Purpose**
- Manual (non-generated) chassis dispatch logic for Vulkan Validation Layers.
- Implements handle wrapping/unwrapping, per-instance/per-device dispatch object registries, and many API-specific fixups where generated wrappers are insufficient.
- Builds `StatelessDeviceData` by querying core/extension properties and features, including promotion “funneling” into Vulkan 1.1/1.2/1.3/1.4 property structs.

**Important symbols / configuration**
- `OBJECT_LAYER_DESCRIPTION`, `DISPATCH_MAX_STACK_ALLOCATIONS`.
- `MarkSupportedExtensionsAsNotEnabled(...)`: updates extension states after runtime support query.
- `StatelessDeviceData::StatelessDeviceData(...)`: major capability aggregation path.
- Global registries/locks: `instance_data`, `device_data`, `instance_mutex`, `device_mutex`, `dispatch_lock`, `last_used_device`.
- `HandleWrapper` statics: `global_unique_id`, `unique_id_mapping`, `wrap_handles`.
- Dispatch accessors: `GetDispatchInstance`, `GetDispatchDevice`, `SetDispatch*`, `FreeDispatch*`, `FreeAllDispatchObjects`.
- Lifecycle helpers: `ASHostGeomCacheInitializer` (safe-struct cache init ordering hack).
- Manual wrapper hotspots:
  - Pipeline creation (`CreateGraphicsPipelines`, `CreateComputePipelines`, RT pipeline variants).
  - Descriptor template shadowing and update buffer rewrite (`BuildUnwrappedUpdateTemplateBuffer` + `UpdateDescriptorSetWithTemplate*`).
  - Deferred operation completion handling (`DeferredOperationJoinKHR`, `GetDeferredOperationResultKHR`).
  - Render pass subpass usage tracking (`UpdateCreateRenderPassState`).
  - Swapchain image wrapper map maintenance.
  - Special pNext/result-copy fixes (`CopyCreatePipelineFeedbackData`, Metal export copy, `pResults` copyback in `QueuePresentKHR`).

**Dependencies**
- Vulkan core + layer interfaces, Vulkan Utility Library safe structs (`vku::safe_*`), generated extension/dispatch helpers, custom containers, locking utils.
- Relies on generated dispatch tables and extension metadata from other chassis/generated units.
- Interacts with state tracker via object dispatch vectors and `LayerObjectTypeId`.

**Integration role**
- Central “glue” layer between loader/driver calls and validation objects.
- Ensures validation sees wrapped handles consistently while drivers receive raw handles.
- Supplies normalized device capabilities consumed by validation logic through `DispatchDevice`/`BaseDevice`.

**Risks / maintenance hotspots**
- High manual surface area: each new extension/API may require bespoke unwrap/wrap/pNext/output-copy behavior.
- Concurrency complexity: multiple shared mutexes + cached `last_used_device`; teardown race assumptions (notably `atexit` path).
- Intentional hard abort on missing device dispatch key can crash apps that invoke Vulkan after static teardown.
- Manual memory management (`new[]`, `malloc/free`) around template/pipeline helpers is error-prone.
- Several TODO/known workaround areas indicate technical debt (`issue #12108`, aliased properties handling).
- Suspicious copy operation in visible code: `driverInfo` populated from `driverName` source in one `memcpy` site (possible copy/paste defect if unchanged upstream).

**Study notes**
- Read alongside generated chassis wrappers to separate “why manual exists” cases.
- Trace one full API (e.g., graphics pipeline create) through validate/record/dispatch to understand lock and state flow.
- Track deferred operation maps carefully; state finalization is split across join/result paths.
- Keep an eye on extension promotion logic; property/feature fallback branches are correctness-critical.

---

## `sources/graphics/vulkan-validation-layers/layers/chassis/layer_object_id.h`

**Purpose**
- Defines `LayerObjectTypeId` enum used to identify validation object categories and enforce construction/destruction ordering conventions.

**Important symbols / configuration**
- `enum LayerObjectTypeId` values:
  - ParameterValidation, Legacy, Threading, ObjectTracker, StateTracker, CoreValidation, BestPractices, GpuAssisted, SyncValidation, GpuDump, MaxEnum.
- File comment notes ordering is enforced in `InitValidationObjects()` rather than by enum mechanics alone.

**Dependencies**
- No heavy includes; consumed broadly by chassis/validation object orchestration code.

**Integration role**
- Shared type key for dispatch vectors, lookup (`GetValidationObject`), and selective release paths (`ReleaseValidationObject` in dispatch device logic).

**Risks / study notes**
- Implicit ordering contract is fragile: changing enum order or `InitValidationObjects()` sequencing can cause lifecycle regressions.
- Any newly added validation component must be integrated in both enum and initialization/destruction order logic.

---

## `sources/graphics/vulkan-validation-layers/layers/chassis/validation_object.h`

**Purpose**
- Declares base classes for instance/device validation modules (`BaseInstance`, `BaseDevice`) and their hook interfaces.
- Provides shared access to dispatch context, enabled features/extensions, device properties, settings, logging, and lock utilities.

**Important symbols / configuration**
- `PipelineStates` alias (`std::vector<std::shared_ptr<vvl::Pipeline>>`).
- `ValidValue` enum (`Valid`, `NotFound`, `NoExtension`).
- `BaseInstance`:
  - Holds instance-level settings/extensions/context.
  - `CopyDispatchState()`, `CopyExtensions()` synchronize late-bound dispatch data.
- `BaseDevice`:
  - Holds device-level references: features, core property structs 1.1–1.4, extension property bundle.
  - Locking: `validation_object_mutex`, `ReadLock()`, `WriteLock()`.
  - Deadlock mitigation: `thread_local WriteLockGuard* record_guard`, `BlockingOperationGuard`, `BeginBlockingOperation()`, `EndBlockingOperation()`.
  - Many virtual hook overloads add chassis-side state parameters around generated methods.
- Includes generated hook declarations:
  - `generated/validation_object_instance_methods.h`
  - `generated/validation_object_device_methods.h`

**Dependencies**
- Error/logging/location subsystems, layer options/settings, dispatch object types, extension helpers, Vulkan utility headers, lock utils.
- Forward-declared chassis state structs used by extended hook signatures.

**Integration role**
- Core abstraction boundary for all validation components; derived validators plug into these interfaces.
- Bridges generated interception framework with custom per-call state threading.

**Risks / study notes**
- Large virtual interface surface: easy to miss an overload variant when adding/changing hooks.
- Locking model is subtle; `record_guard` recursion is explicitly disallowed and blocking-operation sections must be paired correctly.
- Base classes store many references into dispatch-owned state; relies on strict object lifetime/order guarantees from chassis teardown.

