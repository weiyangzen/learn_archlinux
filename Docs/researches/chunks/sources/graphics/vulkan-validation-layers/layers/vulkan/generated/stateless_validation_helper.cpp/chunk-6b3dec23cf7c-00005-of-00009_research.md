## CHUNK Notes — `stateless_validation_helper.cpp` (chunk `6b3dec23cf7c-00005-of-00009`)

### Purpose
This chunk is generated **stateless pre-call validation** for many Vulkan entry points in `Device` and `Instance`.  
It enforces parameter-level rules before dispatch: structure types, `pNext` chains, enum ranges, bitmasks, handle/pointer presence, array length relationships, and extension gating.

### Important symbols and configuration
- `Context context(*this, error_obj, extensions, ...)`
  - Central validator context used by every function.
- `skip` (bool accumulator)
  - OR-accumulates validation failures; returned to block call.
- `Location`, `Field::*`
  - Builds precise parameter paths for error reporting.
- Core validators:
  - `ValidateStructType`, `ValidateStructPnext`, `ValidateStructTypeArray`
  - `ValidateFlags`, `ValidateRangedEnum`, `ValidateBool32`
  - `ValidateRequiredHandle`, `ValidateRequiredPointer`, `ValidateArray`, `ValidatePointerArray`, `ValidateHandleArray`
  - `ValidateReservedFlags`, `ValidateAllocationCallbacks`
- Generated constants:
  - `GeneratedVulkanHeaderVersion`
  - `AllVk*FlagBits` masks and `vvl::Enum`/`vvl::FlagBitmask` domains
- VUID plumbing:
  - Hardcoded VUID strings in each check tie failures to Vulkan spec clauses.
- Extension/platform guards:
  - `IsExtEnabled(...)` + `OutputExtensionError(...)`
  - `#ifdef VK_USE_PLATFORM_*` blocks for Xlib/Xcb/Wayland/Android/Win32.
- Manual hook bridge:
  - `if (!skip) skip |= manual_PreCallValidate...(...)` for semantic/stateful rules beyond generated stateless checks.

### What this chunk covers (functional clusters)
- Image requirement/subresource queries:
  - `GetDeviceImage*Requirements`, `GetDeviceImageSubresourceLayout`, `GetImageSubresourceLayout2`.
- Sync2 / barrier-related commands:
  - `CmdSetEvent2`, `CmdResetEvent2`, `CmdWaitEvents2` with deep validation of nested barrier arrays.
- Dynamic rendering + transfer commands:
  - `CmdBeginRendering`, `CmdEndRendering`, `CmdBlitImage2`, `CmdResolveImage2`.
- Dynamic state setters:
  - cull/front face/topology, viewport/scissor with count, depth/stencil/rasterizer toggles, index buffer bind, line stipple.
- Host image copy / transition APIs:
  - `CopyMemoryToImage`, `CopyImageToMemory`, `CopyImageToImage`, `TransitionImageLayout`.
- Descriptor/push-constant variants:
  - legacy + `*2`/template forms, with `VkWriteDescriptorSet` chain validation.
- KHR surface/swapchain/display paths:
  - create/destroy/query/present/acquire operations; device-group present helpers.
- Video KHR paths:
  - video profile/capabilities/formats, session creation/memory binding, begin/end/control coding, decode call validation.
- External memory/semaphore/fence interop:
  - fd/win32 handle import/export property queries and required extension checks.
- KHR alias wrappers:
  - many `...KHR` functions just extension-gate then forward to core `PreCallValidate...` equivalents.

### Dependencies and integration role
- Depends on generated Vulkan type/enum metadata and VUID mappings.
- Depends on runtime extension tables (`extensions`, `physical_device_extensions`) and feature gating logic.
- Integrates as first-line API guard in validation layers; manual validators are second-line semantic checks.
- Acts as a stable generated scaffold that reduces handwritten boilerplate and keeps spec conformance aligned with headers.

### Risks / maintenance concerns
- **Spec drift risk**: `allowed_structs_*` `pNext` whitelists can become stale as new extension structs land.
- **Coverage asymmetry**: some functions are thin wrappers or minimal (`CmdEndRendering` returns `skip` directly), relying on other layers/manual checks.
- **Duplication risk**: repeated large validation blocks (e.g., dependency/barrier patterns) increase generator correctness importance.
- **False positive/negative sensitivity**: incorrect VUID or mask domain wiring in generation affects many APIs at once.
- **Platform-path blind spots**: `#ifdef`-guarded code may receive less cross-platform test coverage.

### Study notes
- Read this file as **pattern-generated code**, not handcrafted logic.
- For behavior questions, inspect:
  1. the matching `manual_PreCallValidate*` implementation,
  2. extension enable/feature state setup,
  3. generator templates for `ValidateStructPnext` allowed-list synthesis.
- Fast navigation strategy:
  - Group by API family (`sync2`, `rendering`, `swapchain`, `video`, external handles) and compare shared validation motifs.
- If debugging a validation message, map VUID string in this file to spec text first, then verify extension/struct-chain preconditions.
