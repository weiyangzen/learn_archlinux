# Research: sources/gaming/proton/vrclient_x64/cppIVRNotifications_IVRNotifications_001.cpp

Source group: `group-018208-b96ac1dcaf9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_007.cpp`
- **Purpose:** Auto-generated thunk layer that forwards `IVRInput` v007 calls from Proton/Wine-side parameter blocks into Unix-side `u_IVRInput_IVRInput_007` methods.
- **Important symbols/config:** `IVRInput_IVRInput_007_*` and `wow64_IVRInput_IVRInput_007_*`; `#if defined(__x86_64__) || defined(__aarch64__)` enables WOW64 entrypoints; path normalization only in `SetActionManifestPath` via `vrclient_dos_to_unix_path`.
- **Data/ABI handling:** Multiple wrappers marshal struct payloads through local `u_*` temporaries (`u_InputDigitalActionData_t`, `u_InputPoseActionData_t`, `u_InputOriginInfo_t`, etc.) and copy back out after call.
- **Dependencies:** `unix_private.h` for param structs, interface types, helper conversions, and ABI-specific `u_*` type aliases (including version-tagged layouts like `u_InputSkeletalActionData_t_113b`).
- **Integration role:** Core compatibility bridge for SteamVR action, skeletal, haptics, and binding UI operations for apps targeting `IVRInput_007`.
- **Risks/study notes:** `unActionDataSize`/`unOriginInfoSize` are effectively reduced to `0` or `sizeof(local)` (caller-provided exact size is not passed through), so strict size-negotiation behavior depends on generator assumptions; verify alongside `unix_private.h` definitions and adjacent interface-version files.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_010.cpp`
- **Purpose:** Same thunk pattern for `IVRInput` v010 with expanded API surface versus v007.
- **Important symbols/config:** Adds `GetDominantHand`, `SetDominantHand`, `GetComponentStateForBinding`, `GetBindingVariant`; keeps `wow64_*` mirrors and manifest path conversion logic.
- **Data/ABI handling:** Same in/out-copy strategy for action/pose/skeletal/origin structs; direct pass-through for primitive and pointer arguments.
- **Dependencies:** Same shared generator/runtime dependencies (`unix_private.h`, `u_IVRInput_IVRInput_010`, conversion helpers).
- **Integration role:** Supports newer SteamVR input features required by titles/runtime expecting `IVRInput_010` semantics.
- **Risks/study notes:** Version drift is managed by separate file/interface type rather than runtime branching; correctness depends on per-version struct aliases and exact method ordering in generated bindings.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_011.cpp`
- **Purpose:** Thunk layer for `IVRInput` v011, extending v010-style bridge.
- **Important symbols/config:** New calls include `GetEyeTrackingDataRelativeToNow` and `GetEyeTrackingDataForNextFrame`; retains dominant-hand, component-state, and binding-variant methods.
- **Data/ABI handling:** Eye-tracking calls pass buffers/sizes directly; existing action/skeletal/origin flows still use temporary `u_*` structs where needed.
- **Dependencies:** `u_IVRInput_IVRInput_011` plus shared ABI/type machinery from `unix_private.h`.
- **Integration role:** Enables newer XR input capabilities (notably eye-tracking query paths) for clients bound to interface version 011.
- **Risks/study notes:** Eye-tracking structures are not locally rewrapped here, so ABI safety relies on param struct/type definitions being already layout-compatible; this is a key validation point when upgrading headers/generator inputs.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRMailbox_IVRMailbox_001.cpp`
- **Purpose:** Minimal thunk file for undocumented mailbox interface methods.
- **Important symbols/config:** Only `undoc1`, `undoc2`, `undoc4` wrappers (and WOW64 variants) are present.
- **Dependencies:** `u_IVRMailbox_IVRMailbox_001` method table and opaque param structs from `unix_private.h`.
- **Integration role:** Provides binary compatibility for mailbox-related entrypoints even without semantic naming/documentation.
- **Risks/study notes:** Low readability and high reverse-engineering burden due to opaque method names/arguments; behavior must be inferred from call sites, traces, or upstream interface dumps.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRNotifications_IVRNotifications_001.cpp`
- **Purpose:** Thunks for notifications interface v001.
- **Important symbols/config:** Methods: `GetErrorString`, `CreateNotification`, `DismissNotification`; `CreateNotification` uses local `u_NotificationBitmap` for optional image argument.
- **Dependencies:** `u_IVRNotifications_IVRNotifications_001` and associated notification enums/types from shared headers.
- **Integration role:** Bridges app-originated VR notification creation/removal and error string retrieval.
- **Risks/study notes:** Interface naming and method set differ from later versions; migration across notification versions should map both naming and type changes, not just function count.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRNotifications_IVRNotifications_002.cpp`
- **Purpose:** Notifications v002 thunk with updated API naming/types.
- **Important symbols/config:** `CreateNotification` + `RemoveNotification` (no `GetErrorString` here); uses `u_NotificationBitmap_t` and parameters `type/style/pchText`.
- **Dependencies:** `u_IVRNotifications_IVRNotifications_002` and version-specific param/type declarations.
- **Integration role:** Supports apps/runtime bound to the newer notification contract.
- **Risks/study notes:** Semantic rename `DismissNotification` -> `RemoveNotification` and bitmap type rename indicate non-trivial API evolution; cross-version adapters must avoid mixing structs.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlayView_IVROverlayView_003.cpp`
- **Purpose:** Thunk bridge for overlay-view specific operations (separate from main overlay interface).
- **Important symbols/config:** `AcquireOverlayView`, `ReleaseOverlayView`, `PostOverlayEvent`, `IsViewingPermitted`; in/out copying for `u_VRNativeDevice_t` and `u_VROverlayView_t`.
- **Dependencies:** Overlay-view types and event layout alias `u_VREvent_t_223` from shared private headers.
- **Integration role:** Connects clients to render/view lifecycle of overlays, including posting overlay-scoped events.
- **Risks/study notes:** `PostOverlayEvent` is forwarded without output copyback for event struct (input-only assumption); verify expected mutability in upstream API when debugging event anomalies.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_001.cpp`
- **Purpose:** Large thunk surface for early `IVROverlay` API version 001.
- **Important symbols/config:** Overlay lifecycle, transform, visibility, input, raw/file texture upload, and “system overlay” scene process methods; `SetOverlayFromFile` does DOS→Unix path conversion.
- **Data/ABI handling:** Event polling uses versioned layout `u_VREvent_t_092`; many methods are pure pass-through, with `_ret` populated from Unix-side call.
- **Dependencies:** `u_IVROverlay_IVROverlay_001`, overlay enums/structs, conversion helpers in `unix_private.h`.
- **Integration role:** Fundamental compatibility layer for legacy overlay-capable titles using early OpenVR overlay API.
- **Risks/study notes:** Interface includes legacy visibility enum APIs and lacks some later convenience/dashboard/image-query methods; version mismatch can manifest as missing method symbols rather than runtime errors.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_002.cpp`
- **Purpose:** Updated overlay thunk for interface v002.
- **Important symbols/config:** Adds `Set/GetOverlayColor`, `ClearOverlayTexture`, dashboard APIs (`CreateDashboardOverlay`, visibility/active/scene process), retains path conversion in `SetOverlayFromFile`.
- **Data/ABI handling:** Polling now uses `u_VREvent_t_093`, showing version-specific event layout changes.
- **Dependencies:** `u_IVROverlay_IVROverlay_002` and v002 param/type set.
- **Integration role:** Bridges broader dashboard-era overlay feature set for clients targeting v002.
- **Risks/study notes:** Similar function names across versions can hide subtle ABI differences (notably event struct revisions); debugging should always confirm interface version negotiated by caller.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_003.cpp`
- **Purpose:** Overlay thunk for v003 with additional metadata/image/dashboard controls.
- **Important symbols/config:** Adds `GetOverlayKey`, `GetOverlayName`, `GetOverlayImageData`, and `ShowDashboard`; retains v002-era color/dashboard APIs.
- **Data/ABI handling:** Event polling uses `u_VREvent_t_097`, again signaling struct evolution; file path conversion retained for `SetOverlayFromFile`.
- **Dependencies:** `u_IVROverlay_IVROverlay_003` and corresponding v003 structs/enums in `unix_private.h`.
- **Integration role:** Supports newer overlay consumer expectations, including dashboard activation and overlay introspection.
- **Risks/study notes:** Auto-generated wrappers are mechanically consistent, so most breakage risk sits in upstream interface definitions/generator inputs; validating generated param structs against OpenVR headers is the highest-value audit path.

