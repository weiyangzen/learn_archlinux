# Research: sources/gaming/proton/vrclient_x64/cppIVRExtendedDisplay_IVRExtendedDisplay_001.cpp

Source group: `group-018207-a9c05771e6d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_028.cpp`
- **Purpose:** Auto-generated thunk layer mapping `IVRCompositor_028` calls from Proton’s client side into Unix OpenVR interface methods.
- **Important symbols/configuration:** `IVRCompositor_IVRCompositor_028_*`, `wow64_IVRCompositor_IVRCompositor_028_*`, `u_IVRCompositor_IVRCompositor_028`, `u_Compositor_FrameTiming_251`, `#if defined(__x86_64__) || defined(__aarch64__)`.
- **Dependencies:** `unix_private.h`; generated params structs; path helpers `vrclient_dos_to_unix_path` / `vrclient_free_path`; OpenVR compositor types.
- **Integration role:** ABI bridge for tracking, pose fetch, frame timing, mirror textures (D3D11/GL), Vulkan extension query, timing mode, stage override, motion smoothing, benchmark/pose prediction APIs.
- **Risks:** wow64 marshalling is manual and repetitive; `GetFrameTimings` wow64 path uses a single local `u_Compositor_FrameTiming_251` while API accepts `nFrames`, which is a potential array-marshalling hazard; pointer/out-param correctness is critical.
- **Study notes:** Mostly pure pass-through; notable adaptations are path conversion in `SetStageOverride_Async` and temporary-copy marshalling for some structs/pointers.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRCompositor_IVRCompositor_029.cpp`
- **Purpose:** Same thunk pattern for compositor interface version `029`.
- **Important symbols/configuration:** `IVRCompositor_IVRCompositor_029_*`, wow64 counterparts, same arch guard and `NTSTATUS` returns.
- **Dependencies:** Same as `028` (generated params + Unix private helpers/types).
- **Integration role:** Maintains compatibility for newer/alternate compositor ABI version while preserving identical call surface in this file.
- **Risks:** Same marshalling risks as `028` (especially wow64 struct/pointer conversions and `GetFrameTimings` array semantics).
- **Study notes:** File is effectively parallel to `028`; versioned duplication suggests generator-driven API-version support strategy.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRControlPanel_IVRControlPanel_006.cpp`
- **Purpose:** Thunks for `IVRControlPanel_006`, with largely undocumented method names (`undoc1..undoc28`).
- **Important symbols/configuration:** `u_IVRControlPanel_IVRControlPanel_006`; method wrappers `*_undocN`; wow64 duplicates; path translation in `undoc23`/`undoc27`.
- **Dependencies:** `unix_private.h`; generated param structs; DOS→Unix path helpers.
- **Integration role:** Exposes control-panel functionality without semantic naming, likely preserving proprietary/undocumented OpenVR control APIs.
- **Risks:** Opaque API semantics reduce auditability; only signature-level correctness is visible; undocumented pointer/size params increase misuse risk.
- **Study notes:** Treat as ABI plumbing, not logic; reverse-engineering meaning requires interface definitions or runtime traces outside this file.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRDriverManager_IVRDriverManager_001.cpp`
- **Purpose:** Thin bridge for `IVRDriverManager_001`.
- **Important symbols/configuration:** `GetDriverCount`, `GetDriverName`, `GetDriverHandle`, `IsEnabled`; wow64 wrappers under arch guard.
- **Dependencies:** `unix_private.h`, generated params/interface struct.
- **Integration role:** Lets Windows-side OpenVR client enumerate/query driver state via Unix runtime.
- **Risks:** Low complexity; main risk is ABI mismatch in string/buffer handling for `GetDriverName`.
- **Study notes:** Clean example of minimal pass-through wrapper set.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRExtendedDisplay_IVRExtendedDisplay_001.cpp`
- **Purpose:** Bridge for extended-display queries.
- **Important symbols/configuration:** `GetWindowBounds`, `GetEyeOutputViewport`, `GetDXGIOutputInfo` + wow64 variants.
- **Dependencies:** `unix_private.h`, interface/params structs.
- **Integration role:** Provides display geometry/output mapping needed by VR mirror/desktop integration.
- **Risks:** Mostly pointer/out-param integrity; otherwise straightforward.
- **Study notes:** No path or complex struct conversions here.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRHeadsetView_IVRHeadsetView_001.cpp`
- **Purpose:** Thunks for headset-view control/query API.
- **Important symbols/configuration:** size/mode/cropping/blend/aspect methods; wow64 duplicates.
- **Dependencies:** `unix_private.h`, generated type/param definitions.
- **Integration role:** Controls spectator/headset view behavior from Windows client code.
- **Risks:** Setter/getter ABI drift across versions would break behavior silently; otherwise low complexity.
- **Study notes:** Pure forwarding layer with no data-shape adaptation.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRIOBuffer_IVRIOBuffer_001.cpp`
- **Purpose:** Bridge for IO buffer API v001.
- **Important symbols/configuration:** `Open`, `Close`, `Read`, `Write`, `PropertyContainer`; wow64 versions.
- **Dependencies:** `unix_private.h`; generated IO buffer params/types.
- **Integration role:** Exposes shared buffer-style communication primitives between VR subsystems/components.
- **Risks:** Handle lifetime and byte-count correctness are entirely delegated; wrapper does not validate.
- **Study notes:** Baseline version; useful reference before v002 additions.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRIOBuffer_IVRIOBuffer_002.cpp`
- **Purpose:** Same as v001 with one extra API.
- **Important symbols/configuration:** Adds `HasReaders` wrapper in addition to v001 methods.
- **Dependencies:** Same as v001.
- **Integration role:** Versioned extension to query read-side presence on a buffer handle.
- **Risks:** Same handle/memory risks as v001; version skew between 001/002 callers is key compatibility concern.
- **Study notes:** Diff vs v001 is small and easy to track (`HasReaders`).

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_003.cpp`
- **Purpose:** Thunk layer for earlier VR Input API (v003).
- **Important symbols/configuration:** manifest path conversion (`SetActionManifestPath`), action/source handle APIs, action state update, digital/analog/pose/skeletal reads, haptics, origin metadata/UI helpers.
- **Dependencies:** `unix_private.h`; path converters; marshalling structs like `u_InputDigitalActionData_t`, `u_InputAnalogActionData_t`, `u_InputPoseActionData_t`, `u_InputSkeletonActionData_t`, `u_InputOriginInfo_t`.
- **Integration role:** Core input plumbing from Windows app into Unix OpenVR input runtime.
- **Risks:** Manual struct copy-in/copy-out and size adaptation (`unActionDataSize` rewritten to local struct size when nonzero) can hide caller-size mismatches; skeletal compressed/decompressed paths are high ABI-sensitivity areas.
- **Study notes:** No `ulRestrictToDevice` in action-data reads yet; skeletal API shape differs materially from newer versions.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_004.cpp`
- **Purpose:** Input v004 bridge with expanded device-scoped APIs.
- **Important symbols/configuration:** many methods now include `ulRestrictToDevice`; skeletal uses `u_InputSkeletalActionData_t_1016`; adds bone-data compression/decompression forms tied to transform space/motion range.
- **Dependencies:** same base helpers + new versioned skeletal struct type.
- **Integration role:** Evolves input ABI to support per-device filtering and revised skeletal data contract.
- **Risks:** Versioned struct `*_1016` marshalling must match exact runtime layout; mixed old/new call signatures increase maintenance risk.
- **Study notes:** Compare to v003 for migration: similar flow, but device restriction and skeletal function signatures are major deltas.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_005.cpp`
- **Purpose:** Input v005 bridge adding richer skeletal introspection and localization options.
- **Important symbols/configuration:** new APIs `GetBoneCount`, `GetBoneHierarchy`, `GetBoneName`, `GetSkeletalReferenceTransforms`, `GetSkeletalTrackingLevel`, `GetSkeletalSummaryData`, `IsUsingLegacyInput`; `GetOriginLocalizedName` gains `unStringSectionsToInclude`; skeletal action data uses `u_InputSkeletalActionData_t_113b`.
- **Dependencies:** same core + versioned skeletal struct `*_113b`.
- **Integration role:** Supports advanced hand/skeleton querying and legacy-input detection for compatibility logic.
- **Risks:** Expanding API surface increases chance of version-incorrect dispatch; bone-array buffer sizing and index counts are caller-sensitive.
- **Study notes:** This version is a key step from “basic skeletal action state” to full skeletal metadata/control.

## FILE: `sources/gaming/proton/vrclient_x64/cppIVRInput_IVRInput_006.cpp`
- **Purpose:** Input v006 bridge, close to v005 with pose/timing refinements and summary typing.
- **Important symbols/configuration:** replaces single pose getter with `GetPoseActionDataRelativeToNow` and `GetPoseActionDataForNextFrame`; `GetSkeletalSummaryData` now includes `eSummaryType`; retains `IsUsingLegacyInput`.
- **Dependencies:** same as v005 (`*_113b` struct, path helpers, origin structs).
- **Integration role:** Aligns input ABI with frame-relative pose access and more explicit skeletal summary selection.
- **Risks:** Multiple near-identical input versions (003–006) raise regression risk in generator or dispatch tables; subtle signature differences are easy to mis-bind.
- **Study notes:** Best studied as incremental diff from v005; most methods unchanged, but pose and summary APIs are the meaningful version boundary.

