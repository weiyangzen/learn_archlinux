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
