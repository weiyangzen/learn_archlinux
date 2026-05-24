# Research: sources/gaming/proton/vrclient_x64/cppIVRSettings_IVRSettings_003.cpp

Source group: `group-018216-eb6f21bb78cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/cppIVRSettings_IVRSettings_003.cpp`
- **Purpose:** Auto-generated thunk layer for `IVRSettings` v003; unpacks `*_params`, casts `u_iface`, forwards calls to Unix-side interface methods.
- **Important symbols/config:** `IVRSettings_IVRSettings_003_*` entrypoints plus `wow64_*` mirrors; methods cover settings CRUD (`SetBool/Int32/Float/String`, `Get*`, `RemoveSection`, `RemoveKeyInSection`) and enum-to-name (`GetSettingsErrorNameFromEnum`).
- **Dependencies:** `unix_private.h` for interface/param structs (`u_IVRSettings_IVRSettings_003`, `*_params`, `NTSTATUS`); compile-time WOW64 gating via `#if defined(__x86_64__) || defined(__aarch64__)`.
- **Integration role:** RPC/ABI bridge between caller ABI and native OpenVR-like implementation; this file itself contains no policy/logic.
- **Risks:** Pointer lifetime/validity is fully trusted (`pchSection`, `pchSettingsKey`, `peError`, buffers); all thunks return `0` NTSTATUS, so method-level errors must be consumed through out params/return values.
- **Study notes:** Good baseline file for understanding the generator pattern: direct forwarding, no struct-copy shim needed for primitive/string signatures.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_003.cpp`
- **Purpose:** Auto-generated thunk set for `IVRSystem` v003, including rendering, tracking, properties, events, controller input, focus, and legacy render model calls.
- **Important symbols/config:** `IVRSystem_IVRSystem_003_*` and `wow64_*`; marshalling shims for versioned structs (`u_RenderModel_t_090`, `u_VREvent_t_090`, `u_VRControllerState001_t`) via local temp copy-in/copy-out.
- **Dependencies:** `unix_private.h` typed ABI contracts; architecture-gated WOW64 entrypoints.
- **Integration role:** High-surface compatibility layer for early `IVRSystem` API revision; central in mapping app-facing calls to Unix-side implementation.
- **Risks:** Struct-version coupling is strict (`*_090` types); mismatch with producer/consumer expectations can silently corrupt data. Many pointer out-params rely on caller-provided capacity.
- **Study notes:** Contains `LoadRenderModel/FreeRenderModel` in this revision; later files shift feature set while keeping thunk skeleton.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_004.cpp`
- **Purpose:** Same thunk pattern for `IVRSystem` v004.
- **Important symbols/config:** Event struct moves to `u_VREvent_t_092`; adds `DriverDebugRequest`; otherwise method set is close to v003.
- **Dependencies:** Same `unix_private.h` + WOW64 compile guards.
- **Integration role:** Version-pinned dispatch layer allowing runtime/client code to bind to v004 ABI.
- **Risks:** Small signature/type drifts across versions (notably event struct revision) are easy to miss during maintenance/testing.
- **Study notes:** Compare against v003 to isolate interface evolution: removal of explicit render-model wrappers and introduction of debug request surface.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_005.cpp`
- **Purpose:** Thunks for `IVRSystem` v005.
- **Important symbols/config:** Adds `GetSortedTrackedDeviceIndicesOfClass`; event struct now `u_VREvent_t_097`; keeps `DriverDebugRequest`.
- **Dependencies:** Same generated ABI scaffolding in `unix_private.h`.
- **Integration role:** Continues compatibility chain for clients expecting v005 signatures.
- **Risks:** New array-based API (`GetSortedTrackedDeviceIndicesOfClass`) increases buffer/count correctness risk; no local bounds checks in thunk.
- **Study notes:** Version progression shows tracking-device enumeration APIs expanding while thunk mechanics remain constant.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_006.cpp`
- **Purpose:** Thunks for `IVRSystem` v006.
- **Important symbols/config:** Adds `GetRawZeroPoseToStandingAbsoluteTrackingPose`, `GetTrackedDeviceActivityLevel`, `PerformFirmwareUpdate`, desktop display controls (`IsDisplayOnDesktop`, `SetDisplayVisibility`); event struct `u_VREvent_t_0910`.
- **Dependencies:** Same header/type infrastructure and WOW64 duplication.
- **Integration role:** Bridges a broader management-oriented API surface (pose baselines, firmware, display visibility).
- **Risks:** Firmware/display calls can have high runtime side effects; thunk still reports only success NTSTATUS, so failure propagation relies on API return values.
- **Study notes:** Good milestone where VR runtime control features noticeably expand beyond rendering/input queries.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_007.cpp`
- **Purpose:** Thunks for `IVRSystem` v007.
- **Important symbols/config:** Adds `ApplyTransform`; event struct updates to `u_VREvent_t_0911`; retains firmware/display/focus/debug APIs.
- **Dependencies:** Same generated contracts in `unix_private.h`.
- **Integration role:** Maintains ABI continuity while adding pose transform helper bridging.
- **Risks:** `ApplyTransform` is fully pointer-based (`pOutputPose`, input pose, transform) with no safety checks; bad pointers propagate directly.
- **Study notes:** Close to v006, with incremental geometry utility addition and event struct revision.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_009.cpp`
- **Purpose:** Thunks for `IVRSystem` v009 (note: v008 not present in this batch).
- **Important symbols/config:** Drops some earlier window/viewport wrappers, keeps core render/tracking/property/event/controller APIs; event struct `u_VREvent_t_0912`; DXGI signature differs (`GetDXGIOutputInfo(params->pnAdapterIndex)` only); adds quit ack APIs (`AcknowledgeQuit_Exiting`, `AcknowledgeQuit_UserPrompt`).
- **Dependencies:** Same `unix_private.h` and architecture-gated WOW64 pattern.
- **Integration role:** Later-version compatibility shim with API-shape changes and runtime-quit lifecycle hooks.
- **Risks:** Signature drift (especially `GetDXGIOutputInfo`) is a high-probability mismatch point if wrong param struct/version is bound.
- **Study notes:** Strong example of why this repo keeps per-version generated files: subtle method-set and signature differences are encoded in separate translation units rather than runtime branching.

