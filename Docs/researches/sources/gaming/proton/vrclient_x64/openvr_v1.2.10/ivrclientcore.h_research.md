# Research: sources/gaming/proton/vrclient_x64/openvr_v1.2.10/ivrclientcore.h

Source group: `group-018276-5ef7fedaf28f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.2.10/ivrclientcore.h`

**Purpose**
- Defines `vr::IVRClientCore`, the minimal client-runtime control interface for `vrclient.dll`.
- Covers lifecycle, interface discovery, HMD presence probing, and init error text/symbol lookup.

**Important symbols/configuration**
- `class IVRClientCore` methods:
  - `Init(EVRApplicationType, const char*)`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char*)`
  - `GetGenericInterface(const char*, EVRInitError*)`
  - `BIsHmdPresent()`
  - `GetEnglishStringForHmdError(EVRInitError)`
  - `GetIDForVRInitError(EVRInitError)`
- ABI/version gate: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h` for `EVRInitError` and `EVRApplicationType`.
- Runtime dependency is `vrclient.dll` implementation behind this pure virtual interface.

**Integration role**
- Serves as the root “bootstrap” contract used to initialize OpenVR and retrieve concrete subsystem interfaces by versioned name.

**Risks**
- Strict version-string coupling (`*_Version` literals) can fail at runtime if mismatched.
- `GetGenericInterface` is untyped (`void*`), so cast mistakes become ABI/runtime bugs.
- Lifetime is explicit: pointers become invalid after `Cleanup()`.

**Study notes**
- Treat this as the top-level control plane; almost all other interfaces are fetched through `GetGenericInterface`.
- Track how callers sequence `Init`/`IsInterfaceVersionValid`/`GetGenericInterface`/`Cleanup`.

---

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.2.10/openvr.h`

**Purpose**
- Main generated OpenVR SDK header (v1.2.10): types, enums, constants, interface definitions, C ABI exports, and inline context helpers.

**Important symbols/configuration**
- Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1/2/10`.
- Core math/tracking structs: `HmdMatrix*`, `HmdVector*`, `TrackedDevicePose_t`, `VREvent_t`, texture structs.
- Platform/graphics interop:
  - `ETextureType` (`DirectX`, `OpenGL`, `Vulkan`, `DirectX12`, `Metal`, etc.)
  - Vulkan and D3D12 forward declarations and payload structs.
- Large API surface via versioned interfaces:
  - `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`, `IVRApplications`, `IVRSettings`, `IVRRenderModels`, `IVRTrackedCamera`, `IVRScreenshots`, `IVRResources`, `IVRDriverManager`, `IVRIOBuffer`, `IVRSpatialAnchors`, etc.
- Runtime export/config macros:
  - `VR_INTERFACE`, `VR_CALLTYPE`
  - annotation macros like `VR_OUT_STRING`, `VR_ARRAY_COUNT`.
- Packed-struct compatibility blocks for Linux/macOS (`#pragma pack(push,4)` in specific legacy structs).
- Inline runtime entrypoints/wrappers:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
  - `COpenVRContext` caches interface pointers and invalidates on token change.

**Dependencies**
- Standard headers: `<stdint.h>`, `<string>`.
- External API expectations: SteamVR/OpenVR runtime binary exports and driver ecosystem.
- Optional graphics stack dependencies are deliberately forward-declared (no hard include of Vulkan/D3D12 headers).

**Integration role**
- Canonical ABI contract between applications/shims and OpenVR runtime.
- Centralizes all interface version strings used for runtime capability negotiation.
- Provides both low-level C exports and C++ convenience accessors (`VRSystem()`, `VRCompositor()`, etc.).

**Risks**
- ABI fragility:
  - Version string mismatch causes interface lookup/init failures.
  - Struct packing differences can corrupt data if compiler/packing assumptions differ.
- Lifetime hazards:
  - Interface pointers invalid after `VR_Shutdown`.
  - Cached pointers in `COpenVRContext` depend on correct init-token invalidation flow.
- Deprecated paths coexist with modern ones (legacy controller APIs vs `IVRInput`), increasing misuse risk.
- Cross-API device mismatch risk (e.g., wrong GPU/adapter for compositor textures).
- High enum/constant volume increases maintenance and mapping error probability.

**Study notes**
- Learn in layers:
  1. Bootstrapping and interface fetch (`VR_Init`, `VR_GetGenericInterface`, version constants).
  2. Per-frame loop (`IVRCompositor::WaitGetPoses` + `Submit`).
  3. Input migration focus (`IVRInput`) vs deprecated controller methods.
  4. Overlay/application/settings subsystems and their event/property enums.
- For compatibility work (e.g., Proton shims), prioritize:
  - interface version strings,
  - struct packing-sensitive types,
  - graphics interop structs and compositor error paths.

