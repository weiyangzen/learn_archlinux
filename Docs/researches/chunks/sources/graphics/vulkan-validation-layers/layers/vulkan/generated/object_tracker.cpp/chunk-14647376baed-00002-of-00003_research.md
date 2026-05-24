### `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp` (chunk `00002/00003`)

**Purpose**
- Auto-generated object-lifetime validation/recording glue for many Vulkan extension entry points.
- Implements `Device::PreCallValidate*`, `Device::PostCallRecord*`, `Device::PreCallRecord*`, plus `Instance::*` variants.
- This chunk is dominated by handle validation (`ValidateObject`) and destruction/lifecycle bookkeeping (`ValidateDestroyObject`, `RecordDestroyObject`, `tracker.CreateObject`).

**Important symbols / configuration**
- Core validation flow:
  - `ValidateObject(...)` for handle existence/type/parent checks.
  - `ValidateDestroyObject(...)` + `RecordDestroyObject(...)` for destroy semantics.
  - `tracker.CreateObject(...)` in successful post-call paths (`record_obj.result < VK_SUCCESS` guard).
- Alias/delegation pattern:
  - Many KHR/EXT/AMD/NV wrappers forward to core handlers (example: `PreCallValidate*KHR` -> `PreCallValidate*`).
- `pNext` chain checks:
  - `vku::FindStructInPNextChain<T>` used heavily for extension structs and nested handle validation.
- Compile-time feature/platform gates:
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`
  - `#ifdef VK_USE_PLATFORM_*` (`WIN32`, `ANDROID`, `FUCHSIA`, `METAL`, `QNX`, etc.).
- “Checked by chassis” comments indicate parameter/common-parent checks already handled elsewhere.

**Dependencies**
- Validation-layer infrastructure types/utilities:
  - `ErrorObject`, `RecordObject`, `Location`, `Field`, `Struct`.
  - `kVulkanObjectType*` enums.
  - dispatch linkage via `dispatch_instance_->GetValidationObject(container_type)` when device code validates instance-owned objects (e.g., `VkDisplayKHR`).
- Vulkan extension structs/handles across many domains (video encode, ray tracing, micromap, tensor ARM, CUDA/NVX, optical flow, data graph ARM, swapchain timing/latency, etc.).

**Integration role**
- Acts as generated “object tracker” layer between Vulkan API calls and higher-level validation chassis.
- Ensures cross-extension object parentage/lifetime rules are consistently enforced and object handles are registered/unregistered in tracker state.
- Bridges instance/device tracking domains for shared object classes (notably display/surface related calls).

**Risks / review hotspots**
- Generated breadth increases risk of silent regressions if generator/spec mappings drift (wrong VUID, wrong optionality, wrong parent VUID).
- Heavy duplication/forwarders can hide subtle mismatches between alias APIs and canonical validators.
- `kVUIDUndefined` and `UNASSIGNED-*` markers indicate spec/VUID gaps or intentionally non-specific checks; worth auditing in strict conformance work.
- Platform/beta guarded blocks can be under-tested in common CI paths.
- Chunk is partial (starts/ends mid-function), so full control-flow/context must be verified against neighboring chunks.

**Study notes**
- Trace one full lifecycle pattern end-to-end: `Create*` (`PostCallRecord`) -> use (`PreCallValidate*`) -> `Destroy*` (`PreCallValidateDestroy*` + `PreCallRecordDestroy*`).
- Compare alias wrappers to canonical validators to confirm zero semantic drift.
- Focus on nested `pNext` validation paths; many extension bugs surface there first.
- For debugging false positives/negatives, map emitted VUID strings in this file to spec sections and generator inputs.
