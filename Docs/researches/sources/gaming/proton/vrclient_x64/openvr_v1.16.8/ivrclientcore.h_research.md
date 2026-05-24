# Research: sources/gaming/proton/vrclient_x64/openvr_v1.16.8/ivrclientcore.h

Source group: `group-018275-d63957f6f94c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.16.8/ivrclientcore.h`

### Purpose
Defines the core abstract client interface (`vr::IVRClientCore`) used to initialize, query, and shut down VR client functionality, plus fetch versioned sub-interfaces from `vrclient.dll`.

### Important symbols / configuration
- `class IVRClientCore` (pure virtual):
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char *pchInterfaceVersion) -> EVRInitError`
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`
  - `BIsHmdPresent() -> bool`
  - `GetEnglishStringForHmdError(EVRInitError) -> const char *`
  - `GetIDForVRInitError(EVRInitError) -> const char *`
- Version string constant:
  - `IVRClientCore_Version = "IVRClientCore_003"`  
  This is the interface ABI/version contract selector.

### Dependencies
- Includes `openvr.h`.
- Uses `vr::EVRApplicationType` and `vr::EVRInitError` from OpenVR API types.
- Implicit runtime dependency on `vrclient.dll` (per comments and API semantics).

### Integration role
Acts as the top-level gateway for consumers (e.g., loader/runtime glue) to:
1. Initialize VR subsystem with application type.
2. Validate and retrieve specific interface implementations by name/version.
3. Check HMD presence outside full init.
4. Map init errors to string/symbol IDs.
5. Perform explicit teardown before DLL unload.

### Risks / gotchas
- `GetGenericInterface` returns `void*`; caller-side cast/version mismatch risk is high if `pchNameAndVersion` is wrong.
- Explicit `Init`/`Cleanup` lifecycle implies ordering hazards (double init, missing cleanup).
- Error string/symbol pointers are owned by runtime; lifetime/thread-safety not specified here.
- Version pin (`IVRClientCore_003`) suggests ABI sensitivity across OpenVR runtime versions.

### Study notes
- Track where `IVRClientCore_Version` is consumed to understand interface negotiation path.
- Correlate `EVRInitError` handling with higher-level fallback behavior (especially Proton/VR startup flow).
- Inspect caller wrappers for safe casting and centralized lifecycle guards around `Init`/`Cleanup`.

