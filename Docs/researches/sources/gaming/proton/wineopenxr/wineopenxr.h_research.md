# Research: sources/gaming/proton/wineopenxr/wineopenxr.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/wineopenxr/wineopenxr.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/wineopenxr/wineopenxr.h/chunk-7b6f983ea834-00001-of-00002_research.md` |
| 2 | 262144-383548 | `Docs/researches/chunks/sources/gaming/proton/wineopenxr/wineopenxr.h/chunk-7b6f983ea834-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7b6f983ea834-00001-of-00002`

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

### Chunk 2: `chunk-7b6f983ea834-00002-of-00002`

## `sources/gaming/proton/wineopenxr/wineopenxr.h` (chunk `chunk-7b6f983ea834-00002-of-00002`)

### Purpose
This chunk is the tail of Wine’s OpenXR header: it defines many extension-heavy `Xr*` structs, function-pointer typedefs (`PFN_xr...`), and optional direct API prototypes (`xr...`) for runtime/loader interaction.

### Important symbols / configuration
- `WINE_XR_ALIGN(8)` appears on flag/64-bit fields to enforce ABI-compatible packing/alignment.
- OpenXR struct-chaining pattern is pervasive: almost every struct starts with `XrStructureType type;` and `next` pointer.
- Aliases preserving KHR compatibility are present (for example `typedef XrBoxf XrBoxfKHR`, `typedef XrSpaceVelocities XrSpaceVelocitiesKHR`).
- `#ifndef XR_NO_PROTOTYPES` controls whether direct function declarations are emitted; otherwise consumers use function pointers only.
- Calling-convention macros matter for ABI: `XRAPI_PTR` (function pointer type) and `XRAPI_CALL` (prototype calling convention).

### Dependencies
- Core OpenXR handle/value types (`XrInstance`, `XrSession`, `XrSpace`, `XrTime`, etc.) defined earlier in header.
- Platform/graphics interop types are referenced: `LARGE_INTEGER` (Win32) and Vulkan objects (`VkInstance`, `VkDevice`, `VkPhysicalDevice`, `VkResult`).
- Heavy reliance on vendor extension namespaces (`FB`, `META`, `ML`, `MSFT`, `HTC`, `BD`, `ANDROID`, `VARJO`, `QCOM`, `EXT`, `KHR`).

### Integration role
- Serves as ABI contract surface between Wine/Proton OpenXR consumers and runtime dispatch.
- Enables both dynamic dispatch (`xrGetInstanceProcAddr` + `PFN_xr...`) and static-call style (prototypes when enabled).
- Covers broad feature families: composition layers, hand/body/eye/face tracking, scene/spatial anchors, world mesh, passthrough, virtual keyboard, performance, and graphics interop.

### Risks
- ABI break risk from incorrect alignment/packing or calling convention differences.
- Extension drift risk: missing/changed signatures when upstream OpenXR extension specs evolve.
- Two-call buffer APIs (`capacityInput`/`countOutput`) are error-prone for callers.
- Async `XrFutureEXT` workflows (`Async/Complete/Poll/Cancel`) require strict lifecycle handling to avoid leaks or stale handles.

### Study notes
- Read this as patterned API families:
1. `Create*`/`Destroy*` lifecycle pairs.
2. `Enumerate*` and `Get*` two-step buffer sizing.
3. Async triplets: `*Async`, `*Complete`, plus `xrPollFutureEXT`.
4. Spatial subsystems grouped by vendor suffix.  
- For implementation audits, prioritize signature parity between `PFN_xr...` and `xr...` declarations.
