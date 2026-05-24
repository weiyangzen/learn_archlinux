# Research: sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_006.cpp

Source group: `group-018209-b9a407a28e6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_004.cpp`
- **Purpose**: Auto-generated thunk layer for `IVROverlay` v004. Each `NTSTATUS ...(... void *args)` unpacks a params struct, casts `u_iface`, calls the Unix-side C++ method, writes `params->_ret`, and returns `0`.
- **Important symbols/config**:
  - `u_IVROverlay_IVROverlay_004`
  - per-method params structs (`IVROverlay_IVROverlay_004_*_params`)
  - `wow64_*` variants behind `#if defined(__x86_64__) || defined(__aarch64__)`
  - `u_VREvent_t_097` for `PollNextOverlayEvent`
  - DOS/Unix path bridge in `SetOverlayFromFile`: `vrclient_dos_to_unix_path` + `vrclient_free_path`
- **Dependencies**: `unix_private.h` (interface/struct definitions + helper utilities), NT status ABI, OpenVR overlay method signatures.
- **Integration role**: Compatibility bridge between Windows-side call marshaling and Unix OpenVR runtime in Proton’s VR client.
- **Risks**:
  - ABI/layout mismatch between params structs and real interface version can corrupt calls.
  - `NTSTATUS` always `0`; real failure is only in `_ret`, so caller must read `_ret` correctly.
  - Event struct version lock (`u_VREvent_t_097`) is brittle across interface revisions.
- **Study notes**: v004 is the baseline feature set (overlay lifecycle, transforms, visibility, dashboard, texture/file/raw input), without later keyboard/gamepad focus additions.

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_005.cpp`
- **Purpose**: Same generated thunk pattern for `IVROverlay` v005.
- **Important symbols/config**:
  - `u_IVROverlay_IVROverlay_005`
  - `u_VREvent_t_0910` in `PollNextOverlayEvent`
  - Newer methods visible vs v004:
    - `IsFocusOverlay`
    - `ShowKeyboard`, `GetKeyboardText`, `HideKeyboard`
- **Dependencies**: same core dependency set as v004; adds keyboard-related enum/value marshaling through params structs.
- **Integration role**: Keeps older/newer app binaries working by binding explicitly to v005 ABI and method list.
- **Risks**:
  - Keyboard API shape/version drift (later versions change signatures).
  - Struct/version mismatch risk increases with added methods.
- **Study notes**: v005 introduces focus + keyboard support while preserving the same wrapper mechanics and wow64 duplication model.

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_006.cpp`
- **Purpose**: Generated thunk layer for `IVROverlay` v006 with additional input/focus/navigation APIs.
- **Important symbols/config**:
  - `u_IVROverlay_IVROverlay_006`
  - `u_VREvent_t_0911`
  - Additions vs v005:
    - `IsHoverTargetOverlay`
    - `GetGamepadFocusOverlay`, `SetGamepadFocusOverlay`
    - `SetOverlayNeighbor`, `MoveGamepadFocusToNeighbor`
    - `ShowKeyboard` signature includes `uUserValue`
    - `ShowKeyboardForOverlay` added
- **Dependencies**: same as earlier versions; expanded params structs for new gamepad/keyboard fields.
- **Integration role**: Marshals richer overlay interaction semantics (hover/gamepad focus/neighbors) across the Windows-to-Unix boundary.
- **Risks**:
  - More stateful input-navigation calls increase chance of subtle behavior mismatch if caller/runtime expect different semantics.
  - Signature evolution (`ShowKeyboard`) makes cross-version confusion likely if wrong interface vtable is bound.
- **Study notes**: v006 is a substantial input UX expansion point; compare directly with v005/v007 to map API churn.

### `sources/gaming/proton/vrclient_x64/cppIVROverlay_IVROverlay_007.cpp`
- **Purpose**: Generated wrappers for `IVROverlay` v007, continuing v006-era input model with texture color-space controls.
- **Important symbols/config**:
  - `u_IVROverlay_IVROverlay_007`
  - `u_VREvent_t_0912`
  - Notable methods:
    - `SetOverlayTextureColorSpace`, `GetOverlayTextureColorSpace` (new here)
    - retains `ShowKeyboard(..., uUserValue)` and `ShowKeyboardForOverlay(...)`
    - retains hover/gamepad focus/neighbor APIs
  - `SetOverlayFromFile` still performs DOS→Unix path conversion/free.
- **Dependencies**: same generated ABI stack; now also relies on color-space enum compatibility.
- **Integration role**: Version-pinned bridge for apps expecting v007 texture/color-space and newer keyboard/focus behaviors.
- **Risks**:
  - Color-space enum mismatch can cause rendering/visual correctness issues.
  - As with all these files, manual edits are unsafe (auto-generated, high drift risk).
- **Study notes**: v007 appears to refine rendering controls (color space) while preserving v006 interaction model; event struct version bumps again, reinforcing strict ABI coupling.

