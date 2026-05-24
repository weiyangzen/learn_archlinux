# Research: sources/gaming/proton/vrclient_x64/openvr_v2.7.1/ivrclientcore.h

Source group: `group-018291-3766c29e1e22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.7.1/ivrclientcore.h`

### Purpose
Defines the core OpenVR client interface (`vr::IVRClientCore`) used to bootstrap, query, and tear down VR runtime access from `vrclient.dll`. It is the low-level entry point for obtaining versioned OpenVR subsystem interfaces.

### Important symbols / configuration
- `class IVRClientCore` (pure virtual interface):
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char *pchInterfaceVersion) -> EVRInitError`
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`
  - `BIsHmdPresent() -> bool`
  - `GetEnglishStringForHmdError(EVRInitError) -> const char *`
  - `GetIDForVRInitError(EVRInitError) -> const char *`
- Version gate constant:
  - `IVRClientCore_Version = "IVRClientCore_003"`  
  Consumers must request this exact interface version for ABI compatibility.

### Dependencies
- Includes `openvr.h`.
- Depends on OpenVR enums/types:
  - `EVRInitError`
  - `EVRApplicationType`
- Uses C-style strings and untyped `void*` for dynamic interface retrieval.

### Integration role
- Serves as the runtime handshake layer between app/proton-side code and Valve’s `vrclient.dll`.
- Typical flow:
  1. `Init(...)`
  2. `GetGenericInterface(...)` for specific subsystem APIs (compositor, system, input, etc.)
  3. Optional presence/version checks
  4. `Cleanup()` before unload.
- `BIsHmdPresent()` is explicitly usable outside init/cleanup lifecycle, supporting preflight hardware detection.

### Risks / gotchas
- ABI/version mismatch risk if requested interface string differs from supported version (`_003`).
- `GetGenericInterface` returns `void*`; incorrect cast or wrong version string can cause runtime failures.
- Lifecycle misuse (calling interfaces before `Init` or after `Cleanup`) can cause undefined behavior.
- Error text/symbol APIs return pointers owned by runtime; caller ownership/lifetime is not documented here.
- Thread-safety expectations are not specified in this header.

### Study notes
- This header is intentionally minimal: contract-only, no implementation detail.
- It reflects OpenVR’s versioned-interface pattern rather than static linking to concrete classes.
- For deeper behavior, pair with `openvr.h` interface version strings and any loader/bridge code that calls `GetGenericInterface`.

