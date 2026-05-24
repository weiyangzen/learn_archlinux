# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp/chunk-14647376baed-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp/chunk-14647376baed-00002-of-00003_research.md` |
| 3 | 524288-578056 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp/chunk-14647376baed-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-14647376baed-00001-of-00003`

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

### Chunk 2: `chunk-14647376baed-00002-of-00003`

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

### Chunk 3: `chunk-14647376baed-00003-of-00003`

## `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/object_tracker.cpp` (chunk `3/3`)
- **Purpose**: Generated object-lifetime validation/recording glue for many late-file Vulkan entrypoints. This chunk mainly validates handle arguments before calls and records create/destroy lifecycle after calls.
- **Important symbols/configuration**:
  - `Device::PreCallValidate*` methods: call `ValidateObject(...)` (and sometimes `ValidateDestroyObject(...)`) for handle/type/parent checks with VUID strings.
  - `Device::PostCallRecordCreate*` + `PreCallRecordDestroy*`: update tracker via `tracker.CreateObject(...)` and `RecordDestroyObject(...)`.
  - `Instance::PostCallRecordCreateSurface*` appears under platform guards.
  - `vku::FindStructInPNextChain<...>`: validates handles embedded in `pNext` structs (notably generated commands pipeline/shader info).
  - `ErrorObject.location.dot(Field::...)` + indexed paths: precise error location reporting.
  - Platform gates: `VK_USE_PLATFORM_SCREEN_QNX`, `VK_USE_PLATFORM_OHOS`, `VK_USE_PLATFORM_METAL_EXT`, `VK_USE_PLATFORM_UBM_SEC`.
- **Dependencies**:
  - Core object-tracker helpers (`ValidateObject`, `ValidateDestroyObject`, `RecordDestroyObject`, `tracker`).
  - Vulkan handle enums/types (`kVulkanObjectType*`, `Vk*` structs).
  - Generated field/struct location metadata (`Field`, `Struct`, `Location`).
  - Chassis layer for parameter checks noted in comments (“Checked by chassis ...”).
- **Integration role**:
  - Acts as autogenerated per-API front-line handle validation and object map mutation.
  - Complements (not replaces) deeper semantic/stateless checks elsewhere in validation layers.
  - Covers extensions/features in this chunk: generated commands (`EXT`), indirect execution sets/layouts (`EXT`), shader instrumentation (`ARM`), acceleration structures/ray tracing (`KHR`), mesh tasks (`EXT`), plus vendor/platform-specific surface/metal/external queue APIs.
- **Risks / gaps visible in this chunk**:
  - Generated file: manual edits are fragile and likely overwritten by regen.
  - Several checks rely on `"UNASSIGNED-*"` parent VUIDs, so diagnostics may be less spec-specific.
  - Some functions are effectively minimal stubs from an object-tracking perspective (e.g., `PreCallValidateGetAccelerationStructureBuildSizesKHR` has no real object checks beyond null-guard scaffolding).
  - Correctness depends on generated nullability flags (`true/false` in `ValidateObject`) and pNext schema extraction; generator/spec drift could cause false positives/negatives.
  - `#ifdef` platform blocks reduce runtime coverage unless those targets are enabled.
- **Study notes**:
  - Treat this as mechanical/generated enforcement; trace unusual behavior to generator inputs/templates and non-generated validation passes.
  - For debugging a specific VUID, follow call path: API → `PreCallValidate*` here → helper implementation in object tracker core.
  - For generated-commands paths, inspect both direct members and `pNext` chains (`VkGeneratedCommandsPipelineInfoEXT`, `VkGeneratedCommandsShaderInfoEXT`) since both are validated here.
