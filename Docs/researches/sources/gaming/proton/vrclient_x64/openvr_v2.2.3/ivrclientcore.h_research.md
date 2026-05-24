# Research: sources/gaming/proton/vrclient_x64/openvr_v2.2.3/ivrclientcore.h

Source group: `group-018289-7128043de553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.2.3/ivrclientcore.h`

### Purpose
Defines `vr::IVRClientCore`, a pure-virtual client-core interface for `vrclient.dll` lifecycle and interface access in OpenVR, plus its interface version tag (`IVRClientCore_003`).

### Important symbols / configuration
- `class vr::IVRClientCore`
  - `Init(EVRApplicationType, const char*) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char*) -> EVRInitError`
  - `GetGenericInterface(const char*, EVRInitError*) -> void*`
  - `BIsHmdPresent() -> bool` (documented callable outside init/cleanup)
  - `GetEnglishStringForHmdError(EVRInitError) -> const char*`
  - `GetIDForVRInitError(EVRInitError) -> const char*`
- ABI/version constant:
  - `static const char * const IVRClientCore_Version = "IVRClientCore_003";`

### Dependencies
- Direct include: `openvr.h`
- Relies on OpenVR enums/types from that header:
  - `EVRInitError`
  - `EVRApplicationType`

### Integration role
- Acts as a top-level gateway into `vrclient.dll`:
  - initialize/teardown runtime
  - verify interface versions
  - dynamically fetch specific OpenVR interfaces by name+version
  - expose basic hardware presence/error string helpers

### Risks / caveats
- Version/ABI mismatch risk if caller uses wrong interface string (`IVRClientCore_003` or downstream interface versions).
- `GetGenericInterface` returns raw `void*`; type safety is caller-managed.
- Lifecycle ordering is critical (`Init`/`Cleanup` usage); misuse can leak or crash.
- Returned `const char*` strings likely owned by DLL; lifetime/thread-safety guarantees are not stated here.
- Threading behavior is unspecified in this header.

### Study notes
- Cross-read with `openvr.h` for enum semantics and expected init error handling.
- Trace call sites that map interface strings to concrete typed interfaces.
- Verify how Proton/Wine wrappers enforce version checks and pointer casting safety.
- Confirm whether `BIsHmdPresent` is used as a pre-init probe path in this repo.

