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
