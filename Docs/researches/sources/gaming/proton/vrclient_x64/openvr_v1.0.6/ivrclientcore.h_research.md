# Research: sources/gaming/proton/vrclient_x64/openvr_v1.0.6/ivrclientcore.h

Source group: `group-018265-540852d0bda9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.6/ivrclientcore.h`

- **Purpose:** Defines `vr::IVRClientCore`, a minimal core interface for bootstrapping and controlling `vrclient.dll` lifecycle (init, interface lookup, cleanup, presence checks, and init-error string/symbol mapping).
- **Important symbols/configuration:** `IVRClientCore` methods (`Init`, `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, `GetEnglishStringForHmdError`, `GetIDForVRInitError`) and version tag `IVRClientCore_Version = "IVRClientCore_002"`.
- **Dependencies:** Includes `openvr.h`; relies on `EVRInitError` and `EVRApplicationType` from the OpenVR type system.
- **Integration role:** Acts as the runtime-facing root contract that higher-level OpenVR helpers use to obtain concrete subsystem interfaces by versioned name.
- **Risks:** ABI fragility from strict virtual method order/version strings; interface-version mismatch returns init errors; unclear thread-safety guarantees; returned string/interface pointer lifetime depends on runtime lifecycle.
- **Study notes:** Treat this as the “entry point vtable” for dynamic interface discovery; compare its methods directly with global helpers in `openvr.h` (`VR_Init`, `VR_GetGenericInterface`, `VR_Shutdown`) to understand wrapper layering.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.0.6/openvr.h`

- **Purpose:** Generated umbrella OpenVR SDK header containing core math/types, enums, all major interface declarations, version constants, exported C entry points, and lightweight C++ context helpers.
- **Important symbols/configuration:** `#pragma pack(push,4)` on Linux/macOS vs `8` elsewhere for ABI layout; export/call macros `VR_INTERFACE` and `VR_CALLTYPE`; annotation macros (`VR_OUT_*`, `VR_ARRAY_COUNT`) for bindings/tooling; versioned interfaces (for example `IVRSystem_Version`, `IVRCompositor_Version`, `IVROverlay_Version`); init path via `VR_InitInternal`/`VR_ShutdownInternal`; pointer cache/token invalidation via `COpenVRContext` + `VR_GetInitToken`.
- **Dependencies:** Only `stdint.h` plus forward declarations for Vulkan/D3D12 types; runtime dependency is dynamic OpenVR/vrclient exports (not static linkage to graphics headers).
- **Integration role:** Primary contract between app/shim code and SteamVR runtime: apps initialize with `VR_Init`, fetch subsystem interfaces (`IVRSystem`, `IVRCompositor`, `IVROverlay`, `IVRSettings`, etc.), submit frames/events/properties, and shut down via `VR_Shutdown`.
- **Risks:** Binary-compatibility sensitivity (packing, union/struct edits, interface version strings); stale SDK/runtime mismatch can fail at interface validation; explicit lifetime constraints (for example Vulkan/D3D resource notes require shutdown ordering); some APIs are marked limited/not recommended (`IVRExtendedDisplay`, `IVRNotifications` note); large enum/property surface increases misuse risk without strict error handling.
- **Study notes:** Read it in layers: core types/enums -> subsystem interfaces -> global C entry points -> `COpenVRContext` convenience wrappers. Focus first on `IVRSystem` + `IVRCompositor` + `Texture_t`/submit flow, then overlay/input/settings subsystems, then less common modules (tracked camera/screenshots/resources).

