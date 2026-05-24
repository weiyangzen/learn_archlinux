# Research: sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_017.cpp

Source group: `group-018212-21688d902240`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_017.cpp`
- **Purpose:** Auto-generated syscall bridge for OpenVR `IVROverlay` v017, forwarding packed call structs into native C++ interface calls on Unix-side `u_IVROverlay_IVROverlay_017`.
- **Important symbols/config:**
  - `NTSTATUS IVROverlay_IVROverlay_017_*` entrypoints unpack `*_params`, call `iface->Method(...)`, write API result to `params->_ret`, and return `0`.
  - `wow64_IVROverlay_IVROverlay_017_*` variants are compiled under `#if defined(__x86_64__) || defined(__aarch64__)`.
  - `PollNextOverlayEvent` marshals via `u_VREvent_t_1011`.
  - `SetOverlayFromFile` uses `vrclient_dos_to_unix_path` / `vrclient_free_path`.
- **Dependencies:** `unix_private.h` for interface/param structs and helper functions; OpenVR overlay ABI types; architecture-conditional wow64 support.
- **Integration role:** Part of Proton/Wine vrclient thunk layer mapping Windows-side caller memory layout to Unix OpenVR runtime calls.
- **Risks:**
  - Auto-generated file: manual edits are brittle and likely overwritten.
  - Size-marshalling behavior (`PollNextOverlayEvent` uses wrapper event size when `uncbVREvent` is nonzero) can hide caller-size mismatches.
  - Pointer-width conversion paths (notably wow64) are ABI-sensitive.
- **Study notes:** v017 includes `HandleControllerOverlayInteractionAsMouse`, which is useful as a version-diff marker against later interface wrappers.

### FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_018.cpp`
- **Purpose:** Same thunk pattern as v017, updated for OpenVR `IVROverlay` v018 ABI.
- **Important symbols/config:**
  - Standard `IVROverlay_IVROverlay_018_*` and conditional `wow64_*` forwarders.
  - `PollNextOverlayEvent` now marshals `u_VREvent_t_1016` (ABI/type evolution from v017).
  - `GetOverlayTexture` wow64 wrapper uses temporary `void *u_pNativeTextureHandle` for pointer-size-safe handoff.
  - Path conversion retained in `SetOverlayFromFile`.
- **Dependencies:** Same core dependencies as v017 (`unix_private.h`, generated param structs, OpenVR ABI types, wow64 gates).
- **Integration role:** Version-specific compatibility layer so apps targeting `IVROverlay_018` can call into Unix OpenVR through Proton.
- **Risks:**
  - Drift between generated struct definitions and runtime interface version can break calls silently.
  - No wrapper-level validation/null checking beyond minimal marshaling assumptions.
- **Study notes:** `HandleControllerOverlayInteractionAsMouse` present in v017 is absent here, indicating interface surface reduction/change between versions.

### FILE: `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_019.cpp`
- **Purpose:** Auto-generated bridge for `IVROverlay` v019 with same forwarding architecture.
- **Important symbols/config:**
  - `IVROverlay_IVROverlay_019_*` + conditional `wow64_*` wrappers.
  - `PollNextOverlayEvent` marshals `u_VREvent_t_1322` (further event ABI evolution).
  - `SetOverlayDualAnalogTransform` uses `pvCenter` (pointer form), unlike earlier `vCenter` naming in v017/v018 wrappers.
  - `SetOverlayFromFile` DOS→Unix path translation remains.
- **Dependencies:** Same generated ABI infrastructure from `unix_private.h`; OpenVR v019-specific struct/type layout.
- **Integration role:** Keeps binary compatibility for titles/runtime components bound to `IVROverlay_019` while sharing the same thunking mechanism.
- **Risks:**
  - Cross-version confusion is easy because files are near-identical but have subtle ABI-critical type/signature differences.
  - wow64 pointer marshalling remains a high-fragility area for regressions.
- **Study notes:** Key version-tracking anchors are event struct type (`1011`→`1016`→`1322`) and dual-analog transform parameter shape changes.

