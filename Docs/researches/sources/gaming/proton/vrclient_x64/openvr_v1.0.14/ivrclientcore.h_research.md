# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.14/ivrclientcore.h

Source group: `group-018256-0e0f78c8bf11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.14/ivrclientcore.h`

**Purpose**
- Defines the minimal client-core ABI (`vr::IVRClientCore`) used to bootstrap and tear down OpenVR access from `vrclient.dll`.
- Acts as a narrow control plane: init/cleanup, interface discovery, runtime capability/error-string queries.

**Important symbols / configuration**
- `class IVRClientCore` with pure virtual lifecycle and lookup methods:
- `Init(EVRApplicationType, const char*)`, `Cleanup()`
- `IsInterfaceVersionValid(const char*)`
- `GetGenericInterface(const char*, EVRInitError*)`
- `BIsHmdPresent()`
- `GetEnglishStringForHmdError(EVRInitError)`, `GetIDForVRInitError(EVRInitError)`
- Interface version gate: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h` for shared enums/types (`EVRInitError`, `EVRApplicationType`).
- No concrete implementation here; runtime must provide vtable-compatible object.

**Integration role**
- First handshake surface between loader/client code and runtime.
- Enables late-bound retrieval of all other interfaces by version string, which is central to cross-version compatibility.

**Risks**
- ABI fragility: interface version mismatch or changed vtable order breaks calls.
- Calling `GetGenericInterface`/other methods before successful `Init` can produce undefined behavior depending on runtime.
- `Cleanup` invalidates pointers obtained from this runtime path.

**Study notes**
- Treat this file as bootstrap contract only; most behavior is defined in interfaces fetched via `GetGenericInterface`.
- Version string checks are mandatory in compatibility layers (like Proton) before casting interface pointers.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.14/openvr.h`

**Purpose**
- Monolithic generated OpenVR SDK header exposing types, enums, constants, interface classes, and inline loader helpers.
- Serves as the primary ABI/API contract between applications and SteamVR/OpenVR runtime.

**Important symbols / configuration**
- Core math/data structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors/quaternions/colors, `TrackedDevicePose_t`, `Texture_t`.
- Large enum sets define protocol semantics:
- Device/input/event/property spaces (`ETrackedDeviceProperty`, `EVREventType`, `EVRButtonId`, `ETrackedPropertyError`).
- Runtime/lifecycle errors (`EVRInitError`), overlay/compositor/render-model/camera/screenshot errors.
- Interface classes with versioned string constants:
- `IVRSystem_Version`, `IVRCompositor_Version`, `IVROverlay_Version`, `IVRRenderModels_Version`, etc.
- Platform/ABI config:
- `#pragma pack(push,8)` baseline plus Linux/macOS compatibility `pack(4)` for specific legacy structs.
- `VR_INTERFACE` export/import macro, `VR_CALLTYPE`.
- High-level loader/wrapper utilities:
- `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`.
- `COpenVRContext` caches typed interfaces and invalidates cache via `VR_GetInitToken()`.

**Dependencies**
- Standard integer types (`<stdint.h>`).
- Forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) avoid hard include coupling.
- External runtime symbols (`VR_InitInternal2`, `VR_ShutdownInternal`, `VR_GetGenericInterface`, etc.) must be provided by linked/shared OpenVR runtime.

**Integration role**
- Defines all boundaries Proton-side code must honor when talking to native/OpenVR runtime.
- Centralizes cross-module contracts: tracking, compositor submit path, overlays, app lifecycle, settings, chaperone, render models, tracked camera, screenshots, resource/driver management.
- Version-string based dispatch allows runtime upgrades while keeping source compatibility when versions are checked correctly.

**Risks**
- ABI/packing sensitivity is high; wrong compiler packing/calling convention causes silent memory corruption.
- Event/data unions (`VREvent_Data_t`) and comments explicitly warn interop bindings must be updated manually.
- Interface version drift is common; hard-coded version strings can fail on older/newer runtimes.
- Many APIs return buffer sizes + require caller-managed buffers; easy source of truncation and error-path bugs.
- Threading expectations are implicit in several compositor/submit timing APIs; misuse can create frame pacing or synchronization faults.

**Study notes**
- Prioritize learning by subsystem: `IVRSystem` (tracking/properties/events) -> `IVRCompositor` (frame loop) -> `IVROverlay`.
- Track all `*_Version` constants and map which ones Proton code requests at runtime.
- Pay attention to comments that encode behavioral contracts not visible in signatures (timing, ownership, lifecycle).
- For portability analysis, focus on `#if defined(__linux__) || defined(__APPLE__)` packing exceptions and graphics-backend-specific texture structs.

