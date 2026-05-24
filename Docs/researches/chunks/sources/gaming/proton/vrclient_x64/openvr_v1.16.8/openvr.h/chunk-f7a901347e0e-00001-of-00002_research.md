## `openvr.h` (chunk `f7a901347e0e-00001-of-00002`) — partial source analysis

### Purpose
Defines the OpenVR C++ API surface for SteamVR 1.16.8: core math/pose types, error/status enums, event payloads, texture interop structs, and major interface classes (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, etc.).  
This chunk is the contract layer (ABI + method signatures), not implementation.

### Important symbols and configuration
- **Versioning**
  - `k_nSteamVRVersionMajor/Minor/Build = 1.16.8`
  - Per-interface version strings (e.g., `IVRSystem_022`, `IVRCompositor_027`, `IVRInput_010`) are critical for `VR_GetGenericInterface`.
- **ABI / packing controls**
  - Global `#pragma pack(push, 8)` for many structs.
  - Linux/macOS compatibility exceptions with `#pragma pack(push, 4)` for legacy mis-packed structs (`VREvent_t`, controller/render-model structs).
- **Platform export/call macros**
  - `VR_INTERFACE`, `VR_CALLTYPE`, `_WIN32`/GCC visibility logic determine linkage/calling convention.
- **Runtime/bootstrap API**
  - `VR_Init`, `VR_Shutdown`, `VR_IsHmdPresent`, `VR_GetGenericInterface`, token-based cache invalidation via `VR_GetInitToken`.
- **High-volume enum namespaces**
  - Device/property/event/error taxonomies: `ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, compositor/input/overlay/camera/render-model errors, etc.
- **Settings key registry**
  - Large set of `k_pch_*` constants (SteamVR, drivers, camera, audio, power, dashboard, input). These are effectively stable config schema keys.
- **Context helper**
  - `COpenVRContext` lazily caches interface pointers and refreshes on init-token changes (chunk ends mid-definition).

### Dependencies
- Minimal hard includes: `<stdint.h>`, later `<string>`.
- Graphics APIs are forward-declared only:
  - Vulkan: `VkDevice_T`, `VkInstance_T`, etc.
  - D3D12: `ID3D12Resource`, `ID3D12CommandQueue`.
- API boundary is mostly opaque handles + POD structs, reducing compile-time coupling to graphics headers.

### Integration role
- Primary integration point for:
  - **Applications** (scene, overlay, utility, OpenXR bridge types),
  - **Drivers/runtime** interaction via properties/events,
  - **Rendering pipelines** (DX/OpenGL/Vulkan texture submission),
  - **Input/action system** (manifest + action handles + skeletal/haptics),
  - **Compositor/overlay/chaperone/camera subsystems**.
- Serves as the single authoritative ABI contract between client binaries and SteamVR runtime.

### Risks and sharp edges
- **ABI fragility**: packing, struct size, field order, and calling conventions must match exactly across platforms.
- **Version mismatch risk**: interface version strings are strict; wrong version causes runtime failures.
- **Legacy/deprecated paths**: many methods/enums are deprecated but still present; mixing legacy controller APIs with action-based input can cause confusion.
- **Event/enum breadth**: very large enums increase maintenance risk and error-handling gaps if switch statements are incomplete.
- **Interop notes embedded in comments**: some structs require manual sync with generator scripts (`openvr_interop.cs.py`, `openvr_api_flat.h.py`).

### Study notes
- Read this header as an **ABI spec**, not idiomatic modern C++ API.
- For practical use, focus first on:
  1. `IVRSystem` + pose/property/event loops,
  2. `IVRCompositor::WaitGetPoses/Submit`,
  3. `IVRInput` action flow (`SetActionManifestPath` → handles → `UpdateActionState`),
  4. overlay lifecycle (`IVROverlay`).
- Treat all `*_Version` strings and struct packing directives as mandatory compatibility anchors.
- Chunk is incomplete (ends in `COpenVRContext` member list), so final helper class details and possible trailing APIs are in chunk 2.
