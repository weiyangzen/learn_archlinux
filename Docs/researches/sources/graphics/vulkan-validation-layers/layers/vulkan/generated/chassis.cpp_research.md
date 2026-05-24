# Research: sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00006-of-00007_research.md` |
| 7 | 1572864-1773894 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp/chunk-f6cdc3bcd961-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f6cdc3bcd961-00001-of-00007`

## CHUNK: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (bytes 0-262144)

**Purpose**
This is a generated Vulkan layer “chassis” file: a large set of API entry-point wrappers that standardize validation flow around core Vulkan calls. It exposes layer metadata/extensions, then wraps each Vulkan command with validate/record/dispatch hooks.

**Important symbols and configuration**
- `kInstanceExtensions`, `kDeviceExtensions`: layer-exposed extension lists.
- `global_layer`: `VkLayerProperties` for the validation layer (`OBJECT_LAYER_NAME`, `VK_HEADER_VERSION_COMPLETE`).
- Exported layer enumeration functions:
  - `EnumerateInstanceVersion`
  - `EnumerateInstanceLayerProperties`
  - `EnumerateDeviceLayerProperties`
  - `EnumerateInstanceExtensionProperties`
  - `EnumerateDeviceExtensionProperties`
- Core wrapper pattern uses:
  - `vvl::GetDispatchInstance(...)` / `vvl::GetDispatchDevice(...)`
  - `ErrorObject`, `RecordObject`
  - `VVL_ZoneScoped` / `VVL_ZoneScopedN` profiling scopes
  - `intercept_vectors[InterceptId...]` dispatch slots
  - `ReadLock()` for validate, `WriteLock()` for pre/post record
- Error handling convention:
  - If any `PreCallValidate*` returns skip, wrapper returns early (`VK_ERROR_VALIDATION_FAILED_EXT` for `VkResult` APIs, `return` for `void` APIs).
  - `record_obj.result` set after dispatch for result-returning commands.
  - On `VK_ERROR_DEVICE_LOST` in several result paths, sets `vo->is_device_lost = true`.
- Optional GPU profiling integration:
  - `#if defined(VVL_TRACY_GPU)` and `TracyVkCollector::*`.

**Dependencies**
- Chassis/dispatch framework: `chassis/chassis.h`, `chassis/dispatch_object.h`, `chassis/validation_object.h`.
- Generated routing IDs: `generated/dispatch_vector.h`.
- Layer utility helpers: `utils/vk_layer_extension_utils.h`, `layer_options.h`.
- Profiling macros/helpers: `profiling/profiling.h`.
- Uses Vulkan types/enums and layer utility funcs (`util_GetLayerProperties`, `util_GetExtensionProperties`).

**Integration role**
This file is the central interception glue between Vulkan loader calls and the layer’s validation objects/underlying dispatch table. It does not implement validation logic itself; it orchestrates call sequencing, synchronization, and bookkeeping so specialized validation components can enforce rules.

**Risks / maintenance concerns**
- Generated artifact (`DO NOT EDIT`): manual edits will be overwritten; fixes belong in `layer_chassis_generator.py` or source templates.
- Extremely large wrapper surface means any generator bug propagates broadly.
- Correctness relies on `InterceptId*` mapping consistency with generated vectors.
- Locking strategy is pervasive; mistakes in lock mode or ordering would be high impact.
- High call-frequency wrappers can add measurable overhead (profiling/lock/loop cost).
- Chunk ends mid-file/mid-function, so full coverage (later APIs and teardown details) is not visible here.

**Study notes**
- Learn one canonical wrapper lifecycle and apply it everywhere:
  1. Acquire dispatch object
  2. `PreCallValidate*`
  3. `PreCallRecord*`
  4. Dispatch to next layer/driver
  5. `PostCallRecord*`
- For actual rule logic, inspect `ValidationObject` implementations, not this file.
- For routing and hook population, inspect `generated/dispatch_vector.h` and generator script.

### Chunk 2: `chunk-f6cdc3bcd961-00002-of-00007`

## Chunk Notes: `generated/chassis.cpp` (262144–524288)

### Purpose
This chunk is auto-generated Vulkan layer “chassis” glue: each exported Vulkan entrypoint is wrapped in a standard pipeline:
1. `PreCallValidate*` across registered validation objects
2. `PreCallRecord*`
3. underlying dispatch call (`device_dispatch` / `instance_dispatch`)
4. `PostCallRecord*`

It spans many APIs (core + KHR/EXT/platform/video/swapchain/synchronization2/dynamic rendering), not one feature.

### Important symbols and configuration
- Core scaffolding:
  - `vvl::GetDispatchDevice(...)`, `vvl::GetDispatchInstance(...)`
  - `ErrorObject`, `RecordObject`, `VulkanTypedHandle`
  - `vvl::Func::vk...` enum IDs
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN(...)` profiling scopes
- Dispatch fanout:
  - Device path: `device_dispatch->intercept_vectors[InterceptId...]`
  - Instance path: `instance_dispatch->object_dispatch`
- Locking pattern (device path):
  - `ReadLock()` for validate
  - `WriteLock()` for record hooks
  - `vvl::BaseDevice::BlockingOperationGuard` for potentially blocking post calls (`WaitSemaphores`, `GetSemaphoreCounterValue`)
- Compile-time feature gates:
  - `#if defined(VVL_TRACY_GPU)` + `TracyVkCollector`
  - platform guards like `VK_USE_PLATFORM_XLIB_KHR`, `...XCB...`, `...WAYLAND...`, `...WIN32...`, `...ANDROID...`

### Dependencies
- Validation object interface implementing `PreCallValidate*`, `PreCallRecord*`, `PostCallRecord*`.
- Generated `InterceptId*` mapping (must match vector slots exactly).
- Vulkan loader/dispatch tables for actual driver calls.
- Optional Tracy integration macros/helpers.

### Integration role
This file is the central call-interception layer between Vulkan app calls and validation logic. It normalizes control flow and state recording across all APIs, including aliases (`CmdBeginRendering` and `CmdBeginRenderingKHR`) and extension-heavy surface/video entrypoints.

### Risks and sharp edges
- High template duplication: generator drift can introduce subtle per-function inconsistencies.
- Locking correctness is critical; mixed read/write/guard behavior can deadlock if contracts change.
- Early-return behavior on validation failure differs by return type (`void`, `VkResult`, `VkBool32`, integer address types); easy place for regressions.
- Device-loss propagation is only in selected result-returning paths (`VK_ERROR_DEVICE_LOST` sets `vo->is_device_lost`), so coverage consistency matters.
- Platform-guarded functions increase build-matrix and test-surface complexity.
- Chunk ends mid-function (`CmdBeginRenderingKHR`), so this is a partial view only.

### Study notes
- Best way to understand behavior is to trace one API family end-to-end (e.g., swapchain or video) and compare core vs KHR alias wrappers.
- Inspect generator templates and `InterceptId` enum definitions to verify slot/function alignment.
- Focus review on blocking operations, device-lost handling, and alias parity; these are common regression points.

### Chunk 3: `chunk-f6cdc3bcd961-00003-of-00007`

## CHUNK Notes: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (chunk-f6cdc3bcd961-00003-of-00007)

### Purpose
This chunk is generated Vulkan Validation Layers “chassis” glue code: per-API wrapper entry points that run validation hooks, state-record hooks, real driver dispatch, then post-call hooks for a large set of `KHR/EXT/AMD` commands.

### Important symbols/configuration
- `vvl::GetDispatchDevice(...)` / `vvl::GetDispatchInstance(...)`: selects device- or instance-level dispatch context from the handle.
- `ErrorObject` + `RecordObject`: per-call context containers; `RecordObject` stores outputs like `result` and sometimes `device_address`.
- Hook phases are standardized:
  - `PreCallValidate*` (can short-circuit on `skip`)
  - `PreCallRecord*`
  - `Dispatch_*` (actual Vulkan call)
  - `PostCallRecord*`
- Return-on-validation-failure policy:
  - `void` APIs: early `return`
  - `VkResult` APIs: `VK_ERROR_VALIDATION_FAILED_EXT`
  - integer/address-return APIs: fallback `0`
- Dispatch fanout mechanism:
  - Instance side often loops `instance_dispatch->object_dispatch`
  - Device side often loops `device_dispatch->intercept_vectors[InterceptId...]`
- Locking model:
  - `ReadLock()` for validate
  - `WriteLock()` for record/post-record
  - special `vvl::BaseDevice::BlockingOperationGuard` used for blocking ops (`WaitSemaphoresKHR`, `GetSemaphoreCounterValueKHR`).
- Conditional compile for platform-specific exports:
  - `#ifdef VK_USE_PLATFORM_WIN32_KHR` blocks for Win32 handle/fence/semaphore APIs.
- Profiling/instrumentation:
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN`
  - Tracy GPU zones around `QueueSubmit2KHR` pre/dispatch/post and optional `TracyVkCollector::TrySubmitCollectCb`.

### Dependencies
- Vulkan API types/enums/macros (`Vk*`, `VKAPI_ATTR`, `VKAPI_CALL`, `VkResult`, etc.).
- Validation layer runtime types/macros:
  - `vvl::Func::*` function IDs
  - `VulkanTypedHandle`, `kVulkanObjectType*`
  - dispatch objects with `object_dispatch` / `intercept_vectors`
  - lock helpers and tracing helpers.
- Generated `InterceptId*` constants must stay aligned with interceptor table layout.

### Integration role
This file is the central call-routing layer between Vulkan entry points and validation modules. It does not implement validation policy itself; it orchestrates ordered hook execution and ensures all enabled layer objects can validate/record around every Vulkan command.

### Risks
- Generated-code brittleness: wrong `InterceptId*` pairing or hook ordering would silently break validation coverage.
- Locking differences are subtle; misuse can cause contention or races in multi-threaded app workloads.
- Device-lost propagation is manual and selective (`is_device_lost = true` in several post-call paths); missing paths could desync layer state.
- Behavior divergence by return type (e.g., `0` vs `VK_ERROR_VALIDATION_FAILED_EXT`) must remain consistent with API signatures.

### Study notes
- This chunk spans many API families: external memory/semaphore/fence handles, renderpass2/dynamic rendering, sync2, descriptor templates/push descriptors, pipeline executable queries, deferred operations, video encode, memory command extensions, and copy2/indirect2 variants.
- Useful mental model: every wrapper is a templated pattern with small per-command customizations (return fallback type, extra side effects, optional profiling, blocking-operation guard).
- Chunk is partial: begins and ends mid-wrapper, so complete-file conclusions (includes, namespace closures, generator metadata) are not visible here.

### Chunk 4: `chunk-f6cdc3bcd961-00004-of-00007`

## CHUNK: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (bytes 786432–1048576)

### Purpose
This chunk is generated chassis glue for Vulkan Validation Layers: per-API wrappers that run validation and state tracking hooks around actual Vulkan dispatch calls for many extension entry points (`KHR/EXT/NV/AMD/GOOGLE/ARM/AMDX`, plus platform-gated calls).

### Important symbols/configuration
- `vvl::GetDispatchDevice(...)` / `vvl::GetDispatchInstance(...)`: selects device- or instance-level dispatch context.
- `ErrorObject(vvl::Func::..., VulkanTypedHandle(...))`: standardized error context for validation callbacks.
- `RecordObject record_obj(...)` and `record_obj.result = result`: call recording and result propagation.
- `intercept_vectors[InterceptIdPreCallValidate* | PreCallRecord* | PostCallRecord*]`: generated hook routing per command.
- `object_dispatch`: instance-level validator/dispatcher list (used heavily for physical-device and instance commands).
- `ReadLock()` for validate, `WriteLock()` for record/post-record, enforcing thread-safe validator access.
- `skip` short-circuit behavior: on validation failure, returns `VK_ERROR_VALIDATION_FAILED_EXT`, `void`, or `0` depending on API return type.
- Profiling scopes: `VVL_ZoneScoped` / `VVL_ZoneScopedN(...)`.
- Compile-time feature gates: `#ifdef VK_USE_PLATFORM_*`, `#ifdef VK_ENABLE_BETA_EXTENSIONS`.

### Dependencies
- Vulkan core + extension type/function signatures.
- Generated `InterceptId*` enums and per-object virtual hook interface (`PreCallValidate...`, `PreCallRecord...`, `PostCallRecord...`).
- Layer runtime dispatch tables (`device_dispatch`, `instance_dispatch`).
- Debug callback helpers (`LayerCreateReportCallback`, `LayerCreateMessengerCallback`, `LayerDestroyCallback`) and `debug_report` helpers.

### Integration role
This file is the central interception boundary between app-facing Vulkan entry points and downstream driver dispatch. It standardizes lifecycle:
1. Pre-validate.
2. Pre-record.
3. Dispatch to next layer/ICD.
4. Post-record.

In this chunk, notable families include pipeline binaries (`KHR`), debug report/debug utils, descriptor buffer/host descriptor APIs (`EXT`), AMD GPA profiling APIs, NV ray-tracing acceleration structure APIs, AMDX execution graph APIs, and platform surface/display interop calls.

### Risks / review hotspots
- Heavy generated repetition: generator mistakes can silently miswire `InterceptId` to wrong hook.
- Early-return on `skip` means no dispatch/post-record; correct by design but easy to mis-assume in downstream logic.
- Device-lost propagation (`vo->is_device_lost = true`) appears only in selected wrappers; consistency depends on generator rules.
- Platform/beta blocks may have weaker test coverage.
- Side-effect exceptions exist and should be audited carefully:
  - Debug-report/messenger create/destroy helper calls.
  - `debug_report` name/label tracking (`SetMarkerObjectName`, `SetUtilsObjectName`, queue label begin/end/insert).
- Chunk ends mid-function (`CmdCopyAccelerationStructureNV`), so completeness of the trailing region is not visible here.

### Study notes
- Treat this as template-instantiated code; review the generator/template for behavior changes rather than hand-editing wrappers.
- During audits, focus on wrappers with extra side effects (debug callbacks, device-lost marking), not the standard boilerplate path.
- Verify return-path correctness per signature class (`VkResult`, scalar, `void`) when adding new APIs.

### Chunk 5: `chunk-f6cdc3bcd961-00005-of-00007`

### Chunk Notes — `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (bytes `1048576-1310720`)

**Purpose**
- This chunk is generated Vulkan layer “chassis” glue: per-command wrappers that run a fixed pipeline:
  `PreCallValidate` → `PreCallRecord` → driver `Dispatch` → `PostCallRecord`.
- It covers many extension-heavy entry points (NV/KHR/EXT/AMD/INTEL/QCOM/HUAWEI/FUCHSIA/Win32/Metal/DirectFB), not core algorithmic logic.

**Important symbols / configuration**
- Core runtime objects:
  - `vvl::GetDispatchDevice(...)`, `vvl::GetDispatchInstance(...)`
  - `device_dispatch->intercept_vectors[...]`
  - `instance_dispatch->object_dispatch`
  - `ErrorObject`, `RecordObject`, `VulkanTypedHandle`
- Intercept ID convention:
  - `InterceptIdPreCallValidate...`, `InterceptIdPreCallRecord...`, `InterceptIdPostCallRecord...`
  - Names are mechanically derived from Vulkan command names.
- Profiling/instrumentation:
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN(...)` around each phase.
- Return-on-validation-failure behavior is type-specific:
  - `VkResult` APIs return `VK_ERROR_VALIDATION_FAILED_EXT`
  - `void` APIs return early
  - `VkBool32` APIs return `VK_FALSE`
  - `VkDeviceAddress` API (`GetBufferDeviceAddressEXT`) returns `0`
- Platform/feature compile gates in this chunk:
  - `#ifdef VK_USE_PLATFORM_FUCHSIA`
  - `#ifdef VK_USE_PLATFORM_METAL_EXT`
  - `#ifdef VK_USE_PLATFORM_WIN32_KHR`
  - `#ifdef VK_USE_PLATFORM_DIRECTFB_EXT`
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`

**Dependencies**
- Depends on generated dispatch tables and intercept vector layout being in sync with generated `InterceptId` enums and virtual hook interfaces.
- Depends on Vulkan extension type/command declarations from Vulkan headers.
- Uses layer object locking interfaces (`ReadLock`, `WriteLock`) for device-level interceptors; instance `object_dispatch` iteration here appears unlocked.

**Integration role**
- This file is the central call-routing layer between Vulkan app calls and:
  1. validation/object-tracking hooks, and
  2. underlying ICD/device/instance dispatch.
- It is the extensibility seam where each validation module hooks command lifecycle via intercept vectors.

**Risks / caveats**
- Generated code bulk: very high surface area; small generator bugs replicate across hundreds of entry points.
- Locking model asymmetry:
  - device interceptors use read/write locks;
  - instance `object_dispatch` paths in this chunk do not show explicit locks (likely by design, but worth confirming thread-safety assumptions).
- Device-lost propagation is explicit only in some wrappers here (e.g., `GetPastPresentationTimingEXT`, `QueueSetPerfHintQCOM`), so correctness depends on generator/template rules.
- Chunk is partial:
  - starts mid-wrapper and ends mid-symbol (`CmdSetPrimitiveRestartEnableEXT`), so completeness of adjacent logic cannot be verified from this slice alone.

**Study notes**
- Treat this as template output, not hand-authored code; review generator templates first when auditing behavior changes.
- Useful audit strategy:
  1. verify `skip` short-circuit semantics by return type,
  2. verify `record_obj` fields set when needed (`result`, `device_address`),
  3. verify platform guards match extension availability,
  4. spot-check function families (ray tracing, descriptor buffer, host image copy, private data, CUDA beta, FUCHSIA handles) for uniform phase ordering.

### Chunk 6: `chunk-f6cdc3bcd961-00006-of-00007`

### `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (CHUNK `chunk-f6cdc3bcd961-00006-of-00007`)

**Purpose**
- This chunk is auto-generated Vulkan Validation Layers chassis glue: per-API-entrypoint wrappers that run a fixed pipeline:
  1. build `ErrorObject`
  2. run `PreCallValidate*` interceptors (can short-circuit)
  3. run `PreCallRecord*`
  4. dispatch to driver via `device_dispatch` / `instance_dispatch`
  5. run `PostCallRecord*` (with result/address captured when applicable)

**Important symbols / configuration**
- Dispatch and routing:
  - `vvl::GetDispatchDevice(...)`, `vvl::GetDispatchInstance(...)`
  - `device_dispatch->intercept_vectors[InterceptId...]`
  - `instance_dispatch->object_dispatch` (instance/physical-device style calls)
- Validation/record state:
  - `ErrorObject`, `RecordObject`, `VulkanTypedHandle(...)`
  - `record_obj.result` for `VkResult` calls
  - `record_obj.device_address` for `VkDeviceAddress` return path
- Locking / thread-safety:
  - `vo->ReadLock()` for validate
  - `vo->WriteLock()` for record hooks
- Profiling/instrumentation:
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN(...)`
- Platform gates in this chunk:
  - `#ifdef VK_USE_PLATFORM_SCREEN_QNX`
  - `#ifdef VK_USE_PLATFORM_OHOS`

**Major API groups present in this chunk**
- Dynamic state setters (`CmdSet*EXT/NV/HUAWEI/ARM/...`) with no return, early-return on validation failure.
- Micromap EXT lifecycle/ops (`Create/Destroy/Build/Copy/...Micromap*`).
- Vendor/platform feature families:
  - QNX/OHOS surface/buffer interop
  - NV optical flow, latency, decompression/copy indirect, generated commands, cooperative vector
  - ARM tensor + datagraph pipeline session APIs
  - QCOM tile properties/tile memory
  - VALVE descriptor host mapping
  - AMD anti-lag, EXT shader-object helpers, etc.

**Dependencies**
- Generated intercept ID enum/table must match wrapper signatures exactly.
- Validation object implementations (`vo->PreCallValidate...`, `Pre/PostCallRecord...`) provide actual policy/state logic.
- Underlying dispatch table must expose all extension function pointers used here.
- Build-time platform macros decide whether QNX/OHOS wrappers are compiled.

**Integration role**
- This file is the high-volume “front door” between Vulkan app calls and layer internals.
- It centralizes consistent call ordering, lock discipline, error short-circuit behavior, and instrumentation across many extensions.
- Real validation rules are not here; this layer only orchestrates plugin-like validator/recorder objects plus final ICD dispatch.

**Risks / maintenance concerns**
- Regeneration mismatch risk: wrapper signatures, `InterceptId*`, and validation object methods can drift if generators/spec inputs change inconsistently.
- Silent coverage gaps if a new Vulkan command is missing intercept hookup.
- Concurrency correctness depends on strict Read/Write lock discipline in all hook implementations.
- Platform-guarded code may bit-rot on non-default CI platforms.
- This chunk is truncated mid-function (`CmdExecuteGeneratedCommandsEXT`), so full control flow for tail APIs is not visible here.

**Study notes**
- To understand behavior, inspect corresponding validator/recorder implementations for these `InterceptId*` entries; this file is mostly mechanical.
- Compare one representative API per category (e.g., `Create*`, `Cmd*`, `Get*`) to confirm return-value handling conventions.
- For debugging validation outcomes, trace from wrapper -> specific `PreCallValidate*` implementation rather than the chassis body itself.

### Chunk 7: `chunk-f6cdc3bcd961-00007-of-00007`

## CHUNK Notes: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/chassis.cpp` (`chunk-f6cdc3bcd961-00007-of-00007`)

### Purpose
This chunk is the tail of the generated Vulkan layer “chassis” dispatch code. It implements many API entrypoints (EXT/KHR/ARM/NV/platform-specific), each wrapping driver dispatch with validation-layer hooks, then finishes with the global name→function-pointer registry and exported loader-facing symbols.

### Important symbols/configuration
- Common call pipeline per API:
  - `PreCallValidate*` (can short-circuit via `skip`)
  - `PreCallRecord*`
  - `Dispatch_*` (actual downstream driver call)
  - `PostCallRecord*`
- Core helper objects/macros:
  - `vvl::GetDispatchDevice(...)`, `vvl::GetDispatchInstance(...)`
  - `ErrorObject`, `RecordObject`
  - `VVL_ZoneScoped`, `VVL_ZoneScopedN(...)` (profiling spans)
- Hook storage/selection:
  - `device_dispatch->intercept_vectors[InterceptId...]`
  - `instance_dispatch->object_dispatch` (instance/physical-device paths)
- Platform/feature gates:
  - `#ifdef VK_USE_PLATFORM_OHOS`, `VK_USE_PLATFORM_METAL_EXT`, `VK_USE_PLATFORM_UBM_SEC`, etc.
  - `#ifdef VK_ENABLE_BETA_EXTENSIONS`
- Dispatch registry:
  - `GetNameToFuncPtrMap()` returns static `unordered_map<string, function_data>`
  - maps Vulkan command strings to `{kFuncTypeInst|kFuncTypeDev|kFuncTypePdev, function ptr}`

### Dependencies
- Vulkan loader/layer ABI (`vkGetInstanceProcAddr`, `vkGetDeviceProcAddr`, `vk_layerGetPhysicalDeviceProcAddr`).
- Generated intercept IDs and virtual hook methods on validation objects.
- Build-time platform macros controlling which commands exist.
- C++ runtime (`unordered_map`, `string`, `assert`).

### Integration role
- Acts as the central glue layer between Vulkan loader calls and validation modules.
- Ensures every registered command has a uniform validation/record/dispatch lifecycle.
- `GetNameToFuncPtrMap` is the lookup backbone for proc-address resolution and command interception coverage.
- Exports (`extern "C"`) provide the canonical entrypoints expected by the Vulkan loader, including interface negotiation (`vkNegotiateLoaderLayerInterfaceVersion`).

### Risks
- Generated file: manual edits are fragile and can be overwritten.
- Registry correctness risk: missing/mismatched map entries can make APIs unresolvable.
- Platform macro mismatch can silently drop command support at build time.
- Return-on-validation-failure varies by return type (`VK_ERROR_VALIDATION_FAILED_EXT`, `VK_FALSE`, `0`, or `return;`), so incorrect wrapper typing would be high-impact.
- Comment notes symbol consistency requirement with `/DEF` and version scripts; drift can break linkage on some platforms.

### Study notes
- For any new Vulkan command, verify all of:
  - wrapper function generation,
  - correct `InterceptId*` hooks,
  - `GetNameToFuncPtrMap` entry,
  - loader-export visibility/symbol-list alignment.
- This chunk is a good reference for uncommon return-path patterns (non-`VkResult` commands) and platform-conditional command plumbing.
