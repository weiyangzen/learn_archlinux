# Research: sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_011.cpp

Source group: `group-018217-091377f06c82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_010.cpp`
- **Purpose**: Auto-generated thunk layer for `IVRSystem_010`; unwraps `void *args`, casts to versioned param structs, calls `u_IVRSystem_IVRSystem_010` methods, and marshals outputs back.
- **Important symbols/config**: `NTSTATUS` entrypoints, `u_IVRSystem_IVRSystem_010`, `IVRSystem_IVRSystem_010_*_params`, conditional `wow64_*` variants under `#if defined(__x86_64__) || defined(__aarch64__)`.
- **Notable ABI shape**:
  - `PollNextEvent` / `PollNextEventWithPose` use `u_VREvent_t_0914` and **no event-size argument**.
  - `ComputeDistortion` returns a value struct via `*params->_ret`.
  - `GetProjectionMatrix` includes `eProjType`.
  - Includes performance-test methods (`PerformanceTestEnableCapture`, `PerformanceTestReportFidelityLevelChange`).
- **Dependencies**: `unix_private.h` for all structs/types; relies on upstream `u_IVRSystem` implementation for behavior.
- **Integration role**: Bridge layer between dispatcher-generated call ABI and concrete OpenVR interface v010 implementation.
- **Risks**: No argument validation; always returns `0` NTSTATUS; correctness depends entirely on matching struct layouts/versioned event/controller types; manual edits are unsafe (auto-generated).

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_011.cpp`
- **Purpose**: Same thunk pattern for `IVRSystem_011`.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_011`, per-method param structs, `wow64_*` mirror functions.
- **Notable ABI changes vs 010**:
  - `PollNextEvent`/`PollNextEventWithPose` now use `u_VREvent_t_0918` and pass explicit size (`u_uncbVREvent` computed as `sizeof(u_pEvent)` when caller provided nonzero).
  - `ComputeDistortion` still returns struct value; controller state calls still no explicit state-size arg.
  - Performance-test methods still present.
- **Dependencies**: Same generated type universe from `unix_private.h`; underlying interface handles semantics/errors.
- **Integration role**: Versioned compatibility shim preserving v011 signatures while normalizing in-process struct copies.
- **Risks**: Size handling is booleanized (`nonzero -> sizeof(local struct)`), not passthrough of caller value; can hide ABI mismatch bugs if caller expects different size semantics.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_012.cpp`
- **Purpose**: Thunks for `IVRSystem_012` with the same call-forwarding template.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_012`, `u_VREvent_t_103`, `wow64_*` dual entrypoints.
- **Notable ABI shape**:
  - Event polling keeps explicit size-arg style introduced earlier, now with `u_VREvent_t_103`.
  - `ComputeDistortion` remains return-by-value variant.
  - `GetProjectionMatrix` still includes `eProjType`.
  - In this snippet, performance-test methods are absent (interface surface reduced relative to 010/011 snippet).
- **Dependencies**: Shared generated headers/types and underlying OpenVR v012 implementation.
- **Integration role**: Maintains binary compatibility for v012 clients while routing to Unix-side interface object.
- **Risks**: Cross-version drift is easy to miss (event struct revision, method set differences); wrong dispatcher binding to adjacent versions would cause subtle memory/ABI corruption.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_014.cpp`
- **Purpose**: Thunks for `IVRSystem_014`, still auto-generated and structurally repetitive.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_014`, `u_VREvent_t_103`, size-aware controller/event paths, `wow64_*` wrappers.
- **Notable ABI changes**:
  - `ComputeDistortion` changed to output-pointer form: returns status/bool and fills `pDistortionCoordinates`.
  - `GetHiddenAreaMesh` takes extra `type` parameter.
  - `GetControllerState` and `GetControllerStateWithPose` include `unControllerStateSize` (mapped to local struct size when nonzero).
- **Dependencies**: `unix_private.h` type mapping and underlying v014 interface implementation.
- **Integration role**: Adapts newer IVRSystem semantics (distortion/mesh/controller-size variants) into the common dispatch ABI.
- **Risks**: Potential truncation/compat issues from forcing controller-state size to local struct size; version mismatch with 012/015 is high-risk due signature changes on multiple hot paths.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_015.cpp`
- **Purpose**: Thunk layer for `IVRSystem_015`.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_015`, `u_VREvent_t_106`, `wow64_*`, size-aware event/controller calls.
- **Notable ABI changes vs 014**:
  - `GetProjectionMatrix` drops `eProjType` (signature now `eEye, fNearZ, fFarZ`).
  - `ComputeDistortion` remains output-pointer style.
  - Event struct version advances to `u_VREvent_t_106`.
- **Dependencies**: Generated private ABI definitions and concrete v015 interface.
- **Integration role**: Continues version-by-version ABI pinning so clients bound to `"IVRSystem_015"` get exact expected method signatures/layouts.
- **Risks**: Projection signature delta is a key footgun for generator/dispatcher correctness; repeated boilerplate across versions increases risk of unnoticed copy-template defects.
- **Study notes**: For deeper research, compare generator templates and `unix_private.h` typedefs for `u_VREvent_t_*` and controller-state structs to understand why each version boundary changed.

