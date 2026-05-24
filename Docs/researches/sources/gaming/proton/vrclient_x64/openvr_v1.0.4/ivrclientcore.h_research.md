# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.4/ivrclientcore.h

Source group: `group-018263-70aa027b4abb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.4/ivrclientcore.h`

**Purpose**
- Defines `vr::IVRClientCore`, the minimal bootstrap/control interface exposed by `vrclient.dll`.
- Acts as the lowest-level entry point for init/shutdown, interface discovery, and init-error introspection.

**Important symbols/configuration**
- `IVRClientCore::Init(EVRApplicationType)`: starts VR client runtime for a given app mode.
- `Cleanup()`: teardown before DLL unload.
- `IsInterfaceVersionValid(const char*)` and `GetGenericInterface(...)`: version-gated interface lookup mechanism.
- `BIsHmdPresent()`: lightweight hardware-presence probe usable outside init lifecycle.
- `GetEnglishStringForHmdError(...)` / `GetIDForVRInitError(...)`: runtime-side error text/symbol mapping.
- `IVRClientCore_Version = "IVRClientCore_002"`: ABI contract string.

**Dependencies**
- Directly depends on `openvr.h` types (`EVRInitError`, `EVRApplicationType`).
- Implicitly depends on runtime-provided interface version strings matching this header snapshot.

**Integration role**
- In a Proton/OpenVR stack, this is the gateway used to dynamically bind higher-level interfaces (`IVRSystem`, `IVRCompositor`, etc.) through generic interface fetch.

**Risks**
- Version-string mismatch (`..._002` vs runtime) causes interface acquisition failure.
- Calling lifecycle methods out of order can leave stale pointers/state in consumer code.
- Error-string APIs can differ across runtime versions; symbol IDs are safer for localization/logic.

**Study notes**
- Treat this file as ABI bootstrap metadata, not feature surface.
- Trace callers of `GetGenericInterface` to understand real runtime capability use.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.4/openvr.h`

**Purpose**
- Monolithic OpenVR SDK header (v1.0.4-era) defining core data types, enums, interface classes, version constants, and inline loader/context helpers.
- Serves as both ABI contract and convenience access layer for runtime interfaces.

**Important symbols/configuration**
- ABI/platform config:
- `_OPENVR_API` include guard, `<stdint.h>`.
- Packing rules: `#pragma pack(push,4)` on Linux/macOS, `push,8` elsewhere; critical for binary compatibility.
- Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core lifecycle/API entry points:
- `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- `COpenVRContext`: lazy interface cache + token-based invalidation (`CheckClear`).
- High-value interface version anchors:
- `IVRSystem_Version = "IVRSystem_014"`
- `IVRCompositor_Version = "IVRCompositor_018"`
- `IVROverlay_Version = "IVROverlay_013"`
- `IVRApplications_Version = "IVRApplications_006"`
- `IVRSettings_Version = "IVRSettings_002"`
- `IVRRenderModels_Version = "IVRRenderModels_005"`
- `IVRTrackedCamera_Version = "IVRTrackedCamera_003"`
- Foundational enums/structs:
- Device/pose/property/event model (`TrackedDevicePose_t`, `ETrackedDeviceProperty`, `EVREventType`, `VREvent_t`).
- Graphics submission model (`Texture_t`, `VRTextureBounds_t`, `EVRSubmitFlags`, `VulkanData_t`).
- Error domains (`EVRInitError`, `EVRCompositorError`, overlay/app/settings/camera/screenshot errors).

**Dependencies**
- Standard integer types and forward-declared Vulkan handles (`VkDevice_T`, etc.).
- Dynamic runtime (`vrclient.dll`/OpenVR runtime) expected to implement declared interface versions.
- Internal generated-tooling assumptions (comments note manual sync requirements for interop generators).

**Integration role**
- Central contract for any Proton-side or compatibility-layer VR binding: determines memory layout, symbol names, interface negotiation, and feature availability.
- Inline `VRSystem()/VRCompositor()/...` helpers route all subsystem access through one cached context.

**Risks**
- ABI fragility: wrong packing/alignment or compiler settings breaks structs/unions across process boundaries.
- Interface-version drift: hardcoded version strings may fail on newer/older runtime.
- Stale cached pointers if token invalidation is bypassed/misused after re-init.
- Event/data union maintenance risk (`VREvent_Data_t`, overlay mask union) if external bindings are not updated in lockstep.
- Large enum/property space invites silent misuse (wrong property type, wrong tracked device class).

**Study notes**
- Study in layers: `vrtypes` → lifecycle/init → `IVRSystem`/pose/events → compositor submit loop → overlays/apps/settings.
- For reverse engineering or compatibility work, prioritize:
- struct packing correctness,
- version-string negotiation paths,
- `COpenVRContext` invalidation behavior,
- submit/event/property call patterns and associated error enums.

