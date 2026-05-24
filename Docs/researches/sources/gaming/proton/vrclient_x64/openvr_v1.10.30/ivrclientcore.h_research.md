# Research: sources/gaming/proton/vrclient_x64/openvr_v1.10.30/ivrclientcore.h

Source group: `group-018270-989a8afa550b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.10.30/ivrclientcore.h`

### Purpose
Defines the core client-facing VR runtime interface (`vr::IVRClientCore`) used to initialize, query, and tear down `vrclient.dll` functionality, plus a versioned interface identifier (`IVRClientCore_003`).

### Important symbols / configuration
- `class IVRClientCore` (pure virtual interface):
  - `Init(EVRApplicationType eApplicationType, const char *pStartupInfo)`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char *pchInterfaceVersion)`
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError)`
  - `BIsHmdPresent()`
  - `GetEnglishStringForHmdError(EVRInitError eError)`
  - `GetIDForVRInitError(EVRInitError eError)`
- `static const char * const IVRClientCore_Version = "IVRClientCore_003";`
  - Hard ABI/version contract key for interface lookup/compat checking.

### Dependencies
- Includes `openvr.h`, which supplies:
  - `EVRInitError`
  - `EVRApplicationType`
  - likely the interface naming/version ecosystem used by `GetGenericInterface`.

### Integration role
- Acts as the top-level broker for OpenVR client access:
  - lifecycle gate (`Init`/`Cleanup`)
  - interface discovery (`GetGenericInterface`)
  - compatibility validation (`IsInterfaceVersionValid`)
  - runtime capability probe (`BIsHmdPresent`) even outside initialized lifecycle.
- Error-string/id helpers suggest runtime-side error catalog may be newer than API headers, so callers can still surface meaningful diagnostics.

### Risks / gotchas
- ABI/version mismatch risk if caller expects a different `IVRClientCore_*` revision.
- Lifecycle misuse risk (calling interfaces before `Init` or after `Cleanup`) is implied but not enforced here.
- `GetGenericInterface` returns `void*`; type safety is entirely caller-managed.
- Raw C-string inputs/outputs require careful lifetime and null handling.
- Header only defines contract; behavior/thread-safety/ownership semantics are unspecified here.

### Study notes
- Next useful source targets:
  - implementation sites for `IVRClientCore_003`
  - callsites that cast `GetGenericInterface` results
  - handling paths for `EVRInitError` and application type selection.
- Validate whether Proton wrappers add compatibility shims around interface version checks.

