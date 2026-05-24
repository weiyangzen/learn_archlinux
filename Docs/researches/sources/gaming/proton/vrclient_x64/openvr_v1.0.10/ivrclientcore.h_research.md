# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.10/ivrclientcore.h

Source group: `group-018252-c7166a95290f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.10/ivrclientcore.h`

**Purpose**
- Defines the minimal runtime-facing bootstrap interface `vr::IVRClientCore` used by `vrclient.dll` consumers to initialize, query, fetch interfaces, and shut down OpenVR client state.

**Important symbols / configuration**
- `class IVRClientCore` methods:
- `Init(EVRApplicationType, const char*)` and `Cleanup()` are lifecycle boundaries.
- `IsInterfaceVersionValid(const char*)` and `GetGenericInterface(const char*, EVRInitError*)` are versioned interface discovery.
- `BIsHmdPresent()`, `GetEnglishStringForHmdError()`, `GetIDForVRInitError()` are lightweight probe/error helpers.
- Version gate: `IVRClientCore_Version = "IVRClientCore_003"`.

**Dependencies**
- Includes `openvr.h`; relies on `EVRInitError` and `EVRApplicationType` definitions from that header.
- Pure virtual ABI contract only; implementation must come from runtime DLL.

**Integration role**
- Acts as the root object for loading higher-level interfaces (`IVRSystem`, `IVRCompositor`, etc.) via string-versioned lookup.
- In Proton/compat layers, this is the key compatibility seam for bridging app expectations to runtime implementation.

**Risks**
- Interface string mismatch (`_003`) causes init/interface failures.
- Using pointers returned from runtime after `Cleanup()` is invalid.
- Error mapping methods may return newer symbols than caller SDK expects; consumers must tolerate unknown codes.

**Study notes**
- Treat this file as the thin loader contract; real API surface is in `openvr.h`.
- For debugging startup failures, focus first on `Init`, then `IsInterfaceVersionValid`, then `GetGenericInterface`.

---

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.10/openvr.h`

**Purpose**
- Monolithic generated OpenVR SDK header for v1.0.10: core types, enums, exported C entry points, and all major interface classes (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.).

**Important symbols / configuration**
- ABI/FFI controls:
- `#pragma pack(push, 8)` base packing, with Linux/macOS compatibility `pack(4)` blocks for legacy structs.
- `VR_INTERFACE` export/import macro and `VR_CALLTYPE` calling convention.
- Interface version strings (examples): `IVRSystem_017`, `IVRCompositor_021`, `IVROverlay_016`, etc.
- Runtime entry points:
- `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Context cache:
- `COpenVRContext` lazily resolves interface pointers and invalidates cache when `VR_GetInitToken()` changes.
- Key API domains represented:
- Tracking/poses, compositor submit loop, overlays/UI, render models, chaperone bounds, screenshots, tracked camera, settings/apps/resources/driver manager.
- Large config keyset in `IVRSettings` constants (`steamvr`, `driver_lighthouse`, `camera`, `power`, etc.).

**Dependencies**
- `<stdint.h>`.
- Forward declarations for Vulkan (`Vk*`) and D3D12 (`ID3D12*`) to avoid hard include coupling.
- Runtime dependency on OpenVR/SteamVR shared library implementing exported functions and interfaces.

**Integration role**
- Single source of truth for client-runtime ABI in this source tree.
- Enables interface-by-version retrieval so binaries can negotiate with different runtime builds.
- In Proton VR client context, this header defines all boundary structs/enums needed for cross-compiler and cross-platform compatibility.

**Risks**
- ABI fragility: wrong packing/calling convention breaks binary compatibility.
- Version skew: requesting unsupported interface version fails at runtime.
- Lifetime hazards: cached interface pointers become stale after `VR_Shutdown`/token change.
- Interop drift: comments explicitly warn union/layout changes require manual updates to companion interop generators.
- Platform pitfalls: graphics-device matching (`GetOutputDevice`, `GetDXGIOutputInfo`) is mandatory to avoid compositor texture/device errors.

**Study notes**
- Learn in layers:
1. Startup/lifecycle (`VR_Init` + interface acquisition).
2. Frame loop (`WaitGetPoses` → render → `Submit`).
3. Event and property systems (`PollNextEvent`, tracked-device properties).
4. Overlay/compositor advanced paths.
- Treat enum values and struct layouts as ABI, not just API docs.
- Prefer interface version constants from this header over hardcoded strings in callers.

