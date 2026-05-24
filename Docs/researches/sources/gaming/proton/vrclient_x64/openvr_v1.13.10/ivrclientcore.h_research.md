# Research: sources/gaming/proton/vrclient_x64/openvr_v1.13.10/ivrclientcore.h

Source group: `group-018273-41d51e74b6fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/proton/vrclient_x64/openvr_v1.13.10/ivrclientcore.h`

**Purpose**
- Defines the core OpenVR client bootstrap interface `vr::IVRClientCore` used to initialize, query, and tear down `vrclient.dll` functionality.
- Acts as a versioned ABI contract (`IVRClientCore_003`) between callers (e.g., Proton/VR bridge code) and Valve’s runtime.

**Important symbols / configuration**
- `class IVRClientCore` (pure virtual):
  - `Init(EVRApplicationType, const char*)` initializes VR subsystem.
  - `Cleanup()` releases runtime state before unload.
  - `IsInterfaceVersionValid(const char*)` checks interface compatibility.
  - `GetGenericInterface(const char*, EVRInitError*)` obtains specific OpenVR interfaces dynamically.
  - `BIsHmdPresent()` hardware presence probe callable outside init lifecycle.
  - `GetEnglishStringForHmdError(EVRInitError)` and `GetIDForVRInitError(EVRInitError)` expose runtime-side error text/symbols.
- `static const char * const IVRClientCore_Version = "IVRClientCore_003";` is the key version gate for interface lookup/validation.

**Dependencies**
- Includes `openvr.h` for `EVRInitError`, `EVRApplicationType`, namespace/types.
- Depends on binary/runtime behavior of `vrclient.dll`; this header alone does not provide implementation.

**Integration role**
- Central entry point for consumers that need runtime-resolved OpenVR interfaces (likely through `GetGenericInterface`).
- Supports forward/backward compatibility checks via explicit interface version strings, critical in mixed-version environments (e.g., Proton shipping one SDK version while host runtime differs).

**Risks**
- ABI mismatch risk if caller assumes wrong interface version (`_003`) or struct/class layout changes across SDK/runtime versions.
- Lifecycle misuse risk: calling interface methods before successful `Init` or after `Cleanup` (except documented `BIsHmdPresent` case).
- Error handling risk if callers ignore `EVRInitError` outputs from init/interface retrieval.
- Raw `void*` from `GetGenericInterface` requires correct cast/version discipline; wrong casts can cause undefined behavior.

**Study notes**
- This file is intentionally minimal: only high-level client-core contract, no per-subsystem APIs.
- For deeper behavior, cross-read corresponding `openvr.h` interface version constants and any loader code that calls `GetGenericInterface`.
- Track how Proton maps runtime errors: both human-readable (`GetEnglishStringForHmdError`) and symbolic (`GetIDForVRInitError`) paths are provided for diagnostics.

