# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.12/ivrclientcore.h

Source group: `group-018254-1f5d6ace41b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.12/ivrclientcore.h`

**Purpose**
- Defines the minimal core vtable (`vr::IVRClientCore`) for loading and controlling `vrclient.dll` lifecycle and interface lookup.

**Important symbols/configuration**
- `IVRClientCore::Init(EVRApplicationType, const char*)` and `Cleanup()` define startup/shutdown contract.
- `GetGenericInterface(...)` and `IsInterfaceVersionValid(...)` are the dynamic interface/version gatekeepers.
- `BIsHmdPresent()` is explicitly callable outside init/shutdown.
- Error introspection helpers: `GetEnglishStringForHmdError`, `GetIDForVRInitError`.
- ABI identifier: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h` for shared types (`EVRInitError`, `EVRApplicationType`) and namespace consistency.

**Integration role**
- Serves as the bootstrap surface that higher-level OpenVR interface fetches depend on.
- In a Proton/compat stack, this is a key boundary between app-facing OpenVR calls and runtime-provided interface objects.

**Risks**
- Version mismatch (`_003` vs runtime export) breaks interface retrieval.
- Interface pointers returned by `GetGenericInterface` are only valid for current initialized runtime lifetime.
- Incorrect init/cleanup ordering can leave stale pointers or runtime state.

**Study notes**
- Treat this file as the loader/dispatcher contract; all rich functionality lives behind interfaces resolved through `GetGenericInterface`.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.12/openvr.h`

**Purpose**
- Monolithic, generated OpenVR SDK header (v1.0.12) defining API/ABI types, enums, interface classes, version strings, and inline init/context helpers.

**Important symbols/configuration**
- ABI/layout controls:
- `#pragma pack(push, 8)` globally with Linux/macOS compatibility re-packing (`pack(4)`) for specific structs (`VREvent_t`, `VRControllerState001_t`, render-model structs).
- Export/calling macros: `VR_INTERFACE`, `VR_CALLTYPE` (platform-dependent).
- Core init/runtime functions:
- `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Subsystem interfaces (version-pinned):
- `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, etc.
- Key enums/constants:
- `EVRInitError`, `EVRApplicationType`, `ETrackedDeviceProperty`, `EVREventType`, `EVRCompositorError`, texture/submit/color-space enums, many `k_pch_*` settings keys.
- Context cache:
- `COpenVRContext` lazily fetches interfaces and invalidates cached pointers via `VR_GetInitToken`.

**Dependencies**
- Standard types via `<stdint.h>`.
- Forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) avoid hard dependency on those SDK headers.
- No concrete implementation here; relies on runtime-exported symbols from OpenVR/vrclient shared libraries.

**Integration role**
- Acts as the canonical API contract between applications and SteamVR/OpenVR runtime.
- In Proton-related code, this header defines the exact ABI and interface version strings wrappers/shims must match.
- Provides both low-level C exports and C++ convenience accessors (`VRSystem()`, `VRCompositor()`, etc.).

**Risks**
- ABI fragility from struct packing/calling convention mismatches, especially cross-platform.
- Large enum/property surface includes deprecated and vendor-specific ranges; misuse can produce silent fallbacks or generic errors.
- Many interfaces return pointers/handles with runtime-scoped lifetimes; use-after-shutdown risk is high.
- Context singleton/cache has no visible synchronization; concurrent init/shutdown/use may be unsafe unless externally serialized.
- Generated file warning means manual edits are brittle and likely to be overwritten.

**Study notes**
- For research/navigation, split by subsystem:
- Runtime bootstrap (`VR_Init*`, `COpenVRContext`).
- Pose/tracking/input (`IVRSystem`, event structs/enums).
- Rendering/composition (`IVRCompositor`, texture structs/flags).
- UI and app lifecycle (`IVROverlay`, `IVRApplications`, settings keys).
- Start compatibility checks from interface version constants (e.g., `IVRSystem_019`, `IVRCompositor_022`) and packing-sensitive structs.

