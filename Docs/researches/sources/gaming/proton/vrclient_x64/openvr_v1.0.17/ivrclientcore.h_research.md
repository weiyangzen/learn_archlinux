# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.17/ivrclientcore.h

Source group: `group-018259-74e7e8a87274`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.17/ivrclientcore.h`

- **Purpose:** Defines the minimal client-core interface (`vr::IVRClientCore`) for VR runtime lifecycle, interface negotiation, and runtime error string lookup.
- **Important symbols/configuration:**
  - `class IVRClientCore` with core lifecycle and reflection-style methods: `Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`.
  - Error translation helpers: `GetEnglishStringForHmdError`, `GetIDForVRInitError`.
  - Version pin: `IVRClientCore_Version = "IVRClientCore_003"`.
- **Dependencies:** Directly includes `openvr.h`; uses `EVRInitError` and `EVRApplicationType` from that header.
- **Integration role:** Serves as the narrow entry point into `vrclient.dll`-style functionality, then hands out typed subsystem interfaces via versioned string lookup.
- **Risks:**
  - ABI/version mismatch if requested interface string does not match runtime (`..._003` contract).
  - Lifecycle misuse (using interfaces across `Cleanup` boundaries).
  - Thread-safety expectations are not documented here.
- **Study notes:** Treat this as the bootstrap contract; most behavioral/API detail lives in interfaces defined in `openvr.h`.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.17/openvr.h`

- **Purpose:** Monolithic generated OpenVR API header defining data types, enums, interface classes, version strings, and inline loader/context helpers.
- **Important symbols/configuration:**
  - ABI/platform macros: `VR_INTERFACE`, `VR_CALLTYPE`; packing pragmas (notably Linux/macOS compatibility `#pragma pack(push, 4)` blocks for historically mis-packed structs).
  - Core init/runtime exports: `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`, error-string helpers.
  - Global context/cache: `COpenVRContext` caches interface pointers and invalidates via `VR_GetInitToken`.
  - Large interface surface: `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, `IVRSettings`, `IVRApplications`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRSpatialAnchors`, `IVRIOBuffer`, etc.
  - Extensive constant/config key space: tracked-device properties, event IDs, settings section/key constants (`k_pch_*`), interface version constants (`IVR..._Version`).
- **Dependencies:**
  - Standard: `<stdint.h>`, `<string>` (for `CVRSettingHelper` overloads).
  - Graphics forward declarations: Vulkan (`Vk*`) and D3D12 (`ID3D12*`) types to avoid hard include coupling.
  - Runtime dependency on exported VR client/runtime library providing these interfaces.
- **Integration role:** Canonical contract layer between application/wrapper code and VR runtime; all subsystem access is versioned interface retrieval through `VR_GetGenericInterface`.
- **Risks:**
  - Struct layout/packing sensitivity across platforms (events/controller/model structs) can break IPC/interop if compiled with wrong ABI assumptions.
  - Interface version drift (`IVR..._Version` strings) causes runtime negotiation failures.
  - Manual interop sync warnings in comments (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) indicate high maintenance risk when editing generated layouts.
  - Mixed legacy and modern input paths (deprecated controller APIs vs `IVRInput`) can cause inconsistent behavior if both are used.
  - Resource lifetime pitfalls in async/resource APIs (`LoadRenderModel_Async`/`FreeRenderModel`, camera streaming acquire/release, mirror texture release APIs).
- **Study notes:**
  - Practical call chain: `VR_Init` → `VR_IsInterfaceVersionValid`/`VR_GetGenericInterface` → subsystem interface use → `VR_Shutdown`.
  - For analysis, prioritize enums/constants that cross binary boundaries (`EVRInitError`, `EVREventType`, `ETrackedDeviceProperty`, submit/texture structs, version strings).
  - Treat as generated API surface; avoid local edits unless regenerating from authoritative source.

