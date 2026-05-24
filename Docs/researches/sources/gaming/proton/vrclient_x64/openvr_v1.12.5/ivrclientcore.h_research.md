# Research: sources/gaming/proton/vrclient_x64/openvr_v1.12.5/ivrclientcore.h

Source group: `group-018272-d472f9fe83fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.12.5/ivrclientcore.h`

### Purpose
Defines the core OpenVR client bootstrap interface (`vr::IVRClientCore`) used by `vrclient.dll` consumers to initialize VR runtime access, query interfaces, and perform teardown.

### Important symbols / configuration
- `class IVRClientCore`
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`: runtime initialization entry point.
  - `Cleanup()`: full vrclient shutdown/unload preparation.
  - `IsInterfaceVersionValid(const char*) -> EVRInitError`: version compatibility check.
  - `GetGenericInterface(const char*, EVRInitError*) -> void*`: dynamic interface fetch by name+version.
  - `BIsHmdPresent() -> bool`: hardware presence check usable without full init.
  - `GetEnglishStringForHmdError(EVRInitError) -> const char*`: runtime-provided human-readable error text.
  - `GetIDForVRInitError(EVRInitError) -> const char*`: runtime-provided symbolic error identifier.
- `static const char * const IVRClientCore_Version = "IVRClientCore_003";`
  - ABI/version handshake constant for this interface revision.

### Dependencies
- Direct include: `openvr.h`
- Uses OpenVR types:
  - `EVRInitError`
  - `EVRApplicationType`
- Assumes C++ vtable ABI compatibility with the provider implementation in `vrclient.dll`.

### Integration role
This is a root service locator and lifecycle manager for OpenVR client access:
- Call flow is typically `Init` -> `GetGenericInterface(...)` for subsystem interfaces -> `Cleanup`.
- Enables forward/backward compatibility checks via explicit version string and `IsInterfaceVersionValid`.
- Bridges older API DLLs with potentially newer runtime errors via string/ID methods served from `vrclient.dll`.

### Risks / pitfalls
- Raw `void*` interface retrieval is type-unsafe; wrong cast or wrong version string can cause crashes/UB.
- Strict lifecycle expectations: missing `Cleanup` may leak resources or leave runtime state inconsistent.
- Version skew risk between headers and runtime (`IVRClientCore_003` mismatch, unsupported interface names).
- String pointer ownership/lifetime is runtime-controlled; callers must not free returned pointers.
- Thread-safety expectations are not documented here; concurrent init/interface fetch may be unsafe depending on implementation.

### Study notes
- This header is purely abstract API surface (no implementation details).
- To understand real behavior, inspect:
  - OpenVR `openvr.h` error/application enums and interface naming conventions.
  - Call sites in Proton/SteamVR glue code that wrap `GetGenericInterface`.
  - Runtime-side version mapping and init error handling paths.

