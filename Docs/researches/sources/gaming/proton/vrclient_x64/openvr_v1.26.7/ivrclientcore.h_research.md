# Research: sources/gaming/proton/vrclient_x64/openvr_v1.26.7/ivrclientcore.h

Source group: `group-018278-5e2a41a5f811`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.26.7/ivrclientcore.h`

### Purpose
Defines the `vr::IVRClientCore` abstract interface for the OpenVR client core lifecycle and interface access layer in `vrclient.dll`. It is the central entrypoint for init/teardown and dynamic interface retrieval.

### Important symbols / configuration
- `class IVRClientCore` (pure virtual):
  - `Init(EVRApplicationType, const char *pStartupInfo) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char *pchInterfaceVersion) -> EVRInitError`
  - `GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError) -> void *`
  - `BIsHmdPresent() -> bool`
  - `GetEnglishStringForHmdError(EVRInitError) -> const char *`
  - `GetIDForVRInitError(EVRInitError) -> const char *`
- Version token:
  - `IVRClientCore_Version = "IVRClientCore_003"`

### Dependencies
- Direct include: `openvr.h`
- Type dependencies from `vr` namespace:
  - `EVRInitError`
  - `EVRApplicationType`

### Integration role
- Serves as compatibility boundary between caller code and `vrclient.dll`.
- Supports runtime version negotiation (`IsInterfaceVersionValid`) and late-bound interface lookup (`GetGenericInterface`), which is key for cross-version/OpenVR ABI handling in Proton-related integration.
- Exposes error-string helpers that may be newer than API-side enums/strings, reducing mismatch issues between loader and runtime.

### Risks / pitfalls
- `GetGenericInterface` returns `void*`: caller must cast correctly; type/version mismatch can cause undefined behavior.
- Strict lifecycle expectations: `Init`/`Cleanup` misuse may leak or leave runtime in invalid state.
- Version string lock (`IVRClientCore_003`): hardcoded version drift can break compatibility if runtime changes.
- Raw `const char *` inputs/outputs imply ownership/lifetime sensitivity (especially returned error strings).

### Study notes
- This header is interface-only; no implementation behavior or threading guarantees are visible here.
- To understand actual runtime semantics, inspect:
  - concrete implementation/provider of `IVRClientCore`
  - `openvr.h` definitions for `EVRInitError` and `EVRApplicationType`
  - call sites that request specific interfaces via `GetGenericInterface`.

