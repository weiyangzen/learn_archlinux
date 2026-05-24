# Research: sources/gaming/wine/dlls/faultrep/faultrep.spec

Source group: `group-018827-697cefb2b026`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/faultrep/Makefile.in`

**Purpose**
Build definition for Wine’s `faultrep.dll` module (Windows Fault Reporting compatibility layer).

**Important symbols/configuration**
- `MODULE = faultrep.dll`: declares DLL target.
- `IMPORTLIB = faultrep`: produces import library for linking.
- `IMPORTS = advapi32`: runtime dependency on registry/security-related WinAPI exports (used by implementation).
- `EXTRADLLFLAGS = -Wb,--prefer-native`: biases Wine loader toward native DLL when available.
- `SOURCES = faultrep.c`: single-source implementation unit.

**Dependencies**
- Build-time/runtime link dependency: `advapi32`.
- Export surface is defined separately in `faultrep.spec`.

**Integration role**
- Registers this DLL into Wine’s DLL build system.
- Connects source implementation to the ABI exports in the `.spec` file.

**Risks**
- `--prefer-native` can change behavior versus builtin implementation depending on system/native DLL availability.
- Single-source module suggests minimal fallback behavior if native is absent.

**Study notes**
- Cross-check loader behavior for “prefer-native” precedence in mixed native/builtin deployments.
- Pair with `.spec` to see which APIs are functional vs stubs.

---

### `sources/gaming/wine/dlls/faultrep/faultrep.c`

**Purpose**
Implements a small subset of Fault Reporting APIs, mainly exclusion-list registration; most reporting functionality is stubbed.

**Important symbols/configuration**
- `WINE_DEFAULT_DEBUG_CHANNEL(faultrep)`: enables `TRACE/FIXME` logging under `faultrep` channel.
- `AddERExcludedApplicationW`:
  - Normalizes to basename by stripping path up to last `\\`.
  - Rejects empty filename (`ERROR_INVALID_PARAMETER`).
  - Writes `DWORD=1` value under:
    - `HKLM\Software\Microsoft\PCHealth\ErrorReporting\ExclusionList`
  - Returns success based on `RegCreateKeyW` result only.
- `AddERExcludedApplicationA`:
  - ANSI wrapper using `MultiByteToWideChar(CP_ACP, ...)`.
  - Heap alloc/free via process heap.
  - Delegates behavior to W variant.
- `ReportFault`:
  - Stub (`FIXME`) returning `frrvOk` unconditionally.

**Dependencies**
- Win32 APIs from included headers:
  - Registry: `RegCreateKeyW`, `RegSetValueExW`, `RegCloseKey`
  - Memory/process: `HeapAlloc`, `HeapFree`, `GetProcessHeap`
  - NLS: `MultiByteToWideChar`
  - Error reporting constants/types: `errorrep.h`
- Logging infra: `wine/debug.h`.

**Integration role**
- Provides actual code behind two exported APIs (`AddERExcludedApplicationA/W`) and one nominal fault-report API (`ReportFault`).
- Maintains Windows-compatible registry location for exclusion metadata, even if Wine currently does not consume it.

**Risks**
- No null-pointer guard for `lpAppFileName` in A/W paths; could crash if caller violates contract.
- `AddERExcludedApplicationA` does not check `HeapAlloc` result before conversion/use.
- Return value ignores `RegSetValueExW` failure (could report success when write fails).
- `ReportFault` always “success” may mask missing functionality in apps expecting real error-report pipeline.
- Writes to `HKLM` may fail for non-privileged contexts; behavior depends on Wine registry/permissions model.

**Study notes**
- Validate whether native Windows also strips path to basename for exclusion key naming.
- Check expected `SetLastError` behavior for all failure paths (currently partial).
- Compare `EFaultRepRetVal` semantics to ensure `frrvOk` stub return does not create app-level false positives.

---

### `sources/gaming/wine/dlls/faultrep/faultrep.spec`

**Purpose**
Defines exported ABI for `faultrep.dll` and marks implemented vs unimplemented entry points.

**Important symbols/configuration**
- Implemented exports:
  - `AddERExcludedApplicationA(str)`
  - `AddERExcludedApplicationW(wstr)`
  - `ReportFault(ptr long)`
- Stubbed exports (not implemented in C here):
  - `CreateMinidumpA/W`
  - `ReportEREvent`, `ReportEREventDW`
  - `ReportFaultDWM`, `ReportFaultFromQueue`, `ReportFaultToQueue`
  - `ReportHang`
  - `ReportKernelFaultA`, `ReportKernelFaultDWW`, `ReportKernelFaultW`

**Dependencies**
- Export signatures drive calling convention (`stdcall`) and parameter marshaling expected by Wine loader/callers.

**Integration role**
- ABI contract layer: ensures apps can resolve expected `faultrep` symbols even when most are stubs.
- Aligns with `faultrep.c` for implemented functions; everything else currently placeholder behavior.

**Risks**
- Large stub surface may satisfy dynamic linking but fail at runtime semantics.
- Typo-looking export name `ReportKernelFaultDWW` may be intentional compatibility alias or potential spec inconsistency; worth verification against Windows symbol set.

**Study notes**
- Map each stub to consumer prevalence (which apps actually call them) to prioritize implementation.
- Confirm whether any stubs should return specific error codes instead of generic stub behavior for better compatibility.

