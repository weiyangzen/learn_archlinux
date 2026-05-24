# Research: sources/gaming/proton/vrclient_x64/openvr_v2.0.10/ivrclientcore.h

Source group: `group-018286-6209c7bd25ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.0.10/ivrclientcore.h`

### Purpose
Defines the core OpenVR client bootstrap/teardown interface (`vr::IVRClientCore`) used by consumers to initialize `vrclient.dll`, query interface availability, fetch typed interfaces indirectly, and translate init errors.

### Important symbols and configuration
- `class vr::IVRClientCore`
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char *pchInterfaceVersion) -> EVRInitError`
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`
  - `BIsHmdPresent() -> bool`
  - `GetEnglishStringForHmdError(EVRInitError) -> const char *`
  - `GetIDForVRInitError(EVRInitError) -> const char *`
- Interface version constant:
  - `IVRClientCore_Version = "IVRClientCore_003"`  
  This string is critical for ABI/interface negotiation.

### Dependencies
- Includes `openvr.h`, which supplies:
  - `EVRInitError`
  - `EVRApplicationType`
  - OpenVR versioned interface naming conventions.
- Runtime dependency implied by comments/API shape: `vrclient.dll` export surface and versioned interfaces.

### Integration role
- Acts as the entrypoint contract between loader/client code and OpenVR runtime.
- Supports late-binding of subsystem interfaces via `GetGenericInterface`, enabling versioned plugin-style interface retrieval.
- Allows limited pre-init capability (`BIsHmdPresent`) for hardware presence checks before full runtime init.

### Risks / caveats
- `GetGenericInterface` returns raw `void *`: caller-side casting errors can cause UB/crashes.
- Strict version-string matching (`IVRClientCore_003`, plus other requested interface strings) can fail across runtime/header mismatches.
- Lifecycle misuse risk: calling retrieved interfaces after `Cleanup()` likely invalid.
- Error string/symbol methods return internal runtime text/IDs; localization and stability are not guaranteed beyond documented behavior.

### Study notes
- This header is interface-only (no implementation); behavior details depend on actual `vrclient.dll`.
- For deeper understanding, correlate with:
  - `openvr.h` definitions of `EVRInitError`/`EVRApplicationType`
  - codepaths that call `VR_Init`/`VR_GetGenericInterface` equivalents
  - any Proton shim layer mapping these calls into Wine/SteamVR runtime boundaries.

