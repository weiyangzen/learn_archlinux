## CHUNK Notes — `stateless_validation_helper.cpp` (chunk `6b3dec23cf7c-00006-of-00009`)

### Purpose
This chunk is generated **stateless pre-call validation** for many Vulkan entry points (KHR/EXT/NVX/AMD/GOOGLE/MVK/etc.).  
It validates API arguments before dispatch, mainly:
- extension enablement (`IsExtEnabled` + `OutputExtensionError`)
- struct `sType` and `pNext` correctness
- required handles/pointers/arrays
- flag bitmasks / enum ranges
- selected manual semantic checks via `manual_PreCallValidate...`

### Important symbols and patterns
- `Device::PreCallValidate*` / `Instance::PreCallValidate*`: per-command validators.
- `Context context(*this, error_obj, extensions...)`: central validator helper.
- `Location loc = error_obj.location`: builds field-specific error locations (`loc.dot(Field::...)`).
- Common validators:  
  `ValidateStructType`, `ValidateStructPnext`, `ValidateStructTypeArray`,  
  `ValidateRequiredHandle`, `ValidateRequiredPointer`, `ValidateArray`,  
  `ValidateFlags`, `ValidateRangedEnum`, `ValidateBool32`, `ValidateAllocationCallbacks`.
- Alias/delegation pattern for extension-suffixed commands:  
  many `...KHR` validators call core versions (e.g., `PreCallValidateCmdCopyBuffer2KHR -> PreCallValidateCmdCopyBuffer2`) after extension gate.
- Hybrid auto + manual checks: `if (!skip) skip |= manual_PreCallValidate...`.

### Configuration / feature gating
- Heavy use of extension flags in `extensions` and `physical_device_extensions`.
- Platform guards present (`#ifdef VK_USE_PLATFORM_*`) for Win32/GGP/VI_NN/iOS/macOS/Xlib paths.
- Some checks are function-sensitive (e.g., extension error only when `loc.function == vvl::Func::...`).

### Dependencies
- Generated constants/types: `GeneratedVulkanHeaderVersion`, `kVUIDUndefined`, `AllVk*FlagBits`.
- Internal enums/bitmask registries: `vvl::Enum`, `vvl::FlagBitmask`, `vvl::Extension`, `vvl::Func`.
- Manual validation hooks implemented elsewhere (`manual_PreCallValidate...`).
- Shared state: `extensions`, `physical_device_extensions`, `has_zero_queues`.

### Integration role
This is a high-volume, schema-driven validation layer bridge between Vulkan XML/spec metadata and runtime error reporting.  
It ensures baseline spec conformance checks are consistent and centralized before deeper stateful/manual logic runs.

### Risks / caveats observed
- **Generated-code drift risk**: correctness depends on generator + header/spec sync.
- **Coverage split risk**: subtle semantic rules rely on `manual_PreCallValidate...`; missing hooks can leave gaps.
- **Extension alias complexity**: wrapper-to-core delegation can hide where true validation lives.
- **Large surface area**: many repeated patterns increase review difficulty; regressions are often systemic.

### Study notes
- Read alongside generator templates and manual validation sources to understand auto/manual boundaries.
- For any command, trace: extension gate → auto struct/flag checks → manual hook.
- Useful families in this chunk: device-address commands, pipeline binary APIs, video encode, debug utils/report/marker, display/surface/platform-specific creation APIs.
