## CHUNK Notes — `sources/gaming/proton/vrclient_x64/unixlib_generated.cpp` (262144–524288)

### Purpose
This chunk is a generated ABI-bridge surface: a long registry of `wow64_*` entrypoints plus compile-time layout checks (`C_ASSERT` + `offsetof`) for OpenVR event/pose structs.  
It appears to map many OpenVR interface versions to wrapper functions and then lock struct memory layouts for cross-boundary compatibility.

### Important symbols / configuration
- `wow64_<Interface>_<Version>_<Method>` symbols dominate this chunk.
- Major interface families covered here:
  - `IVRCompositor` (`013` through `029`)
  - `IVROverlay` (`001` through `028`)
  - `IVRSystem` (`003` through `026`)
  - `IVRInput`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRSettings`, etc.
- Versioned method growth is explicit in naming:
  - compositor adds methods like `GetVulkan*ExtensionsRequired`, `SetExplicitTimingMode`, `SubmitWithArrayIndex`, `GetSubmitTexture`
  - overlay adds cursor/projection/subview/focus/message APIs over time
  - system adds runtime/query/input/foveation-related methods in newer versions
- `C_ASSERT(sizeof(...))` and `C_ASSERT(offsetof(...))` validate binary layout for many `VREvent_*` variants and `TrackedDevicePose_t`.

### Dependencies
- OpenVR type definitions (`VREvent_*`, `TrackedDevicePose_t`, interface method signatures).
- C/C++ ABI primitives: `sizeof`, `offsetof`, compile-time assert macro (`C_ASSERT`).
- Generated thunk/wrapper functions (`wow64_*`) expected to be defined elsewhere in the generated unit or companion code.

### Integration role
- Acts as compatibility glue between multiple OpenVR ABI versions and a `wow64` call boundary.
- Lets one runtime/service layer expose many historical interface versions without hand-written dispatch.
- Layout assertions protect event payload interpretation when data crosses module/ABI boundaries.

### Risks
- High fragility to upstream OpenVR signature/layout changes; stale generation can silently break ABI unless caught by asserts/link failures.
- Very large version matrix increases risk of omissions or wrong method ordering in dispatch tables.
- `undoc*` methods (`IVRControlPanel`, `IVRMailbox`) are opaque and harder to validate semantically.
- Compile-time asserts protect struct shape, not runtime semantic compatibility.

### Study notes
- Read this as generated mapping data, not business logic.
- Useful pattern: trace feature evolution by scanning version suffixes (e.g., `IVROverlay_022` vs `028`).
- For debugging ABI issues, focus on:
  1. missing/renamed `wow64_*` symbols,
  2. interface version method deltas,
  3. failing `C_ASSERT` offsets/sizes.
- Chunk ends mid-assert block (`VREvent_Data_t_1016`), so final struct-compat coverage continues in later chunks.
