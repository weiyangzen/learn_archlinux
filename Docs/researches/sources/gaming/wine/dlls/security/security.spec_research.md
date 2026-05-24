# Research: sources/gaming/wine/dlls/security/security.spec

Source group: `group-019418-3a031a683f47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/security/Makefile.in`

- **Purpose**: Defines build metadata for Wine’s `security.dll` module; this DLL is configured as a thin wrapper rather than containing implementation code.
- **Important symbols/configuration**:
  - `MODULE = security.dll`: output DLL name.
  - `IMPORTS = secur32`: links/imports against `secur32` for implementation.
  - `EXTRADLLFLAGS = -Wb,--data-only`: marks DLL as data-only in Wine build tooling (fits a forwarder-style DLL with no local code).
  - `SOURCES = security.spec`: only source input is the export spec file.
- **Dependencies**: Direct dependency on `secur32` at link/load level; build depends on Wine spec processing.
- **Integration role**: Provides a compatibility DLL surface (`security.dll`) that forwards SSPI/security APIs to `secur32`, helping app compatibility with alternate DLL naming/entry expectations.
- **Risks**:
  - If `secur32` export set/signatures drift, this wrapper can become ABI-inconsistent.
  - Data-only configuration implies no local fallback logic; failures propagate directly from `secur32`.
- **Study notes**:
  - Confirm why `security.dll` is required by target apps vs direct `secur32` usage.
  - Check Wine loader behavior for forwarder/data-only modules when debugging missing-entrypoint issues.

---

### FILE: `sources/gaming/wine/dlls/security/security.spec`

- **Purpose**: Declares the exported API surface of `security.dll` and forwards each export to `secur32.<Function>`.
- **Important symbols/configuration**:
  - Uses `@ stdcall ... secur32.<name>` entries for all exports.
  - Exposes ANSI/Unicode pairs (`...A`/`...W`) for key SSPI calls (e.g., `AcquireCredentialsHandleA/W`, `InitializeSecurityContextA/W`).
  - Includes core SSPI context lifecycle, message protection, credential/package query, and context token operations.
- **Dependencies**: Hard forwarding dependency on `secur32` for every listed function; no local implementation symbols in this file.
- **Integration role**: Acts as an ABI bridge so callers importing `security.dll` get the same operational behavior as `secur32` APIs, preserving Win32 compatibility expectations.
- **Risks**:
  - Calling convention/parameter signature mismatches would be high-impact (stack/ABI breakage).
  - Missing forwarders for less-common exports could cause runtime load failures in specific apps.
  - A/W coverage is broad here, but any omission can create locale/Unicode-path regressions.
- **Study notes**:
  - Validate this export list against native Windows `security.dll` for completeness.
  - For troubleshooting auth/SSPI issues, trace into `secur32` implementations since behavior lives there.

