## CHUNK: `sources/graphics/vulkan-validation-layers/layers/vulkan/generated/stateless_validation_helper.cpp` (bytes 786432-1048576)

### Purpose
This chunk is generated **stateless pre-call validation** for many Vulkan `Device`/`Instance` entry points. It enforces parameter correctness (types, handles, flags, enums, array lengths, `pNext` chains) and emits spec-linked VUID errors before dispatch.

### Important Symbols / Configuration
- `Context context(*this, error_obj, extensions...)`: central validator context and error plumbing.
- Core validators used repeatedly:
  - `ValidateStructType`, `ValidateStructTypeArray`
  - `ValidateStructPnext` (with per-API allowlists)
  - `ValidateFlags`, `ValidateReservedFlags`
  - `ValidateRangedEnum`, `ValidateRangedEnumArray`, `ValidateBool32`
  - `ValidateRequiredHandle`, `ValidateRequiredPointer`, `ValidateArray`, `ValidateHandleArray`, `ValidatePointerArray`
  - `ValidateAllocationCallbacks`
- Validation config/constants:
  - `GeneratedVulkanHeaderVersion`
  - `AllVk*FlagBits` masks
  - `kOptionalFlags`, `kRequiredFlags`, `kRequiredSingleBit`, `kVUIDUndefined`
  - VUID strings (spec traceability)
- Control flow:
  - `bool skip` accumulates failures via `|=`.
  - Many functions call `manual_PreCallValidate*` only when `!skip`.
- Extra guards:
  - `has_zero_queues` triggers explicit errors for selected create/allocate paths.
  - `CheckPromotedApiAgainstVulkanVersion(...)` short-circuits when core-version promotion rules apply.

### Dependencies
- Vulkan headers/types/enums/flags and extension struct IDs.
- Validation-layer support types: `Location`, `Field`, `ErrorObject`, `vvl::*`, `vku::FindStructInPNextChain`.
- Device/instance extension state (`extensions`, `physical_device_extensions`, maintenance5 toggle).

### Integration Role
- Sits in the generated stateless layer path, providing broad, low-cost structural checks.
- Hands off deeper semantic/state checks to matching `manual_PreCallValidate*` hooks.
- Covers broad API surface in this chunk: pipeline creation/layout, descriptor pool/layout/set operations, render pass v1/v2, command recording ops (`Cmd*` including `*2` sync/copy commands), memory requirement queries, external object property queries, timeline semaphore ops, private data, etc.

### Risks / Gaps
- Some validators are effectively stubs in this range (`return skip;` with no checks), e.g. parts of draw/dispatch/state-setting paths; correctness depends on manual/stateful layers.
- Large `pNext` allowlists are extension-heavy and churn-prone; spec/header updates can cause false positives/negatives if generation lags.
- `manual_PreCallValidate*` often gated by `!skip`; secondary diagnostics may be skipped once a generic structural error occurs.
- High duplication volume makes human review hard; regressions are more likely to be generator/spec-mapping issues than hand-written logic bugs.

### Study Notes
- Treat this file as **generated policy output** rather than hand-authored logic.
- To understand a given VUID failure, trace:
  1. API `PreCallValidate*` here,
  2. validator helper invoked,
  3. optional `manual_PreCallValidate*` counterpart.
- For extension behavior, focus on `allowed_structs_*` arrays and version/promotion guards; they define most compatibility boundaries in this chunk.
