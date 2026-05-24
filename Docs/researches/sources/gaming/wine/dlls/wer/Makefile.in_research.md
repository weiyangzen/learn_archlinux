# Research: sources/gaming/wine/dlls/wer/Makefile.in

Source group: `group-019621-d930d5facfed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wer/Makefile.in`
**Purpose**
Defines build wiring for Wine’s `wer.dll` (Windows Error Reporting API shim/stub layer).

**Important symbols/configuration**
- `MODULE = wer.dll`: builds a DLL module.
- `IMPORTLIB = wer`: exports import library name `wer`.
- `IMPORTS = advapi32`: links against registry/security-related Win32 APIs (used in `main.c`).
- `EXTRADLLFLAGS = -Wb,--prefer-native`: prefers native Windows implementation when available.
- `SOURCES = main.c`: single translation unit, so all behavior is concentrated there.

**Dependencies**
- Wine build system conventions (`Makefile.in` variables).
- `advapi32` import for registry functions used by exclusion-list APIs.

**Integration role**
- Minimal module footprint suggests compatibility-first implementation: enough exports to satisfy apps, with many functions still stubbed.

**Risks**
- `--prefer-native` can mask Wine-side behavior differences during testing because native DLL may be chosen.
- Single-source layout increases coupling and makes incremental feature growth harder.

**Study notes**
- This file signals an intentionally thin WER layer rather than full reimplementation.
- Track native-vs-builtin load behavior when debugging app-specific crash-reporting issues.

---

### `sources/gaming/wine/dlls/wer/main.c`
**Purpose**
Implements a partial WER API surface: exclusion-list registry operations and in-memory report handle lifecycle, with many submission/detail APIs stubbed.

**Important symbols/configuration**
- `report_t`: internal handle object with list linkage, `WER_REPORT_INFORMATION`, `WER_REPORT_TYPE`, and flexible `eventtype`.
- `report_table` + `report_table_cs`: global handle registry with critical-section protection.
- `regpath_exclude`: `Software\\Microsoft\\Windows Error Reporting\\ExcludedApplications`.
- Implemented entry points:
  - `WerAddExcludedApplication`, `WerRemoveExcludedApplication`
  - `WerReportCreate`, `WerReportCloseHandle`
  - `WerReportSubmit` (returns `WerDisabled`)
- Stub/partial behavior:
  - `WerReportAddDump` returns `E_NOTIMPL`
  - `WerReportAddFile`, `WerReportSetParameter` return `S_OK` but are placeholders
  - `WerReportSetUIOption` returns `E_NOTIMPL`

**Dependencies**
- Win32 headers/types: `windef.h`, `winbase.h`, `winreg.h`, `werapi.h`.
- Wine internals: `wine/list.h`, `wine/debug.h`.
- Registry APIs via `advapi32` (`RegCreateKeyW`, `RegSetValueExW`, `RegDeleteValueW`, `RegCloseKey`).
- C runtime allocation/string helpers (`calloc`, `free`, `lstrlenW`, `lstrcpyW`, `wcsrchr`).

**Integration role**
- Provides enough WER contract for applications that call basic report creation/exclusion APIs.
- Acts mostly as compatibility shim; actual report transport/UI flow is not implemented.

**Risks**
- Handle validation is list-membership based; stale or forged pointers are rejected, but global list can grow if callers leak handles.
- `WerReportAddFile`/`WerReportSetParameter` silently succeed without effect, which can hide missing functionality.
- `WerReportSubmit` always yields disabled state, potentially changing app behavior that expects real submission outcomes.
- Registry operations depend on HKLM/HKCU permissions; HKLM path may fail with `E_ACCESSDENIED`.

**Study notes**
- Good candidate for phased completion: persist added files/parameters in `report_t`, then implement submit semantics.
- Verify Windows parity for return codes (`ERROR_ENVVAR_NOT_FOUND` mapping in remove path may differ from native edge cases).
- Audit thread-safety beyond list access if report object fields become mutable in future.

---

### `sources/gaming/wine/dlls/wer/wer.spec`
**Purpose**
Declares exported symbols/ordinals for `wer.dll`, including a large private/internal `Werp*` surface and public `Wer*` APIs.

**Important symbols/configuration**
- Most `Werp*` functions are `@ stub` (unimplemented placeholders).
- Public exports mapped as `@ stdcall` with signatures matching implemented functions in `main.c`:
  - `WerAddExcludedApplication`
  - `WerRemoveExcludedApplication`
  - `WerReportAddDump`
  - `WerReportAddFile`
  - `WerReportCloseHandle`
  - `WerReportCreate`
  - `WerReportSetParameter`
  - `WerReportSetUIOption`
  - `WerReportSubmit`

**Dependencies**
- Wine spec-file export system drives PE export table and calling conventions.
- Must stay synchronized with `main.c` implementations and `werapi` declarations.

**Integration role**
- Compatibility contract for applications importing WER/WERP symbols.
- Stubbed private exports allow binaries to load even when behavior is absent.

**Risks**
- Signature drift between `wer.spec` and C prototypes can cause ABI/runtime corruption.
- Extensive stubs may satisfy loader checks but fail at runtime when apps require real crash-report workflows.
- Typo-like export names (e.g., `WerpPromtUser`) should be preserved if matching native ABI, but may be suspicious during maintenance.

**Study notes**
- Cross-check against native `wer.dll` export set for completeness/version coverage.
- Prioritize implementing stubs based on observed import usage in target games/apps.

