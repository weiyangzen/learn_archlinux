### `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/openvr.h` (chunk `00001/00002`)

**Purpose**
- Generated OpenVR SDK header for SteamVR `2.2.3`; defines the ABI contract (types, enums, structs, interfaces, version strings) between VR apps/drivers and the runtime.
- This chunk is the foundational half: core math/types, device properties/events, compositor/input/overlay APIs, settings keys, and many subsystem interfaces.

**Important symbols and configuration**
- Versioning:
  - `k_nSteamVRVersionMajor/Minor/Build = 2.2.3`.
  - Interface version gates like `IVRSystem_Version = "IVRSystem_022"`, `IVRCompositor_028`, `IVROverlay_027`, etc.
- Coordinate/model conventions:
  - Right-handed space; `+Y` up, `+X` right, `-Z` forward; meters.
  - Core math structs: `HmdMatrix34_t`, `HmdMatrix44_t`, vectors, quaternions.
- Texture submission contract:
  - `Texture_t`, `ETextureType`, `EColorSpace`, `EVRSubmitFlags`, plus Vulkan/D3D12 texture payload structs.
- Property system:
  - `ETrackedDeviceProperty` numeric registry, `PropertyTypeTag_t`, `ETrackedPropertyError`.
- Event system:
  - `EVREventType`, `VREvent_t`, large `VREvent_Data_t` union, many event payload structs.
- ABI/packing controls:
  - `#pragma pack(push, 8)` generally, with Linux/macOS compatibility exceptions using `pack(4)` for specific legacy structs.
- Runtime settings schema:
  - Large set of key constants in sections (`steamvr`, `openxr`, `driver_*`, `camera`, `audio`, etc.) via `IVRSettings`.
- Major interfaces introduced in this chunk:
  - `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`, `IVRCompositor`, `IVRHeadsetView`, `IVRNotifications`, `IVROverlay`, `IVROverlayView`, `IVRRenderModels`, `IVRExtendedDisplay`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, `IVRInput`, `IVRIOBuffer`, partial `IVRSpatialAnchors`.

**Dependencies**
- Direct includes: `<stdint.h>`, later `<string>`.
- Forward-declared external GPU APIs to avoid hard includes:
  - Vulkan handles (`VkInstance_T`, `VkDevice_T`, etc.).
  - D3D12 interfaces (`ID3D12Resource`, `ID3D12CommandQueue`).
- Platform-specific import/export and calling conventions:
  - `VR_INTERFACE`, `VR_CALLTYPE`, `__declspec`/GCC visibility attributes.

**Integration role**
- Serves as the compile-time interoperability layer for Proton’s `vrclient_x64` compatibility path with SteamVR/OpenVR runtime.
- Numeric enums, struct layouts, and interface version strings are the critical compatibility surface for IPC/shared-memory/runtime calls.
- Comments indicate coupled generators (`openvr_interop.cs.py`, `openvr_api_flat.h.py`), implying downstream bindings rely on exact layout stability.

**Risks**
- ABI break risk from packing/alignment mismatches, especially Linux/macOS legacy `pack(4)` structs (`VREvent_t`, controller state, render model structs).
- Interface-version mismatch risk if runtime expects different `IVR*_*` version strings.
- High misuse risk from deprecated APIs still present (legacy controller APIs vs `IVRInput`).
- Texture submission errors from wrong `ETextureType`/flags/device pairing are explicitly called out by compositor error enums.
- Property/event numeric IDs are extensive and sparse; accidental remapping or assumptions can break compatibility.

**Study notes**
- Read this file as a protocol spec, not implementation.
- For behavior tracing, prioritize:
  - Frame loop path: `IVRCompositor::WaitGetPoses` → `Submit`.
  - Device metadata path: `IVRSystem` + `ETrackedDeviceProperty`.
  - Input migration path: legacy controller APIs vs `IVRInput`.
- This is a partial chunk ending mid-`IVRSpatialAnchors`; remaining declarations are in chunk `00002/00002`.
