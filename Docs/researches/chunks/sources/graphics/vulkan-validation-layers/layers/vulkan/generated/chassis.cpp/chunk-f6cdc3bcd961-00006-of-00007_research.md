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
