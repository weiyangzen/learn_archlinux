## `sources/gaming/proton/wineopenxr/wineopenxr.h` (CHUNK `00001/00002`)

### Purpose
Auto-generated OpenXR C header for Wine/Proton interop, derived from Khronos `xr.xml`. It defines API constants, ABI macros, handles, enums, and struct layouts used to compile and binary-interface with OpenXR runtimes.

### Important symbols / configuration
- Generation/guarding:
  - `/* Automatically generated ... DO NOT EDIT */`
  - include guard `__WINE_OPENXR_H`
- ABI/calling conventions:
  - `XRAPI_CALL` defaults to `__stdcall` (unless `WINE_XR_HOST`)
  - `XRAPI_PTR`, `WINE_XR_ALIGN`, `XR_PTR_SIZE`
  - `XR_DEFINE_HANDLE`, `XR_DEFINE_OPAQUE_64`, `XR_NULL_HANDLE`
- Versioning:
  - `XR_MAKE_VERSION`, `XR_VERSION_MAJOR/MINOR/PATCH`
  - `XR_CURRENT_API_VERSION` = `1.1.52`
- Global constants:
  - size/path/name limits (`XR_MAX_*`)
  - extension/version macros (`XR_*_SPEC_VERSION`, `XR_*_EXTENSION_NAME`)
- Core type system:
  - opaque handles (`XrInstance`, `XrSession`, `XrSpace`, etc.)
  - flags typedefs (`XrFlags64`-based)
  - massive enums: `XrResult`, `XrStructureType`, `XrObjectType`, tracking/space/render/passthrough/etc.
- Struct contract pattern:
  - almost all extensible structs begin with `XrStructureType type;` and `next` pointer for extension chaining.

### Dependencies
- Direct includes: `<windef.h>`, `<stdint.h>`.
- Implicit external type dependencies in this chunk:
  - D3D/COM types (`ID3D11Device`, `ID3D12Device`, `IUnknown`, `LUID`, etc.)
  - Vulkan types (`VkInstance`, `VkDevice`, `VkImage`, `PFN_vkGetInstanceProcAddr`, etc.)
- Practical dependency implication: translation units must have the required platform/graphics declarations visible (directly or via include order elsewhere).

### Integration role
This file is the ABI contract layer between Wine’s OpenXR implementation and callers/runtimes. It standardizes binary layout and symbolic IDs for:
- runtime entrypoint negotiation (`PFN_xrGetInstanceProcAddr`, loader/layer negotiate structs),
- graphics bindings across D3D/OpenGL/Vulkan,
- vendor/extension features (META/FB/MSFT/HTC/ML/VARJO/etc.),
- event/result/structure typing across the entire OpenXR object lifecycle.

### Risks / pitfalls
- Regeneration drift: manual edits are unsafe and will be overwritten.
- ABI fragility: incorrect packing/calling convention/alignment (`WINE_XR_ALIGN`, `__stdcall`) can break runtime compatibility.
- Extension churn: very large vendor-specific surface area increases mismatch risk with runtime/loader versions.
- Include-order hazards: missing external graphics/COM type declarations can cause compile failures.
- Chunk boundary warning: this chunk ends mid-declaration (`XrWorldMeshBlockStat...`), so full-file verification requires chunk 2.

### Study notes
- Treat this header as generated schema, not implementation logic.
- When debugging behavior, map issues by:
  1. `XrStructureType` value,
  2. paired create/info/result structs,
  3. corresponding `XrResult` error space.
- For compatibility work, prioritize checking:
  - handle typedef mode (`XR_PTR_SIZE`),
  - `type/next` chain correctness,
  - graphics binding structs and required external SDK types.
