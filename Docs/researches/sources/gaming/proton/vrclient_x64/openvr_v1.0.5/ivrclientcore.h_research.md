# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.5/ivrclientcore.h

Source group: `group-018264-12f02a3c73c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.5/ivrclientcore.h`

**Purpose**
- Defines the minimal core client interface (`vr::IVRClientCore`) used to bootstrap and manage `vrclient.dll` access.
- Acts as the root lifecycle and interface-discovery contract before using specific subsystem interfaces.

**Important symbols / configuration**
- `class IVRClientCore` methods:
  - `Init(EVRApplicationType)` and `Cleanup()` manage runtime lifecycle.
  - `IsInterfaceVersionValid(const char*)` and `GetGenericInterface(const char*, EVRInitError*)` gate versioned interface acquisition.
  - `BIsHmdPresent()` allows lightweight pre-init presence checks.
  - `GetEnglishStringForHmdError` / `GetIDForVRInitError` expose runtime-side error strings/symbols.
- Version pin: `IVRClientCore_Version = "IVRClientCore_002"`.

**Dependencies**
- Includes `openvr.h` for shared enums/types (`EVRInitError`, `EVRApplicationType`).
- Depends on strict string-version matching across interfaces.

**Integration role**
- Entry-point abstraction for consumers that dynamically resolve OpenVR interfaces.
- Enables compatibility checks and graceful failure handling when runtime/API versions differ.

**Risks**
- Hardcoded interface version string can break initialization on runtime drift.
- `void*` returned by `GetGenericInterface` is type-unsafe; wrong cast/version leads to UB/crashes.
- Lifecycle misuse (`Init`/`Cleanup` mismatch) can leave stale handles or invalid pointers.

**Study notes**
- Treat this as the “root factory” contract; compare with downstream `VR_GetGenericInterface` flow in `openvr.h`.
- Track how callers propagate `EVRInitError` and whether they verify interface versions before casting.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.5/openvr.h`

**Purpose**
- Main generated OpenVR C++ API header for SDK/runtime interop (v1.0.5-era).
- Defines ABI-stable structs/enums, subsystem interfaces, exported C entry points, and helper context caching.

**Important symbols / configuration**
- ABI/packing controls:
  - `#pragma pack(push, 4)` on Linux/macOS, `push, 8` elsewhere.
  - Platform call/export macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core foundational types:
  - Math/pose/texture/event structs (`HmdMatrix34_t`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`, etc.).
  - Large enum surfaces for init/device/event/error domains (`EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, etc.).
- Interface version constants (examples):
  - `IVRSystem_Version = "IVRSystem_015"`
  - `IVRCompositor_Version = "IVRCompositor_019"`
  - `IVROverlay_Version = "IVROverlay_014"`
  - plus Applications/Settings/Chaperone/RenderModels/TrackedCamera/Screenshots/Resources.
- Entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`, etc.
- `COpenVRContext`:
  - Lazy-loads and caches typed interface pointers via `VR_GetGenericInterface`.
  - Invalidates cache when `VR_GetInitToken()` changes.

**Dependencies**
- Standard integer types (`<stdint.h>`).
- Forward-declared Vulkan handle types (`Vk*`) to avoid requiring Vulkan headers.
- Implicit runtime dependency on `vrclient`/SteamVR for actual implementations behind the interfaces.

**Integration role**
- Defines the full contract Proton-side code or shims must match when calling VR runtime.
- Serves as both compile-time API and runtime dynamic-binding schema via versioned interface strings.
- Provides central type compatibility for compositor, overlays, apps, settings, chaperone, render models, tracked camera, screenshots.

**Risks**
- ABI fragility:
  - Struct packing/alignment and union layout must match runtime exactly.
  - Comments explicitly warn some unions require parallel manual updates in interop generators.
- Version skew:
  - Interface version literals are strict; mismatch causes interface-not-found failures.
- Lifetime hazards:
  - Interface pointers become invalid after `VR_Shutdown`.
  - `COpenVRContext` cache assumes correct token invalidation behavior.
- API-surface complexity:
  - Very large enum/property spaces increase risk of unsupported paths across drivers/runtimes.
- Legacy age:
  - OpenVR 1.0.5 definitions may lack newer runtime capabilities or differ from modern OpenXR-oriented stacks.

**Study notes**
- For compatibility work, prioritize:
  - version-string mapping,
  - struct packing verification on target arch,
  - init/shutdown/token invalidation paths.
- Build an interface matrix (`name -> version -> acquisition site`) from `COpenVRContext`.
- Treat event/property enums as protocol constants; avoid renumbering or retyping any field.

