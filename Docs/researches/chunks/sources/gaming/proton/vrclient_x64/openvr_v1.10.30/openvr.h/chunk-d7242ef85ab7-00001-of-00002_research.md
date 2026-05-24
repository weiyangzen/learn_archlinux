## `sources/gaming/proton/vrclient_x64/openvr_v1.10.30/openvr.h` (chunk 1/2, bytes 0-262144)

### Purpose
- Monolithic, generated OpenVR SDK header defining core ABI for SteamVR runtime/client interaction.
- Combines base math/types, enums, error codes, settings keys, and many interface vtables (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).
- Exposes both low-level C exports (`VR_INTERFACE` functions) and C++ convenience wrappers (`COpenVRContext`).

### Important Symbols / Configuration
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1.10.30`.
- ABI/packing controls:
  - Global `#pragma pack(push, 8)` with Linux/macOS compatibility re-pack blocks (`pack(4)`) for legacy struct layout.
  - Platform linkage/calling macros: `VR_INTERFACE`, `VR_CALLTYPE`.
- Core type families:
  - Math/pose: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`.
  - Texture submission: `Texture_t`, `VRTextureWithPose_t`, `VRVulkanTextureData_t`, `D3D12TextureData_t`.
  - Events: `EVREventType`, `VREvent_t`, `VREvent_Data_t` union.
- Large enum/config surfaces:
  - Device properties (`ETrackedDeviceProperty`) and errors (`ETrackedPropertyError`).
  - Init/compositor/input/overlay/camera/screenshot errors.
  - Extensive settings key constants (`k_pch_SteamVR_*`, `k_pch_*_Section`, etc.).
- Interface version pins (critical for `VR_GetGenericInterface`), e.g.:
  - `IVRSystem_021`, `IVRCompositor_026`, `IVROverlay_024`, `IVRInput_010`.

### Dependencies
- Minimal hard includes: `<stdint.h>`, later `<string>`.
- Forward declarations to avoid heavy graphics headers:
  - Vulkan: `VkDevice_T`, `VkPhysicalDevice_T`, `VkInstance_T`, `VkQueue_T`.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- Runtime dependency on SteamVR/OpenVR loader via exported C API (`VR_Init`, `VR_GetGenericInterface`, etc.).

### Integration Role
- Acts as the single contract boundary between apps/drivers/tools and SteamVR runtime.
- Enables:
  - Runtime startup/shutdown and interface acquisition.
  - Rendering handoff and frame timing through compositor.
  - Device/pose/property polling.
  - Input action system and skeletal data.
  - Overlay/dashboard/notifications/chaperone/camera/screenshot subsystems.
- `COpenVRContext` caches interface pointers and invalidates via init token (`VR_GetInitToken`) for lifecycle safety.

### Risks / Gotchas
- ABI fragility:
  - Struct packing must match platform expectations exactly; comments warn about legacy Linux/macOS mis-pack compatibility.
- Version coupling:
  - Hardcoded interface version strings must match runtime; mismatches fail at `VR_GetGenericInterface`.
- Deprecated paths mixed with modern APIs:
  - Legacy controller APIs coexist with `IVRInput`; easy to use outdated methods accidentally.
- Manual sync points:
  - Compositor submit/timing modes and graphics-API-specific requirements can introduce subtle frame pacing bugs.
- Generated file:
  - “Do not modify directly”; local edits are non-source-of-truth.
- Chunk truncation:
  - Ends mid-function (`COpenVRContext::Clear()`), so full tail definitions and any later interfaces/macros are not visible in this chunk.

### Study Notes
- First-pass mental model:
  1. Startup + interface retrieval (`VR_Init`, `VR_GetGenericInterface`).
  2. Render loop contract (`WaitGetPoses` → render → `Submit`).
  3. Event/property model (`PollNextEvent`, tracked device properties).
  4. Input migration path (`IVRInput` vs legacy controller APIs).
- For implementation work, treat interface version constants and packed structs as “do-not-alter ABI anchors.”
- Cross-check the second chunk before drawing conclusions about final inline helpers, shutdown wiring, and any remaining interfaces.
