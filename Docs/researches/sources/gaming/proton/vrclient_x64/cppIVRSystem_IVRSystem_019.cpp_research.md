# Research: sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_019.cpp

Source group: `group-018218-4e7b998a29e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_016.cpp`

- **Purpose**: Auto-generated thunk layer for `IVRSystem` v016. Each `NTSTATUS` function unpacks a params struct, casts `u_iface`, calls the Unix-side C++ method, and marshals return/out values back.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_016`, per-call `*_params` structs, `wow64_*` variants gated by `#if defined(__x86_64__) || defined(__aarch64__)`, `u_VREvent_t_106`, `u_VRControllerState001_t`.
- **Dependencies**: `unix_private.h` for interface/struct/type declarations; generated ABI-specific event/controller structs.
- **Integration role**: Bridge between Proton/Wine call boundary and native OpenVR interface for rendering, tracking, device properties, events, controller state, input-focus control, firmware update, quit acknowledgements.
- **Risks**: ABI fragility if params/type definitions drift; event/controller copy-size logic ignores caller-provided size and uses generated struct size when nonzero; duplicated wow64/native paths increase regression surface.
- **Study notes**: v016 still includes `GetOutputDevice`, `CaptureInputFocus`/`ReleaseInputFocus`/`IsInputFocusCapturedByAnotherProcess`, and `AcknowledgeQuit_UserPrompt`.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_017.cpp`

- **Purpose**: Same thunk pattern for `IVRSystem` v017.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_017`, `u_VREvent_t_1011` (not `106`), same wow64 conditional wrapper generation.
- **Dependencies**: Same generated ABI plumbing via `unix_private.h`.
- **Integration role**: Version-specific marshaling layer preserving v017 ABI while forwarding to Unix interface methods.
- **Risks**: Same marshaling/size-coupling risks; subtle behavior changes possible from struct-version change (`u_VREvent_t_1011`).
- **Study notes**: Very close to v016 surface, but event payload type version changed; `GetOutputDevice` is absent here.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_019.cpp`

- **Purpose**: Thunk layer for `IVRSystem` v019 with newer API surface.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_019`, `u_VREvent_t_1322`, added `GetArrayTrackedDeviceProperty`, added app-state queries (`IsInputAvailable`, `IsSteamVRDrawingControllers`, `ShouldApplicationPause`, `ShouldApplicationReduceRenderingWork`).
- **Dependencies**: Same generated header/type system; property-type marshaling now includes array property paths.
- **Integration role**: Extends bridge to newer runtime capabilities while keeping old call ABI wrappers.
- **Risks**: Array property marshaling introduces buffer/type mismatch risk (`propType`, `pBuffer`, `unBufferSize`); larger API surface increases version-drift risk.
- **Study notes**: v019 is a notable capability jump from 017 (input availability/render throttling hints + array properties).

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_020.cpp`

- **Purpose**: v020 wrappers continuing the same generated thunk model.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_020`, `u_VREvent_t_1322`, retains v019 additions and further adds `GetAppContainerFilePaths`, `GetRuntimeVersion`.
- **Dependencies**: Same `unix_private.h` ABI contracts; extra string/buffer-return path for app container file paths.
- **Integration role**: Bridges newer runtime/environment introspection features into Proton’s client boundary.
- **Risks**: Buffer handling for `GetAppContainerFilePaths` is caller-size dependent; missing centralized validation means boundary safety relies on generated contract correctness.
- **Study notes**: `DriverDebugRequest` is no longer present in this version wrapper set; this is a version-surface contraction versus v019.

## `sources/gaming/proton/vrclient_x64/cppIVRSystem_IVRSystem_021.cpp`

- **Purpose**: v021 thunk file with same forwarding/marshaling mechanics.
- **Important symbols/config**: `u_IVRSystem_IVRSystem_021`, `u_VREvent_t_11030` (newer event layout), includes `GetAppContainerFilePaths`/`GetRuntimeVersion`.
- **Dependencies**: Same generated ABI framework and wow64 dual-path wrappers.
- **Integration role**: Maintains compatibility with the newest interface revision in this set while preserving native/wow64 call entry points.
- **Risks**: Event ABI changed again (`11030`), so cross-version misuse would corrupt event interpretation; duplicated generated paths remain hard to audit manually.
- **Study notes**: Compared with v020, `AcknowledgeQuit_UserPrompt` is absent; quit handling surface appears reduced to `AcknowledgeQuit_Exiting`.

