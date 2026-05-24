## `sources/gaming/proton/vrclient_x64/openvr_v1.23.7/openvr.h` (chunk 1/2, bytes 0-262144)

### Purpose
`openvr.h` is the generated C++ API contract for OpenVR/SteamVR (version **1.23.7** in this chunk).  
This section defines core math/types, runtime enums, error codes, config keys, and major interface vtables (system, compositor, overlays, input, etc.) used by both apps and drivers through ABI-stable interface version strings.

### Important symbols and configuration
- Version constants:
  - `k_nSteamVRVersionMajor/Minor/Build = 1/23/7`
- ABI/layout controls:
  - `#pragma pack(push, 8)` broadly, with Linux/macOS compatibility exceptions using `pack(4)` for specific legacy structs (`VREvent_t`, `VRControllerState001_t`, render model structs).
- Platform linkage/call macros:
  - `VR_INTERFACE`, `VR_CALLTYPE` vary by `_WIN32` vs GCC/Apple visibility.
- Rendering and texture interop:
  - `Texture_t`, `ETextureType`, `EColorSpace`, submit flags (`EVRSubmitFlags`)
  - Vulkan/D3D12 payload structs (`VRVulkanTextureData_t`, `D3D12TextureData_t`)
- Device/property model:
  - `TrackedDeviceIndex_t`, `ETrackedDeviceClass`, huge `ETrackedDeviceProperty` registry, `ETrackedPropertyError`
- Event system:
  - `EVREventType`, `VREvent_t`, tagged-union `VREvent_Data_t`
- Core interface version tags (examples in this chunk):
  - `IVRSystem_Version = "IVRSystem_022"`
  - `IVRCompositor_Version = "IVRCompositor_027"`
  - `IVROverlay_Version = "IVROverlay_026"`
  - `IVRInput_Version = "IVRInput_010"`
- Settings key namespace:
  - Many `k_pch_*` constants (sections/keys for SteamVR, lighthouse, camera, audio, power, dashboard, input, etc.).
- Loader/context layer:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_GetInitToken`
  - `COpenVRContext` lazy-caches interface pointers and invalidates cache when init token changes.

### Dependencies
- Standard headers:
  - `<stdint.h>`, `<string>`
- Graphics API forward declarations only (no heavy includes):
  - Vulkan opaque types (`Vk*`)
  - D3D12 opaque types (`ID3D12Resource`, `ID3D12CommandQueue`)
- External runtime dependency:
  - SteamVR/OpenVR runtime must supply matching interface versions at runtime.

### Integration role
- This header is the single integration boundary for:
  - VR app lifecycle/init
  - pose tracking and prediction
  - compositor submit/timing
  - overlays/dashboard/keyboard
  - input actions + skeletal data
  - tracked camera, screenshots, resources, driver manager, IO buffer, spatial anchors, debug hooks
- Consumers typically:
  - call `VR_Init`
  - fetch interfaces by version string (`VR_GetGenericInterface`)
  - use vtable APIs with strict struct-size/packing expectations.

### Risks and sharp edges
- ABI fragility:
  - Struct packing and `sizeof` expectations are critical; wrong compiler packing breaks IPC/interop.
- Version coupling:
  - Hardcoded interface strings (`IVR*_*`) can fail on mismatched runtime.
- Deprecated/legacy overlap:
  - Old controller APIs coexist with newer `IVRInput`; easy to mix paradigms incorrectly.
- Union/event maintenance:
  - Comments explicitly warn manual sync with generated bindings (`openvr_interop.cs.py`, `openvr_api_flat.h.py`).
- Large enum surfaces:
  - Property/event IDs are extensive; incorrect ID/type pairing returns runtime errors or silent defaults.
- This chunk is truncated mid-definition (`COpenVRContext::VRScreenshots()` line cut), so helper-context completion is in chunk 2.

### Study notes
- Best reading order:
  1. Core types (`public_vrtypes.h`, `vrtypes.h`)
  2. Init/load path (`VR_Init`, `VR_GetGenericInterface`, `COpenVRContext`)
  3. `IVRSystem` + `IVRCompositor`
  4. `IVRInput` and overlays
- When implementing bindings/tests:
  - validate packing on Linux/macOS specifically
  - assert interface-version availability at startup
  - always set `m_nSize` fields for timing structs and pass explicit struct sizes to APIs.
