# Research: sources/gaming/wine/dlls/feclient/feclient.spec

Source group: `group-018829-417582d9c31b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/feclient/Makefile.in`

### Purpose
Defines build metadata for Wine’s `feclient` DLL module.

### Important symbols/configuration
- `MODULE = feclient.dll`
  - Declares the produced DLL name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Instructs Wine’s build/wrapper tooling to prefer the native Windows implementation when available.

### Dependencies
- No direct code/library dependencies are declared in this file.
- Implicit dependency on Wine’s DLL build system (`Makefile.in` conventions and `-Wb` flags handling).

### Integration role
- Registers `feclient.dll` as a Wine module and controls runtime preference behavior (native-over-builtin policy signal).

### Risks
- `--prefer-native` can cause behavior differences across environments depending on whether a native `feclient.dll` is present.
- If no native DLL is available and builtin implementation is incomplete, runtime API coverage may still fail.

### Study notes
- Small but high-impact config file: module identity + native preference policy.
- Should be read together with `feclient.spec` to understand exported surface and implementation completeness.

---

## `sources/gaming/wine/dlls/feclient/feclient.spec`

### Purpose
Declares the exported API surface of `feclient.dll` for Wine, currently entirely as stubs.

### Important symbols/configuration
- Every export is marked `@ stub ...`, including:
  - EDP/Data-protection style APIs (`Edp*`, `EdpDpl*`).
  - EFS/client encryption APIs (`EfsClient*`, `EfsReprotectFile`, `EfsUtilGetCurrentKey`).
  - Module init/support-style entries (`FeClientInitialize`, `OefsCheckSupport`, lock-session key helpers).
- `stub` in Wine spec terms indicates symbol is exported but not functionally implemented.

### Dependencies
- ABI/entrypoint dependency on Wine loader and spec-driven export generation.
- Functional dependency (currently unmet in this file) on backing implementations for all listed APIs.

### Integration role
- Provides compatibility at link/load time for applications expecting `feclient.dll` exports.
- Acts as a placeholder contract for future implementation of EDP/EFS-related behavior.

### Risks
- High runtime risk: calls into these exports will likely return “not implemented” behavior.
- Apps relying on file encryption, enterprise data protection, or key-management paths may fail or degrade.
- Broad stub surface suggests intentionally deferred support rather than partial feature-complete behavior.

### Study notes
- This file is an API inventory for planned support areas.
- Group exported names by domain (`Edp*` vs `EfsClient*`) when planning implementation/testing priorities.
- Pair with callsite telemetry/tests to identify which stubs are most urgent to implement first.

