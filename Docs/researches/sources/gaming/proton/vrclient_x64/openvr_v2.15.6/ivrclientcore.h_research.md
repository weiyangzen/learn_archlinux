# Research: sources/gaming/proton/vrclient_x64/openvr_v2.15.6/ivrclientcore.h

Source group: `group-018288-e683c45d2056`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.15.6/ivrclientcore.h`

### Purpose
Defines the core OpenVR client interface (`vr::IVRClientCore`) used by `vrclient.dll` consumers to initialize VR runtime access, query interfaces, and shut down cleanly.

### Important symbols / configuration
- `class IVRClientCore` (pure virtual):
  - `Init(EVRApplicationType, const char*) -> EVRInitError`
  - `Cleanup()`
  - `IsInterfaceVersionValid(const char*) -> EVRInitError`
  - `GetGenericInterface(const char*, EVRInitError*) -> void*`
  - `BIsHmdPresent() -> bool`
  - `GetEnglishStringForHmdError(EVRInitError) -> const char*`
  - `GetIDForVRInitError(EVRInitError) -> const char*`
- Version constant:
  - `IVRClientCore_Version = "IVRClientCore_003"`  
  This string is the ABI/interface contract selector.

### Dependencies
- Includes `openvr.h`.
- Relies on OpenVR types:
  - `EVRInitError`
  - `EVRApplicationType`
- Uses C-style interface/version strings and opaque pointer return for generic interface retrieval.

### Integration role
- Acts as the bootstrap and lifecycle gate for all other VR interfaces.
- `GetGenericInterface` is the dynamic dispatch entry point for versioned subsystem interfaces in `vrclient.dll`.
- Supports compatibility checks via `IsInterfaceVersionValid` before binding.
- Allows limited pre-init hardware probing via `BIsHmdPresent`.

### Risks / caveats
- `GetGenericInterface` returns `void*`: type-safety is caller-enforced; bad casts can cause runtime/ABI faults.
- Version-string mismatch (`IVRClientCore_003` or downstream interface versions) can break integration.
- Lifecycle misuse (missing `Cleanup`, wrong init ordering) can leak resources or destabilize unload.
- Error strings/IDs come from runtime DLL and may differ from compile-time headers; caller should not hardcode assumptions.

### Study notes
- Treat this as an ABI boundary header, not implementation logic.
- Focus follow-up research on:
  - where `IVRClientCore_Version` is requested/checked,
  - mapping from `EVRInitError` to recovery behavior,
  - concrete interfaces fetched through `GetGenericInterface` in this repo.

