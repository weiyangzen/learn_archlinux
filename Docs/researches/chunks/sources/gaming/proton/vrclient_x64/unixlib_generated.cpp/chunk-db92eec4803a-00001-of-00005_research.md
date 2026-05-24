## `sources/gaming/proton/vrclient_x64/unixlib_generated.cpp` (chunk 1/5)

### Purpose
This is an auto-generated dispatch table file for Proton/Wine VR client Unix calls. It maps numeric/unixlib call slots to concrete wrapper functions for many OpenVR interface versions.

### Important symbols / configuration
- `extern "C" const unixlib_entry_t __wine_unix_call_funcs[]`
  - Primary function-pointer table for native-width Unix calls.
- `extern "C" const unixlib_entry_t __wine_unix_call_wow64_funcs[]` (guarded by `#if defined(__x86_64__) || defined(__aarch64__)`)
  - Parallel table with `wow64_`-prefixed wrappers for WoW64 cross-arch calls.
- `#include "unix_private.h"`
  - Likely provides `unixlib_entry_t` and function declarations.
- `#if 0 / #pragma makedep unix`
  - Build-system dependency hint pattern used in Wine-generated sources.
- Coverage in this chunk includes large versioned families:
  - `IVRApplications`, `IVRCompositor`, `IVROverlay`, `IVRSystem`, `IVRInput`, `IVRRenderModels`, `IVRTrackedCamera`, etc.
  - Multiple interface revisions (e.g., `IVRCompositor_005..029`, `IVROverlay_001..028`, `IVRSystem_003..026`).

### Dependencies
- Generated wrapper symbols (all listed function names) must exist in linked translation units.
- Wine/Proton unixlib call infrastructure depends on stable table ordering and index mapping.
- OpenVR ABI/version compatibility is encoded via these versioned symbol names.

### Integration role
This file is a central ABI glue layer: runtime calls from Windows-side VR client code are routed through Wine unixlib into Unix-side implementations by table index. The WoW64 table mirrors this for mixed-bitness scenarios.

### Risks
- Order sensitivity: any insertion/reordering breaks call-index ABI.
- Native/WoW64 divergence: mismatched entry order/count can cause wrong dispatch.
- Regeneration drift: manual edits are forbidden and unsafe (`auto-generated` notice).
- Version sprawl: many interface revisions increase risk of missing/incorrect wrappers.
- Chunk is partial (ends mid-list), so final table termination/consistency cannot be confirmed from this slice alone.

### Study notes
- Treat this as generated artifact; inspect generator scripts and source manifests for real logic changes.
- Validate parity checks:
  - native vs `wow64_` ordering,
  - expected entry counts vs enum/call-ID definitions.
- For debugging wrong-call issues, map failing call index to this table position first.
- Follow-up chunks should confirm:
  - array completion and trailing sentinel behavior (if any),
  - full WoW64 table completeness,
  - any additional tables or metadata in the remainder of the file.
