# Research: sources/gaming/proton/vrclient_x64/openvr_0.9.0/openvr.h

Source group: `group-018228-8862fc613b96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/vrclient_x64/openvr_0.9.0/openvr.h`

**Purpose**
- Generated C++ API header for OpenVR 0.9.0, defining core VR data types, enums, interface vtables, and exported loader functions (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`).
- Acts as ABI contract between applications/runtime glue and the VR client runtime.

**Important symbols / configuration**
- Packing/ABI controls: platform-dependent `#pragma pack(push, 4|8)` blocks repeated around struct-heavy sections.
- Core math/tracking structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions, `TrackedDevicePose_t`.
- Device/event/property model:
  - Device identity/types: `TrackedDeviceIndex_t`, `TrackedDeviceClass`, `TrackedDeviceProperty`, `TrackedPropertyError`.
  - Events: `EVREventType`, `VREvent_t`, `VREvent_Data_t`.
  - Controller input: `EVRButtonId`, `VRControllerState_t`, `EVRControllerAxisType`.
- Interface contracts (pure virtual):
  - `IVRSystem` (`IVRSystem_Version = "IVRSystem_003"`)
  - `IVRChaperone` (`"IVRChaperone_002"`)
  - `IVRCompositor` (`"IVRCompositor_005"`)
- Export/call macros: `VR_INTERFACE`, `VR_CALLTYPE`; platform-specific import/export visibility and calling convention.
- Clang-only annotation macros (`VR_OUT_*`, `VR_ARRAY_COUNT`, etc.) for interop metadata.

**Dependencies**
- Direct: `<stdint.h>`.
- Implicit: runtime implementation providing concrete interface objects and honoring version strings via `VR_GetGenericInterface`.

**Integration role in repo**
- In `proton/vrclient_x64/...`, this header is the interface boundary for a 64-bit vrclient/OpenVR compatibility layer.
- Consumers compile against these exact structs/enums/vtable signatures; runtime side must match binary layout and interface version strings exactly.

**Risks**
- ABI fragility:
  - Struct packing/alignment mismatches across compilers/platforms can corrupt calls/data.
  - Version-string mismatch (`IVRSystem_003`, etc.) can cause interface fetch failures.
- Lifetime/ownership pitfalls:
  - `LoadRenderModel`/`FreeRenderModel` and interface pointer validity tied to `VR_Shutdown`.
- API age risk:
  - Header is fixed to OpenVR 0.9.0; newer runtimes/features may diverge.

**Study notes**
- Verify all local wrappers/shims use identical packing and calling conventions.
- Check implementation paths for `VR_GetGenericInterface` dispatch and version negotiation failure handling.
- Audit call sites for:
  - Correct buffer sizing on string/property APIs.
  - Correct tracked-device array bounds (`k_unMaxTrackedDeviceCount`).
  - Proper render model resource release.

