# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.13/ivrclientcore.h

Source group: `group-018255-ba79f4e52363`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.13/ivrclientcore.h`

**Purpose**
- Defines `vr::IVRClientCore`, the minimal loader/lifecycle interface exposed by `vrclient.dll`.
- Acts as the bootstrap boundary before higher-level interfaces (`IVRSystem`, `IVRCompositor`, etc.) are fetched.

**Important symbols / configuration**
- `class IVRClientCore` methods:
  - `Init(EVRApplicationType, const char*)`, `Cleanup()`
  - `IsInterfaceVersionValid(const char*)`
  - `GetGenericInterface(const char*, EVRInitError*)`
  - `BIsHmdPresent()`
  - Error string/symbol helpers: `GetEnglishStringForHmdError`, `GetIDForVRInitError`
- Version pin: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h` for shared enums/types (`EVRInitError`, `EVRApplicationType`).
- Runtime dependency on `vrclient.dll` implementation matching the requested interface version.

**Integration role**
- Central indirection point: clients query all other OpenVR interfaces through `GetGenericInterface`.
- Supports compatibility checks (`IsInterfaceVersionValid`) and lightweight device presence checks without full init.

**Risks**
- ABI/version mismatch if hardcoded interface string differs from runtime.
- Incorrect init/cleanup ordering can leave stale interface pointers or leaked runtime state.

**Study notes**
- Treat this as the “root factory” API; compare with inline wrapper flow in `openvr.h` (`VR_Init` -> `VR_GetGenericInterface`).
- Track how `EVRInitError` values map to string/symbol functions for diagnostics.

---

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.13/openvr.h`

**Purpose**
- Monolithic OpenVR C++ API header (generated) containing core VR types, enums, interface contracts, exported C symbols, and inline context helpers.
- Defines both low-level ABI (struct packing, calling convention macros) and high-level runtime access patterns.

**Important symbols / configuration**
- ABI/platform macros:
  - `VR_INTERFACE`, `VR_CALLTYPE`, `#pragma pack(push, 8)` and Linux/macOS compatibility `pack(4)` blocks.
- Foundational types:
  - Math/data structs (`HmdMatrix34_t`, `HmdVector*`, `TrackedDevicePose_t`, `Texture_t`, `VREvent_t`).
- Major enums/constants:
  - Device/event/error taxonomies (`EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, `EVRCompositorError`, etc.).
  - Interface version strings (`IVRSystem_Version`, `IVRCompositor_Version`, etc.).
- Core interfaces (examples in this excerpt):
  - `IVRSystem`, `IVRApplications`, `IVRSettings`, `IVRChaperone`, `IVRChaperoneSetup`,
    `IVRCompositor`, `IVROverlay`, `IVRRenderModels`, `IVRTrackedCamera`,
    `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, `IVRExtendedDisplay`.
- Loader/wrapper API:
  - Exported functions (`VR_IsHmdPresent`, `VR_GetGenericInterface`, `VR_GetInitToken`, etc.).
  - Inline lifecycle/context (`VR_Init`, `VR_Shutdown`, `COpenVRContext`, cached accessors like `VRSystem()`).

**Dependencies**
- Standard: `<stdint.h>`.
- Forward declarations for graphics backends (Vulkan, D3D12) to avoid hard include dependencies.
- Runtime depends on OpenVR client/runtime binaries providing requested interface versions.

**Integration role**
- Contract layer between apps (or Proton shims) and SteamVR/OpenVR runtime.
- Provides versioned interface retrieval and cached accessors, enabling lazy binding and token-based invalidation after re-init.
- Encodes cross-subsystem integration: tracking, compositor submission, overlays, settings, app lifecycle, render models, camera, screenshots.

**Risks**
- Header is large and versioned; mixing interface versions across binaries can cause silent ABI breakage.
- Packing/calling convention mismatches are high-risk for memory corruption, especially around `VREvent_t`, controller state structs, and cross-platform builds.
- Pointer lifetime hazards: interface pointers are invalid after `VR_Shutdown`; cached pointers must be reset (handled via token/context logic).
- Error handling is explicit but easy to ignore; many calls require checking enum return codes and buffer-size query patterns.

**Study notes**
- Read in layers:
  1. ABI/macros + fundamental structs.
  2. Lifecycle (`VR_Init`/`VR_Shutdown`) and `COpenVRContext` cache invalidation via `VR_GetInitToken`.
  3. Interface-by-interface usage patterns (property query, event polling, compositor frame loop).
- Pay attention to “size/version” conventions (`m_nSize` fields, interface version strings), which are core to compatibility.
- This is generated API surface; avoid manual edits and treat as authoritative reference for binding/shim correctness.

