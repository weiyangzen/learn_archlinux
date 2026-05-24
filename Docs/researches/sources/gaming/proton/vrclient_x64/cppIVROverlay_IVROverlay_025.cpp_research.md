# Research: sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_025.cpp

Source group: `group-018214-0daf317083cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_024.cpp`

- **Purpose**: Auto-generated thunk layer for OpenVR `IVROverlay` v024. Each function unmarshals an `args` struct, calls the matching method on `u_IVROverlay_IVROverlay_024`, writes result to `params->_ret`, and returns `NTSTATUS 0`.
- **Important symbols/config**: `u_IVROverlay_IVROverlay_024`, many `IVROverlay_IVROverlay_024_*_params` structs, optional `wow64_...` variants behind `#if defined(__x86_64__) || defined(__aarch64__)`, and event bridge type `u_VREvent_t_11030`.
- **Dependencies**: `unix_private.h`; helper path converters `vrclient_dos_to_unix_path()` / `vrclient_free_path()` (used in `SetOverlayFromFile`); generated ABI structs/types not shown here.
- **Integration role**: ABI boundary glue between caller-side packed RPC argument blocks and the Unix-side OpenVR interface object. Also handles limited marshaling details (path conversion, event struct copy, wow64 pointer mediation in `GetOverlayTexture`).
- **Risks**: ABI drift risk if param structs or `u_VREvent_t_11030` layout changes; subtle pointer-width issues in wow64 paths; `PollNextOverlayEvent` ignores caller’s exact `uncbVREvent` and uses `sizeof(u_pEvent)` when nonzero; maintenance risk is high if hand-edited (file explicitly auto-generated).
- **Study notes**: Treat as generated transport code, not behavior logic. For debugging, focus on generated struct definitions and upstream `u_IVROverlay_IVROverlay_024` implementation.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_025.cpp`

- **Purpose**: Same thunk pattern for `IVROverlay` v025.
- **Important symbols/config**: `u_IVROverlay_IVROverlay_025`, `wow64_IVROverlay_IVROverlay_025_*`, event type `u_VREvent_t_1168` (changed from v024), and new API wrapper `SetOverlayTransformProjection(...)` present in this version.
- **Dependencies**: Same core dependencies as v024 (`unix_private.h`, path conversion helpers, generated ABI structs).
- **Integration role**: Version-specific dispatch surface for overlay operations (lifecycle, transforms, input, dashboard, keyboard, texture access), preserving per-version method set and ABI.
- **Risks**: Same marshaling/ABI risks as v024; version migration risk from changed event struct type; wow64 native texture handle round-trip remains a sensitive pointer conversion point.
- **Study notes**: Key delta from v024 is API/version surface change (`SetOverlayTransformProjection`) plus event struct version swap; compare generated headers to confirm exact struct compatibility expectations.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_026.cpp`

- **Purpose**: Auto-generated thunks for `IVROverlay` v026, continuing the same dispatch/marshaling design.
- **Important symbols/config**: `u_IVROverlay_IVROverlay_026`, wow64 wrappers, `u_VREvent_t_1168`, and new v026 wrappers `WaitFrameSync(...)`, `SetOverlayPreCurvePitch(...)`, `GetOverlayPreCurvePitch(...)` in addition to projection transform methods.
- **Dependencies**: Same foundational dependencies (`unix_private.h`, helper path conversion, generated ABI/type definitions).
- **Integration role**: Extends versioned overlay bridge with additional synchronization and pre-curve pitch controls while preserving legacy overlay/dashboard/keyboard/texture entrypoints.
- **Risks**: Added API breadth increases mismatch risk if caller expects older interface; timing-sensitive `WaitFrameSync` path could surface blocking behavior issues if upstream semantics differ; same wow64/pointer and struct-layout fragility applies.
- **Study notes**: For regression analysis across versions: v024 -> v025 (projection + event struct change), v025 -> v026 (frame sync + pre-curve pitch). Validate generated params structs and vtable ordering together, not this file alone.

