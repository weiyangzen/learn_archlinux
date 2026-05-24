# Research: sources/gaming/proton/vrclient_x64/openvr_v1.23.7/ivrclientcore.h

Source group: `group-018277-5fd1968d9723`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.23.7/ivrclientcore.h`

- **Purpose**
  - Defines the core abstract client interface (`vr::IVRClientCore`) for interacting with `vrclient.dll` in OpenVR.
  - Establishes lifecycle, interface discovery, hardware presence check, and init-error string/symbol lookup.

- **Important symbols / configuration**
  - `class IVRClientCore` (pure virtual): ABI contract that implementations must satisfy.
  - Lifecycle:
    - `Init(EVRApplicationType eApplicationType, const char *pStartupInfo)`
    - `Cleanup()`
  - Interface/version handling:
    - `IsInterfaceVersionValid(const char *pchInterfaceVersion)`
    - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError)`
  - Runtime checks/errors:
    - `BIsHmdPresent()`
    - `GetEnglishStringForHmdError(EVRInitError eError)`
    - `GetIDForVRInitError(EVRInitError eError)`
  - Version pin:
    - `static const char * const IVRClientCore_Version = "IVRClientCore_003";`

- **Dependencies**
  - Includes `openvr.h` for `EVRInitError`, `EVRApplicationType`, and broader OpenVR types.
  - Uses `namespace vr`; external consumers must align with OpenVR C++ ABI expectations.

- **Integration role**
  - Serves as the central entry point/dispatch surface for obtaining versioned OpenVR subsystem interfaces from `vrclient.dll`.
  - Likely used by loader or compatibility layers (e.g., Proton components) to initialize VR runtime and bind concrete interfaces dynamically.

- **Risks / compatibility concerns**
  - Strong ABI/version coupling: mismatch in `IVRClientCore_Version` or requested interface version strings can fail initialization/binding.
  - `void*` return from `GetGenericInterface` shifts type safety to callers; incorrect casts can cause undefined behavior.
  - Init/Cleanup ordering is critical; misuse may leak runtime state or leave DLL lifecycle inconsistent.
  - Error string/symbol functions may expose runtime-newer error identifiers than compile-time headers, requiring defensive handling.

- **Study notes**
  - Track how callers construct and validate `pchNameAndVersion` strings before `GetGenericInterface`.
  - Verify where `Init` is called relative to `BIsHmdPresent` (explicitly allowed pre-init).
  - Cross-check this header’s `_003` version against neighboring OpenVR headers/binaries to confirm interface-era alignment.

