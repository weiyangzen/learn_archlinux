# Research: sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_022.cpp

Source group: `group-018213-1cfcba227471`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_020.cpp`

- **Purpose**
  - Auto-generated thunk layer for OpenVR `IVROverlay` interface version `020`.
  - Bridges call arguments from Proton/Wine syscall-style marshaling (`void *args`) to native Unix-side C++ interface calls.

- **Important symbols / configuration**
  - Entry points: `NTSTATUS IVROverlay_IVROverlay_020_*`.
  - Cross-arch wrappers: `wow64_IVROverlay_IVROverlay_020_*` under `#if defined(__x86_64__) || defined(__aarch64__)`.
  - Interface type: `u_IVROverlay_IVROverlay_020`.
  - Uses `_ret` in params struct for real OpenVR return values; function `NTSTATUS` itself always returns `0`.
  - Special marshaling spots:
    - `PollNextOverlayEvent`: copies through `u_VREvent_t_1322`.
    - `SetOverlayFromFile`: DOS path -> Unix path via `vrclient_dos_to_unix_path` and `vrclient_free_path`.
    - `GetOverlayTexture` (wow64): temporary `void *u_pNativeTextureHandle` for pointer-size handling.

- **Dependencies**
  - `unix_private.h` for param structs, interface declarations, helper conversion functions.
  - Underlying OpenVR runtime implementation behind `iface->...` methods.

- **Integration role**
  - Sits in the ABI boundary between Windows game code and Unix OpenVR backend.
  - Preserves API version-specific surface (includes features like gamepad focus neighbors and auto-curve distance APIs in this version).

- **Risks**
  - ABI drift risk: if param structs or `u_VREvent_t_1322` layout diverge from runtime expectations.
  - Event marshaling uses fixed internal event size when `uncbVREvent` is nonzero; caller-provided size is not propagated directly.
  - Auto-generated file: manual fixes will be overwritten.
  - Path conversion correctness/lifetime bugs would affect file-backed overlay loading.

- **Study notes**
  - Good reference for legacy `IVROverlay_020` API shape (contains `SetOverlayAutoCurveDistanceRangeInMeters`, gamepad-focus navigation APIs).
  - Pattern is highly repetitive; compare with newer versions to track interface evolution, not implementation behavior.


## `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_021.cpp`

- **Purpose**
  - Auto-generated thunk layer for `IVROverlay` version `021`, same boundary role as v020.

- **Important symbols / configuration**
  - Entry points: `IVROverlay_IVROverlay_021_*` and `wow64_..._021_*`.
  - Interface type: `u_IVROverlay_IVROverlay_021`.
  - Same return convention: `_ret` carries API result; thunk returns `NTSTATUS 0`.
  - Same special handling patterns:
    - `PollNextOverlayEvent` with `u_VREvent_t_1322`.
    - `SetOverlayFromFile` DOS->Unix path conversion.
    - wow64 `GetOverlayTexture` pointer bridge.

- **Dependencies**
  - Same dependency surface as v020 (`unix_private.h`, Unix-side OpenVR iface impl).

- **Integration role**
  - Versioned dispatch layer ensuring callers linked against `IVROverlay_021` get matching method set and ABI marshaling.
  - Maintains compatibility while API surface shifts from v020.

- **Risks**
  - Same ABI/marshaling risks as v020.
  - Version skew risk if caller/runtime disagree on `021` symbols or struct layouts.

- **Study notes**
  - Key API delta vs v020: uses `SetOverlayCurvature` / `GetOverlayCurvature` (replacing auto-curve distance pair).
  - Gamepad-focus neighbor methods present in v020 are absent here, indicating interface pruning/change.
  - Useful as a midpoint in overlay API evolution before v022 cursor/haptics additions.


## `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_022.cpp`

- **Purpose**
  - Auto-generated thunk layer for `IVROverlay` version `022`.

- **Important symbols / configuration**
  - Entry points: `IVROverlay_IVROverlay_022_*` plus wow64 variants.
  - Interface type: `u_IVROverlay_IVROverlay_022`.
  - Same thunk contract (`_ret` stores API result; `NTSTATUS` return is always `0`).
  - Added/changed API coverage in this version includes:
    - Cursor transform/control: `SetOverlayTransformCursor`, `GetOverlayTransformCursor`, `SetOverlayCursor`, cursor position override/clear.
    - Haptics: `TriggerLaserMouseHapticVibration`.
    - `SetOverlayRaw` parameter uses `unBytesPerPixel` (earlier versions used `unDepth` naming).
  - Same special marshaling points as earlier versions (`PollNextOverlayEvent`, path conversion, wow64 texture handle bridging).

- **Dependencies**
  - Same core dependencies (`unix_private.h`, runtime iface implementation, path helpers).

- **Integration role**
  - Latest of the three shown versioned overlay bridges; captures expanded interaction model (cursor + haptics) while preserving ABI bridge mechanics.

- **Risks**
  - All prior marshaling/ABI risks still apply.
  - Additional cursor/hotspot/haptic APIs increase sensitivity to struct/enum layout mismatches across boundary.
  - Parameter semantic changes (`unBytesPerPixel`) can cause subtle behavior regressions if callers assume prior meaning.

- **Study notes**
  - Primary value is API-diff study across versions: v022 extends interactivity compared with v021.
  - For debugging runtime issues, focus on the few non-trivial wrappers (`PollNextOverlayEvent`, `SetOverlayFromFile`, wow64 `GetOverlayTexture`) since most methods are direct pass-throughs.

