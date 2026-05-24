# Research: sources/gaming/proton/vrclient_x64/openvr_v2.12.14/ivrclientcore.h

Source group: `group-018287-3b1d74adf508`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.12.14/ivrclientcore.h`

### Purpose
Defines the core client-facing VR runtime interface (`vr::IVRClientCore`) for `vrclient.dll` interaction in OpenVR. It is the bootstrap/lifecycle surface for initializing VR, querying interfaces, and shutting down cleanly.

### Important symbols / configuration
- `class vr::IVRClientCore`
  - Pure virtual API (no implementation here), so ABI and vtable order are significant.
- `Init(EVRApplicationType eApplicationType, const char *pStartupInfo) -> EVRInitError`
  - Entry point for runtime setup.
- `Cleanup()`
  - Teardown path; expected before unloading runtime/DLL.
- `IsInterfaceVersionValid(const char *pchInterfaceVersion) -> EVRInitError`
  - Version compatibility check for requested interfaces.
- `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`
  - Dynamic interface retrieval by name+version string.
- `BIsHmdPresent() -> bool`
  - Hardware presence check callable outside init lifecycle.
- `GetEnglishStringForHmdError(EVRInitError)` and `GetIDForVRInitError(EVRInitError)`
  - Error translation/symbol lookup likely sourced from runtime internals.
- `static const char * const IVRClientCore_Version = "IVRClientCore_003"`
  - Interface version token; key for ABI negotiation.

### Dependencies
- Direct include: `openvr.h`
- Depends on:
  - `vr::EVRInitError`
  - `vr::EVRApplicationType`
- Implicit runtime dependency on `vrclient.dll` implementation matching this interface version.

### Integration role
Acts as the gateway layer between callers (e.g., Proton/OpenVR consumers) and runtime-provided subsystem interfaces. Typical flow implied by API:
1. Optional hardware pre-check (`BIsHmdPresent`).
2. `Init(...)`.
3. `GetGenericInterface(...)` for specific subsystem APIs.
4. Use subsystem interfaces.
5. `Cleanup()` before unload/exit.

### Risks / edge cases
- ABI/version mismatch if `IVRClientCore_Version` or requested interface strings diverge.
- `void*` return from `GetGenericInterface` is type-unsafe; caller must cast correctly.
- Lifecycle misuse (calling subsystem methods before `Init`/after `Cleanup`) can cause undefined behavior.
- Error string pointer ownership/lifetime is unspecified in this header.
- Thread-safety/reentrancy guarantees are not documented here.

### Study notes
- This header is intentionally minimal and interface-only; behavior contracts must be confirmed in runtime docs/implementation.
- For compatibility research, focus on:
  - Changes to `IVRClientCore_*` version constants across OpenVR releases.
  - How `GetGenericInterface` names map to concrete interface headers in the same source tree.
  - Any Proton/Wine shims translating these calls across runtime boundaries.

