# Research: sources/gaming/proton/vrclient_x64/openvr_v1.5.17/ivrclientcore.h

Source group: `group-018281-f0bfc2a36573`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/openvr_v1.5.17/ivrclientcore.h`

- **Purpose**: Defines the minimal client-core ABI (`vr::IVRClientCore`) for bootstrapping and tearing down `vrclient.dll` access.
- **Important symbols/configuration**:
  - `class IVRClientCore` with lifecycle and interface lookup methods:
    - `Init(EVRApplicationType, const char*)`
    - `Cleanup()`
    - `IsInterfaceVersionValid(const char*)`
    - `GetGenericInterface(const char*, EVRInitError*)`
    - `BIsHmdPresent()`
    - error-string helpers for `EVRInitError`
  - Interface version pin: `IVRClientCore_Version = "IVRClientCore_003"`.
- **Dependencies**: Only `openvr.h`; relies on `EVRInitError` and `EVRApplicationType` definitions there.
- **Integration role**: Acts as the runtime entry gate for all other OpenVR interfaces; callers use it to validate/query versioned interfaces and manage process-level VR runtime state.
- **Risks**:
  - Strict version coupling (`_003`) can fail at runtime with mismatched DLL/API.
  - Misordered lifecycle (`GetGenericInterface` before successful `Init`, missing `Cleanup`) can leave invalid pointers or leaked runtime state.
  - No explicit thread-safety guarantees in this header.
- **Study notes**:
  - Treat as ABI contract, not implementation.
  - Compare `IVRClientCore` workflow against `VR_Init`/`VR_Shutdown` wrappers in `openvr.h` to understand who owns initialization semantics in this codebase.

---

## `sources/gaming/proton/vrclient_x64/openvr_v1.5.17/openvr.h`

- **Purpose**: Monolithic generated OpenVR SDK header (SteamVR 1.5.17) defining all public types, enums, interface classes, version strings, and C/C++ bootstrap helpers.
- **Important symbols/configuration**:
  - Version constants: `k_nSteamVRVersionMajor/Minor/Build = 1/5/17`.
  - ABI/export controls:
    - `VR_INTERFACE` (`dllimport/dllexport` or GCC visibility)
    - `VR_CALLTYPE` (`__cdecl` on Windows)
    - `#pragma pack(push, 8)` with Linux/macOS compatibility `pack(4)` blocks for legacy struct layout.
  - Core handles/types: `TrackedDeviceIndex_t`, `VRActionHandle_t`, `VROverlayHandle_t`, `TrackedCameraHandle_t`, `PropertyContainerHandle_t`, matrix/vector/quaternion structs.
  - High-impact enums: `EVRInitError`, `EVRApplicationType`, `ETrackedDeviceProperty`, `EVREventType`, `EVRCompositorError`, `EVROverlayError`, `EVRInputError`.
  - Major interfaces and version strings:
    - `IVRSystem_020`, `IVRCompositor_022`, `IVROverlay_019`, `IVRInput_007`, plus applications/settings/chaperone/render models/camera/screenshots/resources/debug/etc.
  - Runtime bootstrap/wrappers:
    - C exports like `VR_IsHmdPresent`, `VR_GetGenericInterface`, `VR_GetInitToken`.
    - C++ helpers `VR_Init`, `VR_Shutdown`, `COpenVRContext` cached interface getters.
  - Configuration key namespace:
    - Large set of `k_pch_*` constants for sections/keys (`steamvr`, `driver_lighthouse`, `camera`, `power`, `dashboard`, etc.).
- **Dependencies**:
  - `stdint.h`.
  - Forward declarations for Vulkan and D3D12 types (avoids hard dependency on full graphics headers).
  - `<string>` used by `CVRSettingHelper`.
  - External runtime linkage to vrclient-provided symbols (`VR_InitInternal2`, `VR_ShutdownInternal`, `VR_GetGenericInterface`).
- **Integration role**:
  - Single source of truth for compile-time API/ABI in Proton’s VR client compatibility layer.
  - Enables dynamic interface retrieval by version string, so binaries can bind runtime capabilities at execution time.
  - Provides both low-level C entry points and higher-level C++ convenience wrappers.
- **Risks**:
  - **ABI fragility**: packing, struct sizes, and enum values must match runtime exactly; wrong compiler/packing settings can break interop.
  - **Version drift**: interface strings (`IVRSystem_020`, etc.) hard-pin expected runtime contracts.
  - **Deprecated paths**: several controller APIs are marked deprecated in favor of `IVRInput`; using old paths risks feature loss.
  - **Lifecycle hazards**: cached interface pointers in `COpenVRContext` depend on init token; stale pointers possible if callers bypass wrapper conventions.
  - **Portability complexity**: graphics backend differences (D3D/OpenGL/Vulkan/Metal) and platform-specific behavior increase integration/testing burden.
- **Study notes**:
  - Read by subsystem: start with `IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRInput`; then supporting interfaces.
  - Track interface version constants alongside call sites to catch runtime mismatch issues early.
  - For debugging runtime failures, map error enums (`EVRInitError`, `EVRCompositorError`, `EVRInputError`) to initialization and frame loop stages.

