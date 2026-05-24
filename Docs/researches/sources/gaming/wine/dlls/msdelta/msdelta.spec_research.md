# Research: sources/gaming/wine/dlls/msdelta/msdelta.spec

Source group: `group-019068-53f9f96b127f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msdelta/Makefile.in`

### Purpose
Build configuration for Wine’s `msdelta.dll` module.

### Important symbols / configuration
- `MODULE = msdelta.dll`
  - Declares the DLL target name.
- `EXTRADLLFLAGS = -Wb,--prefer-native`
  - Instructs Wine build tooling to prefer loading the native Windows `msdelta.dll` over Wine’s builtin one when available.

### Dependencies
- Implicit dependency on Wine’s DLL build system and loader behavior for `--prefer-native`.
- No source/object list is defined here, suggesting this module is likely minimal (spec-only/stub-only at this stage).

### Integration role
- Registers `msdelta.dll` as a known Wine module while biasing runtime resolution toward native implementation.
- Fits compatibility strategy: expose module identity/export table without implementing behavior yet.

### Risks
- If native `msdelta.dll` is absent, builtin fallback may be incomplete (see spec stubs), causing runtime failures for apps needing delta APIs.
- Prefer-native can hide builtin regressions during testing because native DLL may mask missing functionality.

### Study notes
- Confirm loader fallback order when native is unavailable.
- Check whether downstream packaging/proton builds ship native `msdelta` or rely on builtin stubs.

---

## FILE: `sources/gaming/wine/dlls/msdelta/msdelta.spec`

### Purpose
Export specification for `msdelta.dll`; currently declares public API entries as stubs.

### Important symbols / configuration
All listed exports are `@ stub ...`, including:
- Apply: `ApplyDeltaA/B/W`, `ApplyDeltaProvidedB`
- Create: `CreateDeltaA/B/W`
- Info/signature: `GetDeltaInfoA/B/W`, `GetDeltaSignatureA/B/W`
- Utility: `DeltaFree`, `DeltaNormalizeProvidedB`

`A/W/B` naming indicates ANSI/Wide/Binary-style API variants, matching Windows-style export families.

### Dependencies
- Depends on Wine spec mechanism to generate export table and stub handlers.
- No concrete C implementation symbols are referenced here.

### Integration role
- Provides ABI surface so programs can resolve `msdelta` entry points at load/link time.
- Combined with `prefer-native`, acts as compatibility scaffold until native DLL is used or Wine implementations are added.

### Risks
- Every export is non-functional (`stub`), so any call path using builtin `msdelta.dll` is likely to fail at runtime (typically unimplemented-function behavior).
- Apps relying on patch/delta creation/application may break without clear graceful fallback.

### Study notes
- Prioritize identifying which exports are used by target games/installers.
- For incremental implementation, start with most commonly invoked functions (`ApplyDelta*`, `CreateDelta*`, `GetDeltaInfo*`) and verify expected structures/flags from Windows docs/tests.

