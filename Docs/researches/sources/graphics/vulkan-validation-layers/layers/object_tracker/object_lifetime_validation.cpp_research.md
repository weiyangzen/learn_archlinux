# Research: sources/graphics/vulkan-validation-layers/layers/object_tracker/object_lifetime_validation.cpp

Source group: `group-022046-226e79046712`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/vulkan-validation-layers/layers/object_tracker/object_lifetime_validation.cpp`

- **Purpose**: Implements runtime object-lifetime tracking and validation for Vulkan instance/device objects, including create/destroy bookkeeping, parent/ownership checks, allocator-consistency checks, leak reporting, and “poisoning” of objects that reference destroyed dependencies.
- **Important symbols/configuration**:
  - `lifetime_set_mutex` + global `lifetime_set`: cross-tracker registry used to detect wrong-parent/device usage across multiple `Tracker` instances.
  - `ObjectState::MakePoisonous`, `Tracker::RegisterPoisonPair(s)`, `Tracker::CheckPoisoning`, `Tracker::DescribePoisonChain`: dependency invalidation pipeline.
  - `Tracker::CreateObject`, `RecordDestroyObject`, `DestroyObjectSilently`, `ValidateDestroyObject`, `CheckObjectValidity`: core state transitions and validation.
  - `Device::ValidateObject` pipeline special case: adds GPL linked-library lifetime checks via `linked_graphics_pipeline_map` and recursive `CheckPipelineObjectValidity`.
  - `is_device_maintenance4_enabled_`: alters poisoning behavior for `VkPipelineLayout` dependency semantics.
  - VUID-driven validation paths (`LogError` with explicit VUID strings) across many pre-call hooks.
- **Dependencies**:
  - Vulkan headers/enums (`vk_enum_string_helper.h`, `vulkan.h`) and generated object type metadata.
  - Layer framework types (`BaseInstance`, `BaseDevice`, `Logger`, `Location`, `ErrorObject`, dispatch accessors).
  - Concurrent containers and locking (`concurrent_unordered_map`, `unordered_set`, `shared_mutex`).
  - Utility helpers (`HandleToUint64`, `FormatHandle`, `FindStructInPNextChain`, object type conversion helpers).
- **Integration role**:
  - Serves as the object-tracker validation object invoked by generated pre/post call hooks.
  - Tracks object graph edges (parent handles + poison relations) and validates handle legality/common-parent constraints at API boundaries.
  - Coordinates with chassis/dispatch to handle wrapped handles, deferred operations, and teardown ordering.
- **Risks / sharp edges**:
  - Concurrency complexity: multiple lock domains (`object_lifetime_mutex`, per-object `poison_lock`, global lifetime set lock) increase deadlock/race risk if lock ordering changes.
  - Known false-positive/limitation areas are explicitly documented (swapchain implicit images, display/displaymode growth behavior).
  - Pipeline-library recursion and deferred-operation post-check callback paths are subtle and easy to regress.
  - Several validations intentionally partial/TODO (e.g., some debug utils instance-object parent checks).
- **Study notes**:
  - Start from lifecycle core: `CreateObject` → `ValidateObject/ValidateDestroyObject` → `RecordDestroyObject`.
  - Then trace poisoning flow with `VkDescriptorSetLayout`/`VkPipelineLayout`/pipeline creation hooks.
  - Review descriptor pool + command pool implicit-child destruction paths (`PreCallRecordReset/Destroy*Pool`).
  - Audit VUID coverage by scanning `PreCallValidate*` methods to map object tracker responsibilities vs chassis responsibilities.

## FILE: `sources/graphics/vulkan-validation-layers/layers/object_tracker/object_lifetime_validation.h`

- **Purpose**: Declares the object-lifetime tracking model and interfaces used by object-tracker instance/device validation objects.
- **Important symbols/configuration**:
  - `ObjectStatusFlags`: `kObjectStatusCustomAllocator`, `kObjectStatusPoisoned`.
  - `ObjectState`: per-handle state (`handle`, `object_type`, `parent_object`, optional `child_objects`, poison graph fields, per-object RW lock).
  - `Tracker`: core engine owning `object_map[kVulkanObjectTypeMax + 1]`, object validation/destruction APIs, poison registration/checking, and instance/device handle context.
  - `Instance` and `Device`: validation-object wrappers around `Tracker` with helper templates and API-specific methods.
  - `ObjectMapGPL linked_graphics_pipeline_map`: tracks linked graphics pipeline library dependencies.
- **Dependencies**:
  - Layer chassis base classes (`validation_object.h`), container utilities (`small_vector`, `span`), generated method includes for per-API hook declarations.
- **Integration role**:
  - Provides typed helper wrappers so generated hook implementations can call `ValidateObject`, `ValidateDestroyObject`, and `RecordDestroyObject` uniformly.
  - Encapsulates special-case behavior in `Device::ValidateObject` (pipeline/GPL handling) while deferring generic checks to `Tracker`.
- **Risks / sharp edges**:
  - Template helpers hide behavior differences (`null_allowed`, `poisoned_object_allowed`), so misuse can silently weaken validation.
  - Public access to `tracker.object_map` from `Device` methods couples implementation strongly to map internals.
  - `child_objects` only for descriptor pools; extending similar implicit-child semantics to new object classes requires careful pattern reuse.
- **Study notes**:
  - Read this header first to understand ownership boundaries (`Tracker` vs `Instance`/`Device`) before diving into `.cpp`.
  - Track where generated method declarations are injected (`generated/object_tracker_*_methods.h`) to connect declarations with the long implementation file.


