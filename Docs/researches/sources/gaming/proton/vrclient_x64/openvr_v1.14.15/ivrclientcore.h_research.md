# Research: sources/gaming/proton/vrclient_x64/openvr_v1.14.15/ivrclientcore.h

Source group: `group-018274-ffbf435d4e45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.14.15/ivrclientcore.h`

### Purpose
Defines the core abstract client interface (`vr::IVRClientCore`) for `vrclient.dll` in OpenVR. It is the bootstrap/lifecycle entrypoint used to initialize VR runtime access, query interface compatibility, fetch versioned interfaces, and tear down runtime state.

### Important symbols / configuration
- `class IVRClientCore` (pure virtual): ABI contract for VR client core functions.
- `EVRInitError Init(EVRApplicationType eApplicationType, const char *pStartupInfo)`: startup with app-type and optional startup info.
- `void Cleanup()`: full shutdown, prepares `vrclient.dll` for unload.
- `EVRInitError IsInterfaceVersionValid(const char *pchInterfaceVersion)`: compatibility check for versioned interfaces.
- `void *GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError)`: generic interface loader by `Name_Version` string.
- `bool BIsHmdPresent()`: hardware presence probe, explicitly callable outside init/cleanup cycle.
- Error-string helpers:
  - `GetEnglishStringForHmdError(EVRInitError eError)`
  - `GetIDForVRInitError(EVRInitError eError)`
- Version constant: `IVRClientCore_Version = "IVRClientCore_003"` (critical for runtime interface negotiation).

### Dependencies
- Includes `openvr.h`, which provides:
  - `EVRInitError`
  - `EVRApplicationType`
  - namespace/type definitions used in signatures.
- Relies on dynamic runtime implementation in `vrclient.dll` (not present in this header).

### Integration role
- Serves as the top-level handshake boundary between consumer code (e.g., Proton/VR shim layers) and OpenVR runtime.
- Enables late binding of all other OpenVR interfaces through `GetGenericInterface`, making version-string correctness central to integration.
- Encapsulates runtime lifecycle ownership (`Init`/`Cleanup`) and supports early capability probing (`BIsHmdPresent`).

### Risks
- ABI/version mismatch risk if caller uses wrong interface/version strings (`IVRClientCore_003`, other interface names).
- Lifecycle misuse risk (calling runtime-dependent interfaces before successful `Init`, or forgetting `Cleanup`).
- Raw pointer API risk:
  - `const char *` inputs may be null/invalid if caller is careless.
  - `void *` return requires precise cast discipline.
- Error handling drift risk: helper error strings/IDs may be newer than API DLL, so callers must not hardcode stale mappings.
- Thread-safety guarantees are not stated in this header.

### Study notes
- Map where `IVRClientCore` is acquired in this repository (factory/export symbol lookup path).
- Track all `GetGenericInterface` requested names/versions to detect compatibility hotspots.
- Verify cleanup behavior in failure paths after partial initialization.
- Audit null-check and cast-safety patterns around `GetGenericInterface` and error helpers.

