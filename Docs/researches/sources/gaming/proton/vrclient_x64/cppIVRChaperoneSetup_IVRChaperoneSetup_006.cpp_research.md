# Research: sources/gaming/proton/vrclient_x64/cppIVRChaperoneSetup_IVRChaperoneSetup_006.cpp

Source group: `group-018204-4b78a902e1a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/cppIVRChaperoneSetup_IVRChaperoneSetup_005.cpp`
- **Purpose:** Auto-generated thunk layer mapping `IVRChaperoneSetup_005` calls from marshaled param structs to `u_IVRChaperoneSetup_IVRChaperoneSetup_005` methods.
- **Important symbols/config:** `NTSTATUS ..._params`, `params->u_iface`, `_ret` for return-bearing methods; dual entrypoints (`normal` + `wow64_...`) behind `#if defined(__x86_64__) || defined(__aarch64__)`.
- **Dependencies:** `unix_private.h` for interface/param/type definitions; ABI relies on generated `*_params` layouts.
- **Integration role:** Bridge for room/chaperone editing API: working copy commit/revert, play area, collision/physical bounds, seated/standing transforms, live export/import.
- **Risks:** No local validation of pointers/counts; wrappers always `return 0` (transport success vs API failure split into `_ret`); drift-sensitive ABI if generated structs/interface signatures diverge.
- **Study notes:** Version 005 includes collision tag and physical bounds functions (`Set/Get...TagsInfo`, `Set/Get...PhysicalBoundsInfo`) not consistently present in later setup versions.

### `sources/gaming/proton/vrclient_x64/cppIVRChaperoneSetup_IVRChaperoneSetup_006.cpp`
- **Purpose:** Same generated dispatch pattern for `IVRChaperoneSetup_006`.
- **Important symbols/config:** Same `params`/`u_iface`/`_ret` contract; arch-gated wow64 shims.
- **Dependencies:** `unix_private.h`; generated version-specific param structs.
- **Integration role:** Chaperone setup lifecycle + geometry editing + buffer import/export for API v006.
- **Risks:** Same unchecked pointer/count forwarding and split error semantics.
- **Study notes:** v006 adds UX/setup-facing calls (`ShowWorkingSetPreview`, `HideWorkingSetPreview`, `RoomSetupStarting`) and `SetWorkingPerimeter`; compared to v005 snippet, tag/physical-bounds methods are absent here.

### `sources/gaming/proton/vrclient_x64/cppIVRChaperone_IVRChaperone_002.cpp`
- **Purpose:** Wrapper dispatch for older `IVRChaperone_002`.
- **Important symbols/config:** `GetSoftBoundsInfo`, `GetHardBoundsInfo`, `GetSeatedBoundsInfo`, scene/bounds visibility controls.
- **Dependencies:** `unix_private.h`, generated interface/params.
- **Integration role:** Runtime read/control of calibration and bounds rendering for legacy OpenVR apps.
- **Risks:** Raw pointer forwarding for bounds buffers; no guardrails in thunk.
- **Study notes:** `GetBoundsColor` signature is older (no fade-distance/camera-color outputs).

### `sources/gaming/proton/vrclient_x64/cppIVRChaperone_IVRChaperone_003.cpp`
- **Purpose:** Dispatch layer for `IVRChaperone_003`.
- **Important symbols/config:** `GetPlayAreaSize/Rect` replaces older soft/hard/seated bounds access; expanded `GetBoundsColor(..., flCollisionBoundsFadeDistance, pOutputCameraColor)`.
- **Dependencies:** Generated ABI types via `unix_private.h`.
- **Integration role:** Mid-version runtime chaperone API surface.
- **Risks:** Same unchecked pass-through; version mismatch risks on struct/signature evolution.
- **Study notes:** API shifts from detailed bounds structures toward play-area-centric queries.

### `sources/gaming/proton/vrclient_x64/cppIVRChaperone_IVRChaperone_004.cpp`
- **Purpose:** Dispatch wrapper for `IVRChaperone_004`.
- **Important symbols/config:** Same as v003 plus `ResetZeroPose(eTrackingUniverseOrigin)`.
- **Dependencies:** `unix_private.h`, generated params.
- **Integration role:** Adds runtime origin-reset control in chaperone interface evolution.
- **Risks:** Reset call is blindly forwarded; caller-side correctness of origin enum is critical.
- **Study notes:** v004 appears incremental over v003 with a single behavior extension.

### `sources/gaming/proton/vrclient_x64/cppIVRClientCore_IVRClientCore_002.cpp`
- **Purpose:** Generated bridge for `IVRClientCore_002` core lifecycle/interface lookup.
- **Important symbols/config:** `Cleanup`, `IsInterfaceVersionValid`, `GetGenericInterface`, `BIsHmdPresent`, error-string/id helpers.
- **Dependencies:** `unix_private.h`; interface pointer in `params->u_iface`.
- **Integration role:** Entry path for obtaining versioned VR interfaces and mapping init errors for apps.
- **Risks:** Incorrect interface-version strings propagate to runtime failures; wrapper does no sanitization.
- **Study notes:** Clean, minimal control-plane API; all functional errors come back via `_ret`/out params.

### `sources/gaming/proton/vrclient_x64/cppIVRClientCore_IVRClientCore_003.cpp`
- **Purpose:** Same thunk pattern for `IVRClientCore_003`.
- **Important symbols/config:** In provided code, method surface matches v002 exactly.
- **Dependencies:** Same generated definitions in `unix_private.h`.
- **Integration role:** Maintains compatibility for next interface version without visible API delta here.
- **Risks:** Duplicate wrapper bodies increase maintenance cost if generator or ABI changes are inconsistent.
- **Study notes:** This file is effectively a version alias at wrapper level.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_005.cpp`
- **Purpose:** Large dispatch surface for early compositor API v005.
- **Important symbols/config:** Includes rendering submit flow, overlays, focus/fullscreen control, tracking-space control; path conversion in `SetOverlayFromFile` via `vrclient_dos_to_unix_path`/`vrclient_free_path`; frame timing marshaled through `u_Compositor_FrameTiming_090`.
- **Dependencies:** `unix_private.h`, path conversion helpers, generated timing struct aliases.
- **Integration role:** Bridges app compositor calls, including legacy overlay pipeline, into Unix-side runtime.
- **Risks:** Many pointer-bearing calls (textures, overlays, raw buffers) are unvalidated; path conversion failure handling is not explicit.
- **Study notes:** v005 is overlay-heavy; later versions trim/reshape this surface significantly.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_006.cpp`
- **Purpose:** Compositor v006 wrapper set.
- **Important symbols/config:** `WaitGetPoses` now returns `_ret` and takes render+game arrays; `Submit` returns `_ret`; timing uses `u_Compositor_FrameTiming_090`; adds `GetCurrentSceneFocusProcess` and `CanRenderScene`.
- **Dependencies:** Generated ABI via `unix_private.h`.
- **Integration role:** Transition to richer status-returning compositor semantics.
- **Risks:** Behavioral changes vs v005 (return values now meaningful) can break callers if wrong version thunk is selected.
- **Study notes:** Overlay-specific methods present in v005 are absent here.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_007.cpp`
- **Purpose:** Compositor v007 thunk layer.
- **Important symbols/config:** `Submit` signature adds `eTextureType`; frame timing marshaling upgraded to `u_Compositor_FrameTiming_093`.
- **Dependencies:** `unix_private.h`, generated timing/version structs.
- **Integration role:** Compatibility bridge for texture-type-aware submit API.
- **Risks:** Texture type enum mismatch is a high-impact ABI risk.
- **Study notes:** Otherwise close to v006 surface.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_008.cpp`
- **Purpose:** Compositor v008 dispatch set.
- **Important symbols/config:** Timing struct `u_Compositor_FrameTiming_0911`; includes mirror window controls, dump images, frame-time remaining, last-frame renderer; includes `ClearSkyboxOverride`.
- **Dependencies:** `unix_private.h` generated declarations.
- **Integration role:** Expands compositor diagnostics/UX controls.
- **Risks:** Operational controls (mirror/dump) are forwarded without policy checks; potential abuse if exposed broadly.
- **Study notes:** No `Submit` wrapper appears in this snippet, indicating API reorganization in this versioned interface set.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_009.cpp`
- **Purpose:** Compositor v009 wrappers.
- **Important symbols/config:** Similar to v008 plus `IsMirrorWindowVisible`; timing uses `u_Compositor_FrameTiming_0913`.
- **Dependencies:** Same generated infrastructure.
- **Integration role:** Maintains compositor control/telemetry API for newer runtime contracts.
- **Risks:** Same unchecked pointer/count forwarding in pose/timing methods.
- **Study notes:** Function set is stable relative to v008 with small telemetry additions.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_010.cpp`
- **Purpose:** Compositor v010 thunk layer.
- **Important symbols/config:** Same general surface as v009; timing type bumps to `u_Compositor_FrameTiming_0914`.
- **Dependencies:** `unix_private.h` and versioned timing ABI.
- **Integration role:** Version continuity wrapper with timing-struct evolution.
- **Risks:** Struct-version drift remains primary compatibility hazard.
- **Study notes:** Mostly mechanical version uplift.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_011.cpp`
- **Purpose:** Compositor v011 wrappers.
- **Important symbols/config:** Non-wow64 `GetFrameTiming` directly forwards `params->pTiming`; wow64 path still performs explicit conversion with `u_Compositor_FrameTiming_0915`.
- **Dependencies:** `unix_private.h`, wow64 conversion structs.
- **Integration role:** Next compositor version bridge with mixed timing-marshaling strategy.
- **Risks:** Asymmetric native vs wow64 timing handling is a key audit point; could hide ABI/layout assumptions.
- **Study notes:** Feature surface remains close to v010; main notable delta is timing marshaling behavior.

### `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_012.cpp`
- **Purpose:** Compositor v012 wrapper set.
- **Important symbols/config:** Adds `GetLastPoseForTrackedDeviceIndex` and `ShouldAppRenderWithLowResources`; `GetFrameTiming` direct pass in native path, wow64 conversion retained.
- **Dependencies:** `unix_private.h`, versioned pose/timing structs.
- **Integration role:** Extends pose query granularity and runtime resource-hinting for apps.
- **Risks:** Device-indexed pose lookup relies on caller-provided indices/pointers with no local checks.
- **Study notes:** v012 is an incremental extension over v011, continuing mixed native/wow64 timing-marshaling pattern.

