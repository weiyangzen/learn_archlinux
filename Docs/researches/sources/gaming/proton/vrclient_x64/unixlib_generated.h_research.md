# Research: sources/gaming/proton/vrclient_x64/unixlib_generated.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/proton/vrclient_x64/unixlib_generated.h`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00007-of-00008_research.md` |
| 8 | 1835008-1864001 | `Docs/researches/chunks/sources/gaming/proton/vrclient_x64/unixlib_generated.h/chunk-84dc8ada75a5-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-84dc8ada75a5-00001-of-00008`

## Chunk Notes: `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk-84dc8ada75a5-00001-of-00008)

### Purpose
- Auto-generated ABI bridge header defining call-parameter structs for many OpenVR interfaces.
- Encodes RPC/thunk call layouts for both native x64 and WOW64 (`wow64_...`) paths.
- This chunk is a partial file view ending mid-definition at `IVRCompositor_IVRCompositor_021_*`.

### Important symbols / configuration
- File-level markers:
  - `/* This file is auto-generated, do not edit. */`
  - `#include <pshpack1.h>` indicates packed struct layout (1-byte packing).
- Core marshalling fields:
  - `struct u_iface u_iface;` appears first in nearly every call struct (interface/method dispatch handle).
  - `_ret` fields carry return values (`uint32_t`, `int8_t`, `uint64_t`, `float`, pointers via wrappers).
  - `struct u_buffer _ret;` used for string-like return payloads.
- WOW64 bridge pattern:
  - Parallel `wow64_*` structs mirror native structs.
  - Pointer fields wrapped with `W32_PTR(...)` to represent 32-bit pointer payloads on a 64-bit host boundary.

### API surface present in this chunk
- `IVRApplications` versions `001` through `008`:
  - Common app lifecycle/property methods across versions.
  - Progressive additions (examples in chunk): template launch, mime-type launch/defaulting, subprocess registration, internal process launch.
- `IVRChaperoneSetup` versions `004` to `006`:
  - Working/live bounds, seated/standing transforms, import/export buffers, preview/show/hide workflow.
- `IVRChaperone` versions `002` to `004`:
  - Calibration/play-area/bounds visibility/color controls; reset-zero-pose appears in newer version shown.
- `IVRClientCore` versions `002` to `003`:
  - Init/cleanup/interface lookup/error string helpers.
- `IVRCompositor` versions `005` through `020` (start of `021` visible):
  - Pose wait/get-last-pose pipeline, submit, frame timing/stats, fade/grid/skybox, mirror texture interop (D3D11/GL), reconnection/suspend controls, Vulkan extension query in later versions.
  - Versioned timing struct types (`w_Compositor_FrameTiming_*`) evolve across interface revisions.

### Dependencies
- C runtime types: `<stdarg.h>`, `<stddef.h>`, `<stdint.h>`.
- Internal bridge/runtime types (not defined in this chunk): `u_iface`, `u_buffer`, `W32_PTR`, `w_Texture_t`, `w32_*` mirror types, OpenVR math/pose types (`Hmd*`, `TrackedDevicePose_t`, etc.), Vulkan handle type `VkPhysicalDevice_T`.

### Integration role
- Serves as generated contract between caller and Unix-side implementation for VR client/compositor/chaperone/application APIs.
- Stable binary layout is the key integration function; call dispatch code elsewhere depends on these exact field orders/types.
- Multi-version structs allow runtime compatibility with differing OpenVR interface versions.

### Risks / pitfalls
- ABI fragility:
  - `pshpack1` + manual/auto-generated field order means any mismatch breaks marshalling.
- Cross-arch hazards:
  - `W32_PTR` conversion errors can cause pointer truncation/invalid dereference on WOW64 paths.
- Boolean and enum marshalling:
  - `int8_t` booleans and `uint32_t` enum-like fields require strict consistency with implementation.
- Buffer APIs:
  - Many methods take `char*` + length + optional error out pointers; size/termination handling bugs are easy.
- Version drift:
  - Similar method names with subtly different signatures between compositor/app versions increase dispatch risk.

### Study notes
- Treat this as generated ABI metadata, not business logic.
- Best reading strategy:
  - Compare same method across versions to spot signature changes.
  - Track when methods first appear (`LaunchTemplateApplication`, Vulkan extension queries, mirror texture release variants).
  - Verify native/wow64 struct parity method-by-method when debugging 32-bit client issues.
- Since chunk is partial, defer conclusions about full interface coverage until remaining chunks are reviewed.

### Chunk 2: `chunk-84dc8ada75a5-00002-of-00008`

## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00002-of-00008`)

### Purpose
Auto-generated ABI bridge definitions for OpenVR/SteamVR calls crossing Proton’s Unix/Windows boundary.  
Each method is represented as a packed parameter struct used for dispatch/marshalling, with both native (`..._params`) and WoW64 (`wow64_..._params`) forms.

### Important symbols / configuration patterns
- `struct u_iface u_iface`: common call envelope for interface/method dispatch.
- `_ret` fields: return-value slot embedded in each params struct (`uint32_t`, `int8_t`, `float`, `uint64_t`, `u_buffer`, etc.).
- `W32_PTR(...)`: pointer thunk wrapper for 32-bit guest -> 64-bit host pointer translation.
- Interface versioning encoded in names, e.g.:
  - `IVRCompositor_IVRCompositor_021` … `_029`
  - `IVRInput_IVRInput_003` … `_011`
  - `IVROverlay_IVROverlay_001` … `_003`
- Type-version suffixes indicate ABI-sensitive layout churn:
  - `w_Compositor_FrameTiming_103a` / `_1017` / `_251`
  - `Compositor_CumulativeStats_100` / `_1267`
  - `VRActiveActionSet_t_1015` / `_1016`
  - `InputBindingInfo_t_1517` / `_11030`

### Dependencies
- Strongly tied to OpenVR/OpenXR-adjacent data types: `TrackedDevicePose_t`, `w_Texture_t`, `VRTextureBounds_t`, `HmdMatrix34_t`, `VRBoneTransform_t`, `VREyeTrackingData_t`, etc.
- Graphics API interop surface present in compositor APIs:
  - D3D11 (`GetMirrorTextureD3D11`)
  - OpenGL shared texture APIs
  - Vulkan extension queries (`VkPhysicalDevice_T*`, extension string buffers)

### Integration role
- Serves as the generated contract layer consumed by runtime glue code that:
  - receives a method call,
  - interprets one of these structs,
  - performs pointer/size conversion (especially WoW64),
  - forwards into host VR runtime,
  - writes back `_ret` and out-params.
- This chunk is a high-traffic compatibility surface for rendering (`IVRCompositor`), input (`IVRInput`), overlays (`IVROverlay`), notifications, and utility subsystems.

### Notable evolution seen in this chunk
- `IVRCompositor`:
  - v022+ adds motion smoothing queries.
  - v024 adds stage override APIs.
  - v026+ adds benchmark results and pose prediction ID APIs.
  - v028 adds `SubmitWithArrayIndex`; v029 adds `GetSubmitTexture`.
  - `SetExplicitTimingMode` signature changes (bool-like in v021 to enum-like `uint32_t` in later versions).
- `IVRInput`:
  - progressive expansion from basic action APIs (v003) to richer skeletal, binding UI, binding info, dominant hand, and eye-tracking APIs (v011).
- `IVROverlay`:
  - early versions are basic lifecycle/visibility/texture; later versions add dashboard and richer metadata functions.

### Risks
- ABI/layout mismatch risk is high due to many versioned structs with near-identical names.
- `int8_t` booleans and mixed-width fields can introduce packing/alignment bugs if compiler settings differ.
- Buffer APIs (`char* + size`, raw `void* + byte counts`) are overflow/underfill sensitive.
- Undocumented interfaces (`IVRControlPanel_*_undoc*`, `IVRMailbox_*_undoc*`) increase semantic uncertainty and regression risk.
- Chunk ends mid-struct (`IVROverlay_003_SetOverl...`), so full method set cannot be inferred from this slice alone.

### Study notes
- Treat this file as generated ABI metadata, not behavioral logic.
- For debugging breakage, first map failure to exact interface version + struct variant.
- Verify paired native vs `wow64_` definitions for every changed method signature.
- Prioritize tests around compositor submit paths, skeletal input data paths, and overlay texture/event APIs since they combine pointers, sizes, and version churn.

### Chunk 3: `chunk-84dc8ada75a5-00003-of-00008`

### CHUNK Notes — `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00003-of-00008`)

**Purpose**
- This chunk is auto-generated RPC/ABI glue for OpenVR `IVROverlay` interfaces, defining call parameter structs used by Proton’s Unix bridge layer.
- It maps many interface versions (`IVROverlay_003` through `_014`) into marshaled C structs for cross-boundary invocation.

**Important symbols / configuration**
- Core struct pattern:
  - `struct IVROverlay_IVROverlay_<ver>_<Method>_params`
  - `struct wow64_IVROverlay_IVROverlay_<ver>_<Method>_params`
- Common fields:
  - `u_iface` (dispatch/interface context)
  - `_ret` (method return value; often `uint32_t`, sometimes `int8_t`, `uint64_t`, or `u_buffer`)
  - method arguments in ABI-safe form
- `W32_PTR(...)` is the key WOW64 adaptation macro for pointer-size translation.
- Methods span overlay lifecycle, visuals, transforms, input/events, dashboard, keyboard, focus/navigation, and texture interop.
- Version drift is visible via signature/type changes, e.g.:
  - `SetOverlayTexture`: older forms use `(eTextureType, void *pTexture)`, later forms use `const w_Texture_t *`.
  - `PollNextOverlayEvent` event struct types evolve (`w_VREvent_t_*`) and newer versions include `uncbVREvent`.
  - Later versions add APIs like `GetOverlayTexture`, `ReleaseNativeOverlayHandle`, `GetOverlayTextureSize`, `SetOverlayIntersectionMask`.

**Dependencies**
- Internal bridge/runtime types: `u_iface`, `u_buffer`, `W32_PTR`.
- OpenVR-ish data types: `HmdMatrix34_t`, `HmdVector2_t`, `HmdRect2_t`, `VRTextureBounds_t`, `VROverlayIntersection*`, `VREvent` wrappers, `w_Texture_t`.
- Requires consistent definitions from other generated headers/source units for these referenced types.

**Integration role**
- Acts as the contract layer between caller-side stubs and callee-side Unix implementation for VR overlay operations.
- Enables multi-version compatibility: callers bound to different `IVROverlay` versions can still route through one bridge implementation.
- WOW64 twin structs indicate explicit support for 32-bit Windows clients talking to 64-bit Unix-hosted components.

**Risks**
- High ABI fragility: any mismatch in field order, packing, pointer wrapping, or `_ret` type breaks calls silently/crash-prone.
- Version-specific signature drift increases risk of wrong dispatch or bad marshaling if generator/runtime mapping is out of sync.
- Pointer-heavy methods (`GetOverlayTexture`, event polling, matrix/vector outputs) are sensitive to lifetime/ownership and size assumptions.
- Chunk is partial (starts/truncates mid-structure), so full validation requires adjacent chunks.

**Study notes**
- Treat this as generated artifact; primary logic likely lives in generator templates and dispatch tables, not here.
- For debugging, compare one method across versions (e.g., `SetOverlayTexture`, `PollNextOverlayEvent`, `GetOverlayTexture`) to understand interface evolution and bridge handling requirements.
- Verify WOW64 and native variants remain structurally aligned except pointer wrappers and any intentional ABI differences.

### Chunk 4: `chunk-84dc8ada75a5-00004-of-00008`

## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00004-of-00008`)

**Purpose**
- This chunk is generated ABI marshalling metadata for `IVROverlay` interface calls, covering versions `014` through at least `024`.
- For each API method, it defines two wire structs: native (`IVROverlay_*_params`) and WOW64 (`wow64_IVROverlay_*_params`) with 32-bit pointer wrappers.

**Important symbols/config**
- Core framing fields: `struct u_iface`, return slots like `_ret` (`uint32_t`, `uint64_t`, `int8_t`), and occasional `struct u_buffer _ret`.
- Cross-arch pointer translation: `W32_PTR(...)` macro in all WOW64 variants.
- Versioned event payload ABI changes are explicit:
  - `PollNextOverlayEvent` uses `w_VREvent_t_106` (v016), `w_VREvent_t_1011` (v017), `w_VREvent_t_1016` (v018), `w_VREvent_t_1322` (v019+).
- Notable API surface growth seen in this range:
  - v017 adds dual-analog transform methods.
  - v021 adds curvature methods.
  - v022 adds cursor transform/cursor override and laser haptic methods.
- Texture raw upload signature changes:
  - older: `unDepth`
  - v022+: `unBytesPerPixel`

**Dependencies**
- SteamVR/OpenVR-type structs and enums: `HmdMatrix34_t`, `HmdRect2_t`, `HmdVector2_t`, `HmdColor_t`, `VRTextureBounds_t`, `VROverlayIntersection*`.
- Texture/event wrapper types: `w_Texture_t`, `w32_Texture_t`, versioned `w_VREvent_t_*`.
- Internal unixlib ABI helpers: `u_iface`, `u_buffer`, `W32_PTR`.

**Integration role**
- Acts as the contract between generated dispatch code and runtime handlers for VR overlay calls.
- Ensures method-level binary compatibility across interface versions and 32/64-bit boundaries inside Proton’s VR client bridge.

**Risks**
- ABI fragility: any mismatch in field order/type/packing between these structs and dispatcher/consumer code will corrupt calls.
- WOW64 pointer conversion risk: wrong `W32_PTR` mapping or missing conversion can break memory access.
- Version skew risk: event/type changes across `IVROverlay` versions can cause silent misdecode if wrong struct variant is used.
- Semantic migration risk around `SetOverlayRaw` (`unDepth` vs `unBytesPerPixel`) when supporting mixed versions.

**Study notes**
- Treat this file as generated; hand edits are high-risk and likely overwritten.
- When debugging overlay issues, map failing call by exact interface version and method name first, then verify native vs WOW64 struct pairing.
- For regressions around input/events, prioritize checking `PollNextOverlayEvent` type version alignment.
- Chunk ends mid-definition (`IVROverlay_IVROverlay_024_*`), so complete method coverage for v024 is in later chunks.

### Chunk 5: `chunk-84dc8ada75a5-00005-of-00008`

## `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00005-of-00008`)

**Purpose**
- Generated ABI-marshalling header for Proton’s `vrclient` Unix bridge, defining per-method parameter structs for OpenVR interfaces.
- This chunk is dominated by `IVROverlay` (versions `024`–`028`), then `IVRRenderModels` (`001`–`006`), `IVRResources_001`, `IVRScreenshots_001`, `IVRSettings_001`–`003`, and `IVRSystem_003` onward.

**Important symbols / configuration patterns**
- Every method has paired structs:
- Native form: `struct IVR..._params`
- WOW64 form: `struct wow64_IVR..._params` using `W32_PTR(...)` for 32-bit pointer translation.
- Common framing fields: `struct u_iface u_iface`, return slots like `_ret` (`uint32_t`, `int8_t`, `float`, `struct u_buffer`, pointer returns), then method args in ABI order.
- Versioned wire types are explicit in names, e.g. `w_VREvent_t_11030`, `w_VREvent_t_1168`, `w_VREvent_t_223`, `w_RenderModel_t_0912`, `w_RenderModel_TextureMap_t_1237`.
- Observable API evolution in this chunk:
- `IVROverlay_026/027` include `WaitFrameSync`.
- `IVROverlay_028` adds subview APIs (`CreateSubviewOverlay`, `SetSubviewPosition`).
- `IVRRenderModels` moves from sync to async loads and adds D3D11-specific texture paths.
- `IVRSettings` signatures differ by version (some with defaults, later variants without defaults).
- `IVRSystem` versions show incremental capability growth (e.g., `DriverDebugRequest`, sorted device index query).

**Dependencies**
- OpenVR math/data types: `HmdMatrix34_t`, `HmdMatrix44_t`, `HmdVector2_t`, `HmdRect2_t`, `TrackedDevicePose_t`, `DistortionCoordinates_t`, overlay/render-model structs.
- Internal bridge helpers/macros: `u_iface`, `u_buffer`, `W32_PTR`, and `w_*/w32_*` type families.
- Graphics interop handles are opaque pointers (`void *`) for native texture and D3D11 paths.

**Integration role**
- Acts as the contract between generated dispatch stubs and runtime bridge code that marshals guest app calls into host-side OpenVR.
- Supports cross-arch compatibility by keeping native and WOW64 layouts side-by-side, enabling the same interface versions to work for both 64-bit and 32-bit callers.

**Risks**
- High ABI fragility: any field order/type drift breaks call marshalling silently.
- Pointer-width conversion hazards in WOW64 structs (`W32_PTR`) can corrupt pointers if type mappings diverge.
- Versioned event/render-model struct mismatches are easy failure points due to many similarly named variants.
- `int8_t` boolean returns/params rely on consistent sign/packing across compilers/ABIs.

**Study notes**
- Treat this file as generated, not hand-edited source of truth; behavior lives in generator + dispatch implementation.
- For debugging call failures, verify three things first:
- Interface version selected (`_024` vs `_028`, etc.).
- Exact `w_*` struct variant used for that method.
- WOW64 vs native path and corresponding pointer wrappers.
- Chunk starts/ends mid-stream, so complete interface coverage and generator metadata must be confirmed in adjacent chunks/files.

### Chunk 6: `chunk-84dc8ada75a5-00006-of-00008`

## CHUNK Notes — `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk-84dc8ada75a5-00006-of-00008)

### Purpose
This chunk is autogenerated ABI-marshalling metadata for `IVRSystem` interface calls across many OpenVR interface versions (`006` through at least `026`).  
It defines per-method parameter structs for:
- native 64-bit calls (`IVRSystem_IVRSystem_0xx_*_params`)
- WoW64 translation paths (`wow64_IVRSystem_IVRSystem_0xx_*_params`) using `W32_PTR(...)` pointer wrappers

### Important symbols / configuration
- `struct u_iface u_iface`: common call envelope field present in every RPC-like struct.
- `_ret` fields encode return value transport (`int8_t`, `uint32_t`, `uint64_t`, `float`, pointers, or `u_buffer`).
- `W32_PTR(...)`: critical pointer-size translation macro for 32-bit guest -> 64-bit host interop.
- API-version-specific payload types:
  - `w_VREvent_t_*` and `w32_VREvent_t_*` evolve by version (`0910`, `0911`, `1322`, `223`, etc.).
  - `w_VRControllerState001_t` / `w32_...` and size-gated variants.
  - `w_HiddenAreaMesh_t` / `w32_...`.

### Notable API evolution visible in this chunk
- `GetDXGIOutputInfo` changes signature shape across versions (older dual outputs vs later single adapter index).
- `PollNextEvent*` gains explicit `uncbVREvent` size argument in newer versions.
- `ComputeDistortion` transitions from pointer return to boolean return + out param (`pDistortionCoordinates`) in later versions.
- `GetControllerState*` gains `unControllerStateSize` in later versions.
- `GetHiddenAreaMesh` gains `type` argument in later versions.
- `GetOutputDevice` appears (`016+`), then adds `VkInstance_T *pInstance` (`017+`).
- Newer versions add:
  - `GetArrayTrackedDeviceProperty`
  - app lifecycle/input hints (`IsInputAvailable`, `ShouldApplicationPause`, etc.)
  - `GetAppContainerFilePaths`, `GetRuntimeVersion`
  - `PollNextEventWithPoseAndOverlays`
  - `ComputeDistortionSet`, `GetEyeTrackedFoveationCenter` (`026`, appears at chunk tail)

### Dependencies
- Strongly depends on shared type definitions elsewhere: `TrackedDevicePose_t`, `HmdMatrix34_t`, `HmdMatrix44_t`, `DistortionCoordinates_t`, `DistortionCoordinate_t`, `HmdVector2_t`, Vulkan handle types, and generated `w_*/w32_*` event/controller/mesh structs.
- Depends on marshalling runtime conventions around `u_iface`, `u_buffer`, and pointer conversion macros.

### Integration role
This header is the ABI contract between call stubs and dispatch/marshalling code in Proton’s VR client Unix bridge.  
Callers pick the exact struct matching the negotiated `IVRSystem` version and architecture mode (native vs WoW64), then transport it through the Unixlib boundary.

### Risks
- Wrong interface-version struct selection can silently corrupt call frames.
- WoW64 pointer translation mistakes (`W32_PTR`) can truncate/alias pointers.
- Event/controller struct-size drift (`uncbVREvent`, `unControllerStateSize`) is a high-risk compatibility point.
- Buffer APIs (`GetString*`, `GetArray*`, debug request responses) are prone to size/termination misuse.
- Mixed `int8_t` booleans and packed layout across compilers/ABIs can cause subtle marshalling bugs.

### Study notes
- Treat this file as generated ABI data, not handwritten logic.
- For debugging, map runtime failures to exact `(interface version, method, native/wow64 struct)` tuple first.
- Cross-check each method against OpenVR versioned interface docs when behavior differs.
- Chunk ends mid-definition (`GetEyeTrackedFoveationCenter` wow64 struct), so final fields continue in next chunk.

### Chunk 7: `chunk-84dc8ada75a5-00007-of-00008`

### CHUNK `chunk-84dc8ada75a5-00007-of-00008`  
**Source:** `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (partial view)

**Purpose**
- This chunk is generated ABI glue for Proton’s `vrclient` Unix bridge.
- It defines call-parameter structs for many OpenVR interface methods and their `wow64_` counterparts, then a large `enum unix_funcs` dispatch index list.
- Scope here includes late `IVRSystem_026`, `IVRTrackedCamera_001..006`, and a very large portion of compositor/overlay/system/versioned function IDs.

**Important symbols / configuration**
- `struct ..._params`: per-method marshaling layout (`u_iface` + return slot + args).
- `struct wow64_..._params`: 32-bit caller marshaling variants using `W32_PTR(...)`.
- Core bridge fields/macros:
  - `u_iface` (call context/handle carrier),
  - `u_buffer` (string/buffer return wrapper),
  - `W32_PTR` (pointer-width translation wrapper).
- Versioned API naming is explicit in symbol names, e.g.:
  - `IVRSystem_IVRSystem_026_*`
  - `IVRTrackedCamera_IVRTrackedCamera_00X_*`
  - `unix_IVRCompositor_IVRCompositor_0XX_*`, `unix_IVROverlay_IVROverlay_0XX_*`.
- `#include <poppack.h>` indicates packed-layout discipline around these ABI structs.

**Dependencies**
- OpenVR/OpenXR-adjacent VR types: `HmdMatrix44_t`, `HmdVector2_t`, `TrackedDevicePose_t`, `VRTextureBounds_t`, etc.
- Proton/Wine translated structs: `w_*` and `w32_*` variants (`w_CameraVideoStreamFrameHeader_t_*`, controller state structs).
- Enum dispatch depends on strict ordering consistency with implementation-side function tables.

**Integration role**
- Acts as the contract between Windows-side VR API calls and Unix-side implementation dispatch.
- The `enum unix_funcs` values are likely used as stable RPC/thunk IDs; the corresponding `_params` structs define exact wire layout per call.
- Versioned duplication preserves compatibility across many OpenVR interface revisions.

**Risks**
- ABI fragility: any field/order/type mismatch breaks cross-arch marshaling.
- `wow64` pointer translation mistakes can corrupt memory or return paths.
- Large monotonic enum is high-risk for off-by-one/index drift if regenerated inconsistently with dispatch code.
- Mixed handle representations across versions (`void*` vs `uint64_t` camera handles) increase compatibility hazards.
- Auto-generated file: manual edits are likely to be overwritten and can desync from generator outputs.

**Study notes**
- Track API evolution patterns visible here:
  - `IVRTrackedCamera` grows features (texture APIs, tracking-space methods, camera index support).
  - `IVRCompositor`/`IVROverlay` show long additive version histories.
- For deeper validation, compare with:
  - adjacent chunk(s) for initial packing/setup macros and enum start/end,
  - implementation files that consume `unix_funcs` ordering.
- Useful audit strategy: script-check one-to-one mapping between enum IDs and generated thunk handlers, plus native/wow64 struct parity.

### Chunk 8: `chunk-84dc8ada75a5-00008-of-00008`

## Chunk Notes: `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00008-of-00008`)

### Purpose
- This tail chunk appears to be the end of an auto-generated symbol list (likely an enum/table) for Unix-side VR bridge entrypoints.
- It enumerates callable wrappers for multiple OpenVR interface versions, then closes the declaration block and `extern "C"` guard.

### Important Symbols / Configuration
- `unix_IVRSystem_IVRSystem_015_*` through `unix_IVRSystem_IVRSystem_026_*`: versioned IVRSystem method wrappers.
- API evolution is visible in-symbol:
  - Added later: `GetArrayTrackedDeviceProperty` (from `019+`), `PollNextEventWithPoseAndOverlays` (`023+`), `ComputeDistortionSet` and eye-tracked foveation calls (`026`), `SetSDKVersion` (`026`).
- `unix_IVRTrackedCamera_IVRTrackedCamera_001_*` through `_006_*`: versioned camera interface wrappers.
  - Progression includes frame buffer APIs, texture interop (`D3D11`, `GL`), and tracking-space controls in `_006`.
- `#ifdef __cplusplus ... extern "C"` indicates C ABI exposure for C++ consumers.

### Dependencies
- Depends on OpenVR/SteamVR interface contracts (`IVRSystem`, `IVRTrackedCamera`) and their exact versioned method sets.
- Depends on generated-code pipeline consistency: symbol order/naming must match corresponding dispatch/handler code elsewhere.

### Integration Role
- Serves as ABI glue surface for Proton `vrclient_x64` Unix interop.
- Likely consumed by a dispatcher (index/function-pointer mapping) to route cross-boundary calls into correct interface-version handlers.

### Risks
- Order-sensitive generated lists can cause ABI breakage if producer/consumer disagree on symbol ordering.
- Version skew risk: missing or mis-versioned methods can silently misroute calls.
- Manual edits are fragile and likely overwritten by regeneration.
- Cross-API texture methods (`D3D11`/`GL`) raise platform-specific handling risk if dispatch stubs are inconsistent.

### Study Notes
- Verify this list against the generator source and the runtime dispatch switch/table to confirm 1:1 ordering.
- Check where interface version negotiation occurs; this list alone does not show selection logic.
- Focus regression checks on newest deltas (`IVRSystem_026`, `IVRTrackedCamera_006`) since they add nontrivial capabilities (foveation, tracking-space, texture paths).
