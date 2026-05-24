# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.3a/ivrclientcore.h

Source group: `group-018262-833e9cc78115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.3a/ivrclientcore.h`

**Purpose**
- Defines the minimal core client interface (`vr::IVRClientCore`) used to bootstrap, validate, and tear down access to `vrclient.dll`.
- Acts as the low-level entrypoint before consumers fetch specific interfaces (system, compositor, overlay, etc.).

**Important symbols / configuration**
- `class IVRClientCore` methods:
  - `Init(EVRApplicationType)` and `Cleanup()` manage runtime lifecycle.
  - `IsInterfaceVersionValid(const char*)` and `GetGenericInterface(const char*, EVRInitError*)` gate ABI-compatible interface acquisition.
  - `BIsHmdPresent()` allows hardware presence checks outside full init.
  - `GetEnglishStringForHmdError()` / `GetIDForVRInitError()` expose runtime-side error text/symbols.
- ABI/version pin:
  - `IVRClientCore_Version = "IVRClientCore_002"`.

**Dependencies**
- Directly depends on `openvr.h` types (`EVRInitError`, `EVRApplicationType`).
- Indirectly depends on the runtime’s interface registry and versioned interface strings.

**Integration role**
- Serves as the compatibility handshake layer between this SDK header set and the installed runtime.
- Critical in Proton/Wine contexts where native/translated binaries must agree on calling convention + interface version strings.

**Risks**
- Interface version mismatch (`IVRClientCore_002` vs runtime-provided version) causes init/interface fetch failures.
- Misordered lifecycle (`GetGenericInterface` before `Init`, or use-after-`Cleanup`) risks null/invalid pointers.
- Error-string methods can diverge from older headers, so symbol-based handling is safer than hardcoded text matching.

**Study notes**
- Treat this as the “root factory” contract.
- Trace call flow alongside `VR_InitInternal`/`VR_GetGenericInterface` in `openvr.h` to understand full bootstrap path.

---

## `sources/gaming/proton/vrclient_x64/openvr_v1.0.3a/openvr.h`

**Purpose**
- Monolithic, generated OpenVR API header (v1.0.3a-era) defining:
  - Core VR data types and enums.
  - All major versioned interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.).
  - C ABI exports (`VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, capability checks).
  - Inline context/cache wrapper (`COpenVRContext`) for lazy interface lookup.

**Important symbols / configuration**
- Platform ABI controls:
  - Struct packing (`#pragma pack(push, 4)` on Linux/macOS; `8` elsewhere) for cross-arch layout stability.
  - `VR_INTERFACE`, `VR_CALLTYPE` control export/import and calling convention.
- Key lifecycle/API entry points:
  - `VR_Init`, `VR_Shutdown`, `VR_GetGenericInterface`, `VR_IsInterfaceVersionValid`, `VR_GetInitToken`.
- Version-pinned interfaces:
  - Examples: `IVRSystem_014`, `IVRCompositor_017`, `IVROverlay_013`, `IVRApplications_006`, etc.
- Large protocol surfaces:
  - Device properties/events/errors (`ETrackedDeviceProperty`, `EVREventType`, `EVRInitError`, etc.).
  - Rendering + submission types (`Texture_t`, `VRTextureBounds_t`, `EVRSubmitFlags`, `VulkanData_t`).
  - Settings keys (`k_pch_*`) that define runtime config namespace/keys.
- Back-compat typedef aliases (old SDK names mapped to new enums/types).

**Dependencies**
- Uses `<stdint.h>` and forward-declared Vulkan handles (avoids requiring Vulkan headers).
- Runtime dependency on `vrclient` implementation for all virtual interface method bodies and exported C functions.
- Consumer code depends on strict binary compatibility with this header’s packing/enums/interface version strings.

**Integration role**
- This is the authoritative contract layer between applications and SteamVR/OpenVR runtime in this repo segment.
- In Proton-related trees, it is a compatibility boundary for translated Windows VR apps and Linux-host runtime behavior.
- `COpenVRContext` centralizes interface caching and auto-invalidates cached pointers via `VR_GetInitToken()`.

**Risks**
- Generated file warning means manual edits are brittle and likely to be overwritten.
- ABI hazards:
  - Wrong packing/calling convention breaks struct and vtable interoperability.
  - Interface version drift leads to `Init_InterfaceNotFound`/generic interface failures.
- Event/union maintenance hazard:
  - Comments note manual sync requirements (`openvr_interop.cs.py`, `openvr_api_flat.h.py`) if union layouts change.
- Thread/lifecycle caveat:
  - Cached pointers become invalid after shutdown/token change; stale use can crash.
- Legacy age:
  - v1.0.3a interfaces may miss newer runtime features or semantics; behavior can differ on modern runtimes.

**Study notes**
- Read in layers:
  1. ABI/macros/packing.
  2. Core enums + structs (`EVRInitError`, device/event/property models).
  3. Interface families (`IVRSystem`, `IVRCompositor`, `IVROverlay`, etc.).
  4. Bootstrap/context glue (`VR_Init*`, `COpenVRContext`).
- For debugging runtime issues, correlate interface version constants and `EVRInitError` paths first.

