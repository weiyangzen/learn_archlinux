# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.11/ivrclientcore.h

Source group: `group-018253-0769d0db27e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.11/ivrclientcore.h`

**Purpose**
- Defines `vr::IVRClientCore`, the minimal root interface exposed by `vrclient.dll` for initialization, interface discovery, and shutdown.
- Acts as the bootstrap contract before obtaining specific interfaces like `IVRSystem`, `IVRCompositor`, etc.

**Important symbols / configuration**
- `class IVRClientCore` methods:
- `Init(EVRApplicationType, const char*)` sets application mode and starts client/runtime interaction.
- `Cleanup()` tears down vrclient state for unload safety.
- `IsInterfaceVersionValid(const char*)` checks ABI/version compatibility.
- `GetGenericInterface(const char*, EVRInitError*)` returns typed interface pointers by version string.
- `BIsHmdPresent()` supports lightweight hardware presence checks outside full init.
- `GetEnglishStringForHmdError()` and `GetIDForVRInitError()` map `EVRInitError` to diagnostics.
- Interface version pin: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h` and relies on types defined there: `EVRInitError`, `EVRApplicationType`, namespace `vr`.

**Integration role**
- This is the entry contract that higher-level wrappers use to safely negotiate interface versions before calling feature APIs.
- In a Proton context, it is part of ABI compatibility glue between app code and SteamVR/OpenVR runtime binaries.

**Risks**
- Hard-coded version string (`_003`) can fail against newer/older runtimes.
- Misordered lifecycle (`Init`/`Cleanup`) can leave stale pointers and runtime state.
- Error handling must use returned `EVRInitError`; null/invalid interface pointers are expected failure modes.

**Study notes**
- Trace all call sites of `GetGenericInterface` and verify version strings match expected SDK snapshot.
- Confirm code paths that call `BIsHmdPresent()` do not assume runtime is fully initialized.


## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.11/openvr.h`

**Purpose**
- Monolithic, generated OpenVR SDK header (`v1.0.11`) defining ABI, enums, structs, interface classes, exported entry points, and inline loader/context helpers.
- Provides the full client-side contract for VR system, compositor, overlays, apps, settings, chaperone, render models, tracked camera, screenshots, resources, and driver manager.

**Important symbols / configuration**
- ABI and platform macros:
- `#pragma pack(push, 8)` baseline; Linux/macOS compatibility repacking to 4 bytes for legacy structs/events.
- `VR_INTERFACE` export/import visibility, `VR_CALLTYPE` calling convention.
- Core runtime entry points:
- `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Caching/context:
- `COpenVRContext` lazily caches interface pointers and invalidates via `VR_GetInitToken()`.
- Key interfaces and pinned versions include:
- `IVRSystem_017`, `IVRCompositor_022`, `IVROverlay_017`, `IVRApplications_006`, `IVRSettings_002`, `IVRChaperone_003`, `IVRChaperoneSetup_005`, `IVRRenderModels_005`, `IVRTrackedCamera_003`, etc.
- Large enum/config surface:
- Device properties (`ETrackedDeviceProperty`), events (`EVREventType`), init errors (`EVRInitError`), compositor/overlay/render-model/screenshot error domains.
- Runtime settings keys (string constants) for sections like `steamvr`, `driver_lighthouse`, `driver_null`, `camera`, `audio`, `power`, `dashboard`.

**Dependencies**
- Standard integer types via `<stdint.h>`.
- Forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) avoid hard dependency headers.
- Consumed by client code that dynamically binds to `vrclient` exports at runtime.

**Integration role**
- Central compatibility boundary between applications and SteamVR runtime.
- Enables dynamic interface negotiation by version string rather than static linking to a fixed C++ class layout.
- In Proton/research context, this file is the authoritative SDK snapshot that downstream wrappers/translators must match exactly for ABI safety.

**Risks**
- ABI fragility from packing/calling convention mismatches, especially cross-platform.
- Interface version skew (`*_Version` strings) causes runtime failures even if symbols compile.
- Generated-file warning means manual edits are unsafe and non-portable.
- Very large API surface increases risk of partial/incorrect emulation when integrating with translation layers.
- Some comments mark deprecated or special-case behavior; assuming uniform semantics across runtimes can break.

**Study notes**
- Prioritize understanding lifecycle path: `VR_Init` -> `VR_IsInterfaceVersionValid` -> `VR_GetGenericInterface` -> cached `COpenVRContext` accessors -> `VR_Shutdown`.
- Map which interfaces your code actually uses; do not treat the entire header as required implementation scope.
- For debugging runtime issues, correlate returned error enums and version strings before inspecting feature-level logic.
- Treat settings keys and event enums as wire contracts; avoid renaming/retyping in wrappers.

