## `sources/gaming/proton/vrclient_x64/unix_private_generated.h` (chunk `58fc842af7af-00002-of-00004`)

### Purpose
This chunk is generated ABI glue for OpenVR/SteamVR in Proton’s `vrclient_x64` path. It declares:
- Versioned C++ interface vtables (`u_IVRSystem_*`, `u_IVRCompositor_*`, `u_IVROverlay_*`, `u_IVRInput_*`, etc.).
- Per-method bridge entrypoints returning `NTSTATUS`, plus `wow64_` variants for 32-bit caller compatibility.

### Important symbols / configuration
- **Versioned interfaces**: e.g. `IVRCompositor_027/028/029`, `IVRSystem_022/023/026`, `IVROverlay_025..028`, `IVRInput_011`.
- **Naming convention**:
  - `u_...` structs = interface layouts with exact method order/signatures.
  - `Interface_Version_Method(void *)` = generated dispatch thunk.
  - `wow64_Interface_Version_Method(void *)` = WOW64 marshalling thunk.
- **Feature evolution visible in signatures**:
  - Compositor adds `SubmitWithArrayIndex`, `GetSubmitTexture`, explicit timing, motion smoothing, stage override, benchmark/prediction IDs.
  - Input evolves with skeletal, dominant hand, binding UI, binding variant, eye-tracking.
  - Overlay evolves with `WaitFrameSync`, pre-curve pitch, subview overlay APIs.
- **Undocumented blocks**: `IVRControlPanel_006` and `IVRMailbox_001` use `undoc*` placeholders.

### Dependencies
- OpenVR type universe (`HmdMatrix*`, `TrackedDevicePose_t`, `VRTextureBounds_t`, `VREvent`, etc.).
- Windows/Wine syscall-style status handling (`NTSTATUS`) and WOW64 compatibility layer.
- Other generated type definitions in adjacent chunks/headers (many `u_*` structs referenced but not defined here).

### Integration role
This file is the contract layer between app-facing VR API versions and Proton/Wine runtime dispatch. It enables:
- Runtime selection of exact OpenVR interface version.
- Stable binary compatibility across SteamVR API revisions.
- Cross-arch call translation (`x64` and WOW64 thunking).

### Risks
- **ABI fragility**: vtable order/signature mismatch would silently break calls.
- **Version drift**: new SteamVR versions require regenerated bindings; stale entries cause missing/incorrect methods.
- **Undocumented methods**: `undoc*` functions are hard to validate and prone to behavioral regressions.
- **Marshalling hazards**: pointer-heavy signatures and packed structs increase crash/corruption risk, especially in `wow64_` paths.

### Study notes
- Treat this as generated source-of-truth for callable surface, not business logic.
- Compare interface versions side-by-side to map API deltas quickly.
- For debugging, map a failing runtime call to:
  1. interface version string resolved at runtime,
  2. corresponding thunk symbol,
  3. method index/order in the `u_*` struct.
- Prioritize verification of methods newly introduced in higher versions (`028/029`, `011`) and undocumented control/mailbox paths.
