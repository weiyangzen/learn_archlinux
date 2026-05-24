# Research: sources/gaming/proton/vrclient_x64/openvr_v2.5.1/ivrclientcore.h

Source group: `group-018290-7478fdb22dbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v2.5.1/ivrclientcore.h`

### Purpose
Defines the core OpenVR client bootstrap interface (`vr::IVRClientCore`) used to initialize, query, and tear down `vrclient.dll` functionality. It is a pure virtual ABI contract, not an implementation.

### Important symbols / configuration
- `class IVRClientCore`: abstract interface with lifecycle and interface-discovery methods.
- `EVRInitError Init(EVRApplicationType, const char *pStartupInfo)`: entrypoint for runtime initialization.
- `void Cleanup()`: global shutdown for vrclient-side state.
- `EVRInitError IsInterfaceVersionValid(const char *pchInterfaceVersion)`: version compatibility check.
- `void *GetGenericInterface(const char *pchNameAndVersion, EVRInitError *peError)`: dynamic interface retrieval by versioned name.
- `bool BIsHmdPresent()`: hardware presence probe, explicitly callable without full init.
- Error string helpers:
  - `GetEnglishStringForHmdError(EVRInitError)`
  - `GetIDForVRInitError(EVRInitError)`
- ABI/version constant: `IVRClientCore_Version = "IVRClientCore_003"`.

### Dependencies
- Direct include: `openvr.h`.
- Type dependencies from `vr` namespace:
  - `EVRInitError`
  - `EVRApplicationType`
- Implicit dependency on binary-provided `vrclient.dll` implementation matching this interface version.

### Integration role
Acts as the front-door dispatch layer for the rest of OpenVR interfaces:
1. caller initializes via `Init`,
2. validates/queries interfaces via version strings,
3. obtains concrete subsystem interfaces through `GetGenericInterface`,
4. performs global cleanup via `Cleanup`.

In Proton/gaming contexts, this boundary is likely central for compatibility shims that forward calls into native/translated VR runtime components.

### Risks
- ABI/version mismatch risk (`IVRClientCore_003` vs runtime-exported version).
- `void*` generic retrieval is type-unsafe; wrong interface string can cause invalid casts/use.
- Lifecycle misuse (calling interface methods before `Init` or after `Cleanup`) can cause undefined behavior.
- Error text APIs may diverge from headers (“might be newer than API DLL”), creating message/id mismatch expectations.

### Study notes
- Track where `IVRClientCore_Version` and interface strings are consumed; those callsites define real compatibility behavior.
- Map `GetGenericInterface` requested names to concrete OpenVR subsystem interfaces to understand runtime capability surface.
- Verify initialization/cleanup pairing and thread assumptions in higher-level caller code.

