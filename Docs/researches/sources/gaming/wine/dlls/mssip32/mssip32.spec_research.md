# Research: sources/gaming/wine/dlls/mssip32/mssip32.spec

Source group: `group-019126-7d34d2aab4f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mssip32/Makefile.in`

### Purpose
Build-definition fragment for Wine’s `mssip32` DLL module.

### Important symbols / configuration
- `MODULE = mssip32.dll`
  - Declares the produced DLL name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Requests preference for native implementation when available (Wine build/wrapper flag context).

### Dependencies
- No explicit source/object dependencies are listed in this snippet.
- Implicit dependency on Wine’s DLL build system and `winebuild`-style flag handling.

### Integration role
- Registers this unit as a DLL module in Wine’s build graph.
- The `prefer-native` flag aligns runtime behavior with delegating to system/native `mssip32` where possible.

### Risks
- Prefer-native can reduce functional coverage in pure Wine mode if native DLL is missing/incompatible.
- Minimal file means behavior is largely controlled elsewhere; tracing issues requires following global Wine build rules.

### Study notes
- Next useful correlation point is the `.spec` to confirm exported surface and implementation status.
- If behavior debugging is needed, inspect loader/override policy and how `--prefer-native` maps to runtime DLL resolution.

---

## `sources/gaming/wine/dlls/mssip32/mssip32.spec`

### Purpose
Declares exported API surface for `mssip32.dll` and marks current implementation status.

### Important symbols / configuration
- Stub exports (unimplemented placeholders):
  - `CryptSIPGetInfo`
  - `CryptSIPGetRegWorkingFlags`
  - `CryptSIPCreateIndirectData`
  - `CryptSIPGetSignedDataMsg`
  - `CryptSIPPutSignedDataMsg`
  - `CryptSIPRemoveSignedDataMsg`
  - `CryptSIPVerifyIndirectData`
- Private stdcall exports:
  - `DllRegisterServer()`
  - `DllUnregisterServer()`
  - Marked `-private`, so intended for internal/registration use rather than normal public API exposure.

### Dependencies
- Depends on Wine spec/export mechanism for symbol exposure and calling convention mapping (`stdcall`).
- Functional dependency on future C implementations of the stubbed SIP cryptographic functions.

### Integration role
- Establishes ABI contract so callers can link/load expected `mssip32` entry points.
- Current contract is mostly non-functional for SIP operations because key APIs are stubs.

### Risks
- Any consumer requiring real SIP cryptographic behavior will likely fail or get stub behavior.
- Potential runtime compatibility gaps for applications expecting full Authenticode/SIP workflows.
- Private registration entry points may exist without meaningful backend implementation.

### Study notes
- High-priority follow-up: locate corresponding C source to confirm stub return paths and error codes.
- Map where/if these APIs are called in-tree to assess practical impact of stubs.
- Compare against native `mssip32` expectations to quantify missing functionality.

