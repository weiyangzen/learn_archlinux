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
