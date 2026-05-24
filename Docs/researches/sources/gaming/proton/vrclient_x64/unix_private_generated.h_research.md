# Research: sources/gaming/proton/vrclient_x64/unix_private_generated.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/unix_private_generated.h`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unix_private_generated.h/chunk-58fc842af7af-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unix_private_generated.h/chunk-58fc842af7af-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unix_private_generated.h/chunk-58fc842af7af-00003-of-00004_research.md` |
| 4 | 786432-922653 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unix_private_generated.h/chunk-58fc842af7af-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-58fc842af7af-00001-of-00004`

## `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk 1/4)

### Purpose
Auto-generated ABI surface for Proton’s `vrclient_x64` bridge: it declares many **versioned OpenVR/SteamVR C++ interfaces** as pure-virtual structs (`u_IVRSystem_IVRSystem_003`, `u_IVRCompositor_IVRCompositor_026`, etc.).  
This chunk is a partial file view and ends mid-declaration (`u_IVRInput_IVRInput_010`), so coverage is incomplete by design.

### Important symbols and configuration
- File-level markers:
  - `/* This file is auto-generated, do not edit. */`
  - `extern "C"` block + `#ifdef __cplusplus` guarded virtual tables.
- Core naming pattern:
  - `u_IVR<Interface>_<Interface>_<version>` for interface revisions.
  - Versioned payload/types like `u_VREvent_t_090`, `u_VREvent_t_1322`, `u_Compositor_FrameTiming_1017`, etc.
- Major interface families present in this chunk:
  - `IVRSystem` (`003` … `021`)
  - `IVRCompositor` (`005` … `026`)
  - `IVROverlay` (`001` … `024`)
  - `IVRInput` (`003` … `010`, truncated)
  - `IVRApplications`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRSettings`, `IVRChaperone*`, `IVRNotifications`, `IVRResources`, `IVRIOBuffer`, `IVRHeadsetView`, `IVRDriverManager`, `IVRClientCore`, `IVROverlayView`.
- Evolution visible in signatures:
  - Newer versions add methods for Vulkan, explicit timing, motion smoothing, skeletal input, dashboard/keyboard overlay behaviors, screenshot/mirror texture handling, etc.

### Dependencies
- Strong type coupling to OpenVR-style structs/enums not defined here:
  - math/pose: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector2_t`, `TrackedDevicePose_t`
  - rendering/texture: `u_Texture_t`, `VRTextureBounds_t`
  - event/input structs: many `u_*` versioned structs
  - graphics API hooks: `VkPhysicalDevice_T`, `VkInstance_T`
- Depends on exact C++ vtable ABI and matching typedefs from companion generated headers.

### Integration role
This header is the **version-compatibility contract** between caller and runtime bridge: each struct preserves method ordering/signatures for a specific OpenVR interface revision so clients requesting older/newer interface strings can still bind correctly.

### Risks
- ABI fragility: any reordering/signature drift breaks binary compatibility.
- Version-crossing hazards: wrong event/frame/input struct version can corrupt reads.
- Ownership/lifetime risk for raw pointers/handles (`void*`, textures, native handles).
- Platform API edge cases around Vulkan/D3D11/GL interop methods.
- Manual edits are unsafe (generated file).

### Study notes
- Track interface evolution by diffing versions within the same family (e.g., `IVRCompositor_020` → `024` → `026`).
- Build a method matrix keyed by interface version and payload struct version.
- Verify how `IVRClientCore::GetGenericInterface` selects these vtables and where thunk/marshalling code for each method lives in adjacent generated sources.

### Chunk 2: `chunk-58fc842af7af-00002-of-00004`

## `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk `58fc842af7af-00002-of-00004`)

### Purpose
This chunk is generated ABI glue for OpenVR/SteamVR in Proton’s `vrclient_x64` path. It declares:
- Versioned C++ interface vtables (`u_IVRSystem_*`, `u_IVRCompositor_*`, `u_IVROverlay_*`, `u_IVRInput_*`, etc.).
- Per-method bridge entrypoints returning `NTSTATUS`, plus `wow64_` variants for 32-bit caller compatibility.

### Important symbols / configuration
- **Versioned interfaces**: e.g. `IVRCompositor_027/028/029`, `IVRSystem_022/023/026`, `IVROverlay_025..028`, `IVRInput_011`.
- **Naming convention**:
  - `u_...` structs = interface layouts with exact method order/signatures.
  - `Interface_Version_Method(void *)` = generated dispatch thunk.
  - `wow64_Interface_Version_Method(void *)` = WOW64 marshalling thunk.
- **Feature evolution visible in signatures**:
  - Compositor adds `SubmitWithArrayIndex`, `GetSubmitTexture`, explicit timing, motion smoothing, stage override, benchmark/prediction IDs.
  - Input evolves with skeletal, dominant hand, binding UI, binding variant, eye-tracking.
  - Overlay evolves with `WaitFrameSync`, pre-curve pitch, subview overlay APIs.
- **Undocumented blocks**: `IVRControlPanel_006` and `IVRMailbox_001` use `undoc*` placeholders.

### Dependencies
- OpenVR type universe (`HmdMatrix*`, `TrackedDevicePose_t`, `VRTextureBounds_t`, `VREvent`, etc.).
- Windows/Wine syscall-style status handling (`NTSTATUS`) and WOW64 compatibility layer.
- Other generated type definitions in adjacent chunks/headers (many `u_*` structs referenced but not defined here).

### Integration role
This file is the contract layer between app-facing VR API versions and Proton/Wine runtime dispatch. It enables:
- Runtime selection of exact OpenVR interface version.
- Stable binary compatibility across SteamVR API revisions.
- Cross-arch call translation (`x64` and WOW64 thunking).

### Risks
- **ABI fragility**: vtable order/signature mismatch would silently break calls.
- **Version drift**: new SteamVR versions require regenerated bindings; stale entries cause missing/incorrect methods.
- **Undocumented methods**: `undoc*` functions are hard to validate and prone to behavioral regressions.
- **Marshalling hazards**: pointer-heavy signatures and packed structs increase crash/corruption risk, especially in `wow64_` paths.

### Study notes
- Treat this as generated source-of-truth for callable surface, not business logic.
- Compare interface versions side-by-side to map API deltas quickly.
- For debugging, map a failing runtime call to:
  1. interface version string resolved at runtime,
  2. corresponding thunk symbol,
  3. method index/order in the `u_*` struct.
- Prioritize verification of methods newly introduced in higher versions (`028/029`, `011`) and undocumented control/mailbox paths.

### Chunk 3: `chunk-58fc842af7af-00003-of-00004`

## CHUNK Notes: `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk-58fc842af7af-00003-of-00004)

### Purpose
This chunk is an auto-generated syscall/thunk prototype block for Proton’s `vrclient_x64` bridge, mapping many OpenVR/SteamVR interface methods to `NTSTATUS`-returning entrypoints. It primarily covers `IVROverlay*` APIs (many historical versions), then `IVRRenderModels`, `IVRResources`, `IVRScreenshots`, and `IVRSettings`.

### Important symbols and configuration patterns
- Naming pattern: `Interface_InterfaceVersion_Method`, e.g. `IVROverlay_IVROverlay_022_SetOverlayTransformCursor`.
- Dual ABI pattern per method:
  - native thunk: `IVR...(...)`
  - WoW64 thunk: `wow64_IVR...(...)`
- All entrypoints use `NTSTATUS` and `void *` marshaled argument blocks, indicating generated call-pack dispatch rather than typed C signatures.
- Versioned interface fan-out is extensive (`IVROverlay_001` through at least `_028` in this chunk), showing strict compatibility with multiple SteamVR interface revisions.

### Dependency signals
- Depends on Windows/NT-style status contract (`NTSTATUS`) and WoW64 cross-arch mediation.
- Depends on OpenVR interface versioning semantics (`IVROverlay_00x`, `IVRRenderModels_00x`, etc.).
- Implies adjacent generated marshalling structs/dispatch code elsewhere in the same generated pipeline.

### Integration role
- Acts as a low-level ABI boundary between client code and runtime-specific implementations.
- Provides stable exported thunk names for runtime dispatch across API versions and architectures (64-bit + WoW64 callers).
- Serves as a compatibility layer so Proton can route legacy and newer VR interface calls without requiring one single API revision.

### Notable API evolution visible in this chunk
- `IVROverlay` grows from basic CRUD/visibility/texture ops to advanced features:
  - dashboard + keyboard flow (`ShowKeyboardForOverlay`, `SetKeyboardPositionForOverlay`)
  - focus/navigation (`GetGamepadFocusOverlay`, neighbor movement)
  - geometry/interaction controls (`SetOverlayIntersectionMask`, cursor/projection transforms, curvature/pre-curve pitch)
  - sync and composition additions (`WaitFrameSync`, subview overlays in `_028`)
- `IVRRenderModels` evolves from sync model loading to async texture/model APIs and D3D11-specific paths.
- `IVRSettings` appears in typed getter/setter variants across versions (`_001`, `_002`).

### Risks
- `void *` marshalling removes compile-time type safety; correctness relies entirely on generated packing/unpacking.
- High risk of ABI breakage if struct layout or method ordering drifts from OpenVR definitions.
- Massive duplication across versions increases maintenance/debug complexity when generation inputs change.
- Chunk is partial/truncated (ends mid-symbol), so full interface coverage and consistency checks require adjacent chunks.
- Minor anomaly at chunk start (`ons_002_RemoveNotification`) suggests boundary cut or token clipping; verify in full file.

### Study notes
- Best way to reason about behavior is by diffing version deltas (`_021` → `_022` → `_024` → `_026` → `_028`) to see exactly when capabilities were introduced.
- Map each thunk name to its marshalling struct and implementation target in generated `.c/.cpp` files.
- Validate WoW64/native parity automatically (symbol count + method-name matching) to catch generation regressions early.

### Chunk 4: `chunk-58fc842af7af-00004-of-00004`

### CHUNK Notes — `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk 4/4)

**Purpose**
- This chunk is a generated declaration block for VR interface thunk entrypoints, not implementation logic.
- It enumerates exported wrapper functions for multiple OpenVR interface versions, mainly `IVRSettings`, `IVRSystem`, and `IVRTrackedCamera`.

**Important symbols / configuration**
- Function naming pattern:  
  - Native path: `IVR<Interface>_<Version>_<Method>(void *)`  
  - 32-bit compatibility path: `wow64_IVR<Interface>_<Version>_<Method>(void *)`
- Return type is almost always `NTSTATUS`, indicating Windows-style status propagation in the bridge layer.
- `void *`-only signatures imply argument packing/unpacking is handled by generated marshalling code elsewhere.
- `extern "C"` guard at end confirms C linkage for symbol stability across C/C++.

**Observed API coverage in this chunk**
- `IVRSettings`: v002–v003 methods (`Set/Get*`, section/key removal, error-name mapping).
- `IVRSystem`: broad version ladder (`003` up through `026`) with evolving method surface:
  - Core rendering/tracking/event methods repeated across versions.
  - Later-version additions visible (examples: controller role mapping, `GetOutputDevice`, array property retrieval, quit-ack APIs, runtime/app container path queries, distortion set/foveation, SDK version setter).
- `IVRTrackedCamera`: versions `001`–`006`, moving from early stream controls to newer texture/space methods.

**Dependencies and integration role**
- Depends on generated interface/version maps and thunk marshalling infrastructure.
- Integrates as part of Proton/Wine VR client interop, exposing many OpenVR ABI-versioned entrypoints plus WOW64 variants for mixed-arch processes.

**Risks**
- High ABI fragility: incorrect marshalling for any `void *` payload can break calls silently.
- Version-drift risk: many near-duplicate declarations increase chance of missing/incorrect method coverage when OpenVR updates.
- WOW64 parity risk: native and `wow64_` paths must stay behaviorally aligned.
- Large generated surface complicates manual review; regressions are likely to hide in per-version deltas.

**Study notes**
- Treat this file as generated contract metadata; verify behavior in corresponding generated source/thunk tables.
- For auditing, diff by interface version to identify first appearance/removal of methods.
- Prioritize tests around boundary methods added in newer versions (`019+`, `023`, `026`) and cross-check WOW64/native equivalence.
