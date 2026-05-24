## Chunk Notes: `stateless_validation_helper.cpp` (chunk-6b3dec23cf7c-00009-of-00009)

### Purpose
This chunk is the tail of a generated **stateless Vulkan validation** implementation. It adds `PreCallValidate*` entrypoint checks plus reusable `Validate*` struct validators for many extension-heavy APIs (EXT/NV/ARM/KHR/platform-specific).  
Core goal: reject malformed parameters early via VUID-tagged checks before deeper/manual validation runs.

### Important symbols and configuration
- `Context context(*this, error_obj, extensions, ...)`: central validator dispatcher.
- `skip` accumulation pattern: each check ORs into `skip`.
- Extension gates:
  - `IsExtEnabled(...)` + `OutputExtensionError(...)`.
  - Frequent gates for `vk_ext_device_generated_commands`, `vk_khr_acceleration_structure`, `vk_khr_ray_tracing_pipeline`, `vk_ext_mesh_shader`, `vk_arm_shader_instrumentation`, etc.
- Platform compile guards:
  - `#ifdef VK_USE_PLATFORM_OHOS`
  - `#ifdef VK_USE_PLATFORM_METAL_EXT`
  - `#ifdef VK_USE_PLATFORM_UBM_SEC`
- Generated strictness helpers:
  - `ValidateStructType`, `ValidateStructPnext`, `ValidateFlags`, `ValidateRangedEnum`, `ValidateBool32`,
  - `ValidateRequiredHandle`, `ValidateRequiredPointer`, `ValidateNotZero`,
  - `ValidateArray`, `ValidateStructTypeArray`, `ValidateStructPointerTypeArray`, `ValidateHandleArray`.
- Hook points for non-generated logic:
  - `manual_PreCallValidate*` calls when `!skip`.
- Device creation sanity gate seen repeatedly:
  - `has_zero_queues` -> `LogError(...queuecount...)`.

### Dependencies
- Vulkan generated constants/types: `VK_STRUCTURE_TYPE_*`, bitmask sets like `AllVk*FlagBits`.
- Internal validation framework types: `Context`, `Location`, `Field`, `ErrorObject`, `vvl::Enum`, `vvl::FlagBitmask`.
- Physical-device extension lookup path in instance validators:
  - `physical_device_extensions.at(physicalDevice)` with maintenance5-aware context construction.

### Integration role
- This is the API-facing **stateless front line** in validation layers:
  - validates call signatures and struct graphs (`pNext`, array counts, enum ranges),
  - then delegates semantic/stateful edge rules to manual validators.
- It also provides reusable struct validators (`ValidatePipeline*CreateInfo`, `ValidateAccelerationStructureGeometry*`, etc.) likely called by broader pipeline/RT validation paths.

### Risks and limitations
- High repetition across RT/AS paths (`pInfos`, `pGeometries`, `ppGeometries`) raises drift risk if generator templates/spec mappings diverge.
- Strict allowed-`pNext` lists can become stale when new extension structs land; requires header/generator refresh.
- Stateless checks confirm shape/type/presence, but not full runtime/state correctness; correctness depends on paired manual/stateful layers.
- Platform-specific blocks may be under-tested unless corresponding macros/platforms are built in CI.

### Study notes
- For behavior beyond structural checks, follow each `manual_PreCallValidate*` target.
- To understand why specific allowed `pNext` sets appear, inspect the generator inputs/templates (Vulkan XML + layer generation scripts).
- Useful pattern to learn: extension gate -> struct/type/pNext checks -> required handle/pointer checks -> manual validator handoff.
