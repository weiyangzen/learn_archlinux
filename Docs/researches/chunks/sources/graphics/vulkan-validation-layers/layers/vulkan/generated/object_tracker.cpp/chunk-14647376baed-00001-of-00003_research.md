## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp` (Chunk 1/3)

### Purpose
Generated object-lifetime validation glue for Vulkan Validation Layers. This chunk implements `Instance`/`Device` pre-call validation and post-call recording hooks to:
- verify handle validity/parentage before API execution,
- track object creation/destruction,
- report and clean leaked Vulkan objects at instance/device teardown.

### Important symbols and configuration
- Locking:
  - `Device::ReadLock()` / `WriteLock()` using `validation_object_mutex`.
- Leak handling:
  - `ReportUndestroyedObjects`, `DestroyLeakedObjects`, `FindLeakedObjects`, `ReportLeakedObjects`, `DestroyUndestroyedObjects`.
- Core validation/recording primitives:
  - `ValidateObject(...)`, `ValidateDestroyObject(...)`, `RecordDestroyObject(...)`, `tracker.CreateObject(...)`.
- Call lifecycle structure:
  - `PreCallValidate*` for checks, `PostCallRecord*` for successful create/enumerate tracking, `PreCallRecord*` for destroy tracking.
- Generated VUID wiring:
  - Explicit VUID strings and many `"UNASSIGNED-..."` fallbacks.
- Extension/platform gates:
  - `#ifdef VK_USE_PLATFORM_*` (Win32/Xlib/Xcb/Wayland/Android/Fuchsia),
  - extension branch `extensions.vk_google_surfaceless_query`.
- Alias forwarding:
  - KHR aliases often delegate to core implementations (e.g., `...KHR` calling non-KHR helper).

### Dependencies
- Includes `object_tracker/object_lifetime_validation.h`.
- Relies on shared validation framework types/utilities:
  - `ErrorObject`, `RecordObject`, `Location`, `Field`, `Struct`, `Func`,
  - `vku::FindStructInPNextChain<T>()`,
  - dispatch bridge (`dispatch_instance_->GetValidationObject(container_type)` for cross-instance surface checks).

### Integration role
- Acts as the generated “object tracking layer” between Vulkan API entrypoints and the rest of validation.
- Complements chassis-level parameter checks (many comments indicate checks already done by chassis), while this file focuses on handle lifetime/ownership consistency.
- Central to extension-heavy coverage: queue submit/present paths, swapchain/surface, video session handles, sync/memory/buffer/image/pipeline objects, and pNext-embedded handles.

### Risks / caveats
- Generated file: manual edits are non-authoritative and can be overwritten.
- Correctness is sensitive to:
  - `optional` boolean passed to `ValidateObject` (null-allowed vs required),
  - VUID string mapping quality,
  - pNext chain traversal breadth for new extension structs.
- Mixed responsibility with chassis can hide gaps if either side changes assumptions.
- Chunk ends mid-function (`PreCallValidateCmdDrawIndirectCountKHR`), so full coverage/order cannot be concluded from this partial view.

### Study notes
- The dominant pattern is repeatable and grep-friendly:
  - create path: `PostCallRecordCreate* -> tracker.CreateObject`,
  - destroy path: `PreCallValidateDestroy* + ValidateDestroyObject`, then `PreCallRecordDestroy*`.
- For deep understanding, compare generator logic (`object_tracker_generator.py`) against emitted wrappers to see how handle metadata/VUID tables are produced.
- Pay special attention to cross-object-parent validation in surface/swapchain flows and pNext structs carrying handles (common source of subtle validation bugs).
