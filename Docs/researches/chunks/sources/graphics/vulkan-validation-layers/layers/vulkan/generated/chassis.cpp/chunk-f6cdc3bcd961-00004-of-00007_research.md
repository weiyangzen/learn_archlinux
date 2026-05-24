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
