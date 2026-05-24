# Research: sources/gaming/wine/dlls/cng.sys/cng.sys.spec

Source group: `group-018515-3f80d149ea22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/cng.sys/Makefile.in`
- **Purpose**: Defines a Wine module build target for `cng.sys`, a native-subsystem driver-style binary.
- **Important symbols/configuration**:
  - `MODULE = cng.sys`: output module name.
  - `EXTRADLLFLAGS = -Wl,--subsystem,native`: links as a Windows native subsystem image (not normal user-mode GUI/console).
  - `SOURCES`: `cng.sys.spec` + `main.c` only, indicating a thin wrapper/export surface.
- **Dependencies**:
  - Wine build system conventions (`Makefile.in` module pipeline).
  - GNU linker flag support for `--subsystem,native`.
- **Integration role**: Build glue that packages an NT-style driver entrypoint plus export table into a module that can satisfy software expecting `cng.sys`.
- **Risks**:
  - Native subsystem choice can change loader/runtime expectations; behavior mismatches may surface outside ordinary DLL paths.
  - Minimal source set implies most behavior is delegated elsewhere; missing delegation paths can cause runtime stubs/failures.
- **Study notes**:
  - Confirm how Wine loads `*.sys` modules vs regular DLLs in this tree.
  - Trace where this module is registered/loaded in Wine startup or crypto call paths.

### `sources/gaming/wine/dlls/cng.sys/cng.sys.spec`
- **Purpose**: Export map for `cng.sys`; forwards many `BCrypt*` APIs to `bcrypt` and marks many others as unimplemented stubs.
- **Important symbols/configuration**:
  - Forwarded entries like `BCryptEncrypt`, `BCryptDecrypt`, `BCryptOpenAlgorithmProvider`, etc. → `bcrypt.<func>`.
  - Stubbed entries include `BCryptCreateMultiHash`, provider-resolution/config-notify functions, `CngGetFipsAlgorithmMode`, entropy APIs, SSL helper APIs, SymCrypt SAE APIs, `SystemPrng`.
  - Calling convention/type signatures encoded via `stdcall` and Wine spec argument types (`ptr`, `wstr`, `long`, `int64`).
- **Dependencies**:
  - Strong runtime dependency on Wine’s `bcrypt` implementation for core crypto behavior.
  - Wine spec loader/export generation tooling.
- **Integration role**:
  - Acts as a compatibility shim so callers targeting `cng.sys` land on existing `bcrypt` implementations where available.
  - Provides API surface presence for newer/driver-facing CNG and SSL-related symbols, even when not yet implemented.
- **Risks**:
  - Stubbed exports may satisfy load-time linking but fail at call-time (likely `STATUS_NOT_IMPLEMENTED`/equivalent), causing partial app compatibility.
  - Signature drift risk: if Windows ABI expectations differ, forwarding can mis-handle arguments/behavior.
  - Security/compliance-sensitive functions (FIPS mode, entropy, PRNG) being stubbed can affect correctness and policy-sensitive workloads.
- **Study notes**:
  - Enumerate exact runtime behavior of Wine stubs in this module (return codes, logging).
  - Compare export set/version against target Windows builds to spot missing symbols and prioritize implementation.

### `sources/gaming/wine/dlls/cng.sys/main.c`
- **Purpose**: Minimal driver entry implementation for `cng.sys`.
- **Important symbols/configuration**:
  - `NTSTATUS WINAPI DriverEntry(DRIVER_OBJECT *driver, UNICODE_STRING *path)` returns `STATUS_SUCCESS` unconditionally.
  - Includes `ntstatus.h`, `windef.h`, `winternl.h`, `ddk/wdm.h`, aligning with NT driver-style interfaces.
- **Dependencies**:
  - Wine/Windows NT headers and type system.
  - No internal logic dependencies yet.
- **Integration role**:
  - Ensures module initialization succeeds when loaded as a driver-like native module.
  - Combined with `.spec`, this file mainly provides loadability rather than functional crypto logic.
- **Risks**:
  - No initialization/validation means no guardrails for future stateful behavior.
  - Silent success can mask missing setup if later functionality assumes initialization side effects.
- **Study notes**:
  - Check whether any driver object callbacks are expected for `cng.sys` in Wine; currently none are wired.
  - Track future commits for added init/teardown logic as implementation matures.

