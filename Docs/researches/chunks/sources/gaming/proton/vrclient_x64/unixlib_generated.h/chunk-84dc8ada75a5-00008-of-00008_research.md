## Chunk Notes: `sources/gaming/proton/vrclient_x64/unixlib_generated.h` (chunk `84dc8ada75a5-00008-of-00008`)

### Purpose
- This tail chunk appears to be the end of an auto-generated symbol list (likely an enum/table) for Unix-side VR bridge entrypoints.
- It enumerates callable wrappers for multiple OpenVR interface versions, then closes the declaration block and `extern "C"` guard.

### Important Symbols / Configuration
- `unix_IVRSystem_IVRSystem_015_*` through `unix_IVRSystem_IVRSystem_026_*`: versioned IVRSystem method wrappers.
- API evolution is visible in-symbol:
  - Added later: `GetArrayTrackedDeviceProperty` (from `019+`), `PollNextEventWithPoseAndOverlays` (`023+`), `ComputeDistortionSet` and eye-tracked foveation calls (`026`), `SetSDKVersion` (`026`).
- `unix_IVRTrackedCamera_IVRTrackedCamera_001_*` through `_006_*`: versioned camera interface wrappers.
  - Progression includes frame buffer APIs, texture interop (`D3D11`, `GL`), and tracking-space controls in `_006`.
- `#ifdef __cplusplus ... extern "C"` indicates C ABI exposure for C++ consumers.

### Dependencies
- Depends on OpenVR/SteamVR interface contracts (`IVRSystem`, `IVRTrackedCamera`) and their exact versioned method sets.
- Depends on generated-code pipeline consistency: symbol order/naming must match corresponding dispatch/handler code elsewhere.

### Integration Role
- Serves as ABI glue surface for Proton `vrclient_x64` Unix interop.
- Likely consumed by a dispatcher (index/function-pointer mapping) to route cross-boundary calls into correct interface-version handlers.

### Risks
- Order-sensitive generated lists can cause ABI breakage if producer/consumer disagree on symbol ordering.
- Version skew risk: missing or mis-versioned methods can silently misroute calls.
- Manual edits are fragile and likely overwritten by regeneration.
- Cross-API texture methods (`D3D11`/`GL`) raise platform-specific handling risk if dispatch stubs are inconsistent.

### Study Notes
- Verify this list against the generator source and the runtime dispatch switch/table to confirm 1:1 ordering.
- Check where interface version negotiation occurs; this list alone does not show selection logic.
- Focus regression checks on newest deltas (`IVRSystem_026`, `IVRTrackedCamera_006`) since they add nontrivial capabilities (foveation, tracking-space, texture paths).
