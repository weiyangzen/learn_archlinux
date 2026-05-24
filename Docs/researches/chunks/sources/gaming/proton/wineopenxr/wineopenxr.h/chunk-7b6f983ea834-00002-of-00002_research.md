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
