# Research: sources/gaming/proton/vrclient_x64/openvr_v1.11.11/ivrclientcore.h

Source group: `group-018271-e2e755d7f15a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.11.11/ivrclientcore.h`

### Purpose
Defines the core OpenVR client interface (`vr::IVRClientCore`) used to initialize, query, and tear down access to `vrclient.dll` functionality. It is an abstract API contract (pure virtual class), not an implementation.

### Important Symbols / Configuration
- `class vr::IVRClientCore`
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`: startup entrypoint.
  - `Cleanup()`: shutdown/unload preparation.
  - `IsInterfaceVersionValid(const char *) -> EVRInitError`: runtime version compatibility check.
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`: interface lookup by versioned name.
  - `BIsHmdPresent() -> bool`: hardware presence check usable outside init/cleanup.
  - `GetEnglishStringForHmdError(EVRInitError) -> const char *`: human-readable error text.
  - `GetIDForVRInitError(EVRInitError) -> const char *`: symbolic error ID string.
- `static const char * const IVRClientCore_Version = "IVRClientCore_003";`
  - Hard version contract for this interface definition.

### Dependencies
- Includes `openvr.h`.
- Uses OpenVR types from that header:
  - `EVRInitError`
  - `EVRApplicationType`
- Assumes dynamic interop with `vrclient.dll` (not defined here, implied by comments/API semantics).

### Integration Role
- Serves as a thin ABI-facing root interface for higher-level VR subsystem access.
- `GetGenericInterface` suggests plugin-style retrieval of concrete subsystem interfaces by string version keys.
- Version constant and `IsInterfaceVersionValid` provide defensive compatibility gates between caller and runtime DLL.

### Risks / Constraints
- Raw pointers and C-style strings (`const char*`, `void*`) increase misuse risk (bad casts, lifetime ambiguity).
- ABI/version mismatch risk if caller assumes wrong interface revision.
- `Cleanup` ordering/lifecycle correctness is critical for unload safety.
- Error translation methods may return strings newer than API DLL, so callers must not hardcode complete error catalogs.

### Study Notes
- This file is contract-only; implementation behavior and ownership rules are external.
- For downstream analysis, pair with:
  - `openvr.h` (type/enums definitions)
  - call sites that cast `GetGenericInterface` results
  - any loader logic managing init/cleanup and interface-version checks.

