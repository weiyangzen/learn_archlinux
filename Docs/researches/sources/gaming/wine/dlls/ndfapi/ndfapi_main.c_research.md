# Research: sources/gaming/wine/dlls/ndfapi/ndfapi_main.c

Source group: `group-019216-a7c28e722e9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ndfapi/Makefile.in`

### Purpose
Build definition for Wine’s `ndfapi.dll` module (Network Diagnostics Framework API shim/stub).

### Important symbols / configuration
- `MODULE = ndfapi.dll`: declares output DLL target.
- `SOURCES = ndfapi_main.c`: single compilation unit; no split implementation yet.

### Dependencies
- Implicit Wine build system conventions (`Makefile.in` format under `dlls/`).
- No extra source files listed, so all exported behavior must currently come from `ndfapi_main.c` and spec forwarding/stubs.

### Integration role
- Registers `ndfapi` as a loadable Wine DLL so apps importing NDF APIs can resolve module + exports.
- Minimal footprint suggests compatibility scaffolding first, functional implementation later.

### Risks
- Single-source stub module means broad API surface may compile but not function.
- Future expansion likely needs additional files; current layout can hide missing feature coverage if only link/load is tested.

### Study notes
- Track when more `.c` files are added; that is a good signal of transition from stub to partial implementation.
- Correlate with `ndfapi.spec` to understand effective exported API coverage vs real behavior.

---

## FILE: `sources/gaming/wine/dlls/ndfapi/ndfapi.spec`

### Purpose
Defines DLL export table and calling conventions for `ndfapi.dll` in Wine.

### Important symbols / configuration
- COM-style private exports:
  - `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- Public NDF exports include a mix of:
  - `@ stdcall ...` (implemented entry points expected in C),
  - `@ stub ...` (placeholder, auto-stubbed/unimplemented).
- Implemented-declared (non-stub) entries include:
  - `NdfCloseIncident`
  - `NdfCreateConnectivityIncident`
  - `NdfCreateWebIncident`
  - `NdfCreateWinSockIncident`
  - `NdfDiagnoseIncident`
  - `NdfExecuteDiagnosis`

### Dependencies
- Strongly coupled to function symbols in `ndfapi_main.c`; mismatch would break build/link.
- Relies on Wine spec tooling for thunk generation and stub handling.

### Integration role
- Primary ABI contract for Windows app compatibility.
- Enables apps to resolve expected NDF functions even when many are not implemented.

### Risks
- Large stub surface (`NdfCreateDNSIncident`, repair APIs, incident variants, etc.) implies many call paths return unimplemented behavior.
- Potential behavioral mismatch: “export exists” may pass loader checks but fail runtime expectations.
- Private COM exports are partly stubs too, limiting COM activation scenarios.

### Study notes
- For compatibility triage, prioritize which stubbed exports are used by target games/tools.
- Keep signature accuracy in sync with Microsoft ABI; even stubbed functions must marshal correctly.

---

## FILE: `sources/gaming/wine/dlls/ndfapi/ndfapi_main.c`

### Purpose
Current C implementation of a small subset of NDF API exports; presently all are placeholders returning `E_NOTIMPL`.

### Important symbols / configuration
- `WINE_DEFAULT_DEBUG_CHANNEL(ndfapi)`: enables categorized debug logging.
- Implemented functions:
  - `NdfCloseIncident`
  - `NdfCreateConnectivityIncident`
  - `NdfCreateWebIncident`
  - `NdfCreateWinSockIncident`
  - `NdfDiagnoseIncident`
  - `NdfExecuteDiagnosis`
- All functions call `FIXME(...)` with argument tracing, then `return E_NOTIMPL;`.

### Dependencies
- Windows/Wine headers: `windef.h`, `winbase.h`, `winsock2.h`, `ndfapi.h`.
- Wine debug macros (`wine/debug.h`, `debugstr_w`).
- Types include `NDFHANDLE`, `RootCauseInfo`, `SOCKET`, `SID`, `HWND`, `HRESULT`.

### Integration role
- Provides concrete symbols required by `.spec` for non-stub exports.
- Acts as instrumentation point: logs real-world call patterns from applications.

### Risks
- Functional absence: any caller expecting diagnostics workflow will fail.
- Logging format issue: `NdfCreateWinSockIncident` logs `port` using `%s` though `port` is `USHORT`; this is likely an invalid format/argument mismatch and can produce misleading logs or undefined behavior in debug output paths.
- API consumers may not handle `E_NOTIMPL` gracefully, causing degraded networking UX/features.

### Study notes
- First hardening step is fixing trace format correctness before deeper implementation.
- Next incremental implementation candidate: lifecycle no-op success paths (`create/close`) with safe handle semantics, then richer incident diagnosis behavior.
- Review `ndfapi.h` for expected struct ownership rules (`RootCauseInfo **causes`) before implementing partial results.

