# Research: sources/gaming/wine/dlls/powrprof/powrprof.spec

Source group: `group-019329-9eb30b3161aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/powrprof/Makefile.in`
- **Purpose:** Build definition for Wine’s `powrprof.dll` module and its import library (`powrprof`).
- **Important configuration:**  
  - `MODULE = powrprof.dll`  
  - `IMPORTLIB = powrprof`  
  - `IMPORTS = advapi32`  
  - `SOURCES = powrprof.c`
- **Dependencies:** Explicitly links `advapi32` (registry APIs used in implementation).
- **Integration role:** Minimal module wiring; all functional behavior is centralized in `powrprof.c`, and exported ABI is controlled by `powrprof.spec`.
- **Risks:** No per-file complexity here; correctness depends almost entirely on C implementation + spec export alignment.
- **Study notes:** Good entry point to confirm intended DLL boundary and external import surface before deep-diving code behavior.

## `sources/gaming/wine/dlls/powrprof/powrprof.c`
- **Purpose:** Partial Wine implementation of Windows power-profile APIs; mostly compatibility stubs plus a few working wrappers.
- **Important symbols/configuration:**
  - `szPowerCfgSubKey`: `HKLM\Software\Microsoft\Windows\CurrentVersion\Controls Folder\PowerCfg`.
  - `PPRegSemaphore`: process-global semaphore guarding registry reads in `GetPwrDiskSpindownRange`.
  - `WINE_DEFAULT_DEBUG_CHANNEL(powrprof)` with heavy `FIXME`/`TRACE` logging.
  - `DllMain`: creates named semaphore `PowerProfileRegistrySemaphore` on attach; closes on detach.
- **Implemented vs stubbed behavior:**
  - Implemented-ish: `CallNtPowerInformation`, `CanUserWritePwrScheme`, `GetPwrCapabilities`, `GetPwrDiskSpindownRange`, `IsPwrHibernateAllowed`, `IsPwrShutdownAllowed`, `IsPwrSuspendAllowed`.
  - Mostly stubbed with error returns: scheme read/write/enumeration APIs, policy APIs, many modern `Power*` APIs.
  - Some stubs return success without real work (notably `SetSuspendState`, notification register/unregister functions, `PowerSetActiveScheme`, `PowerWriteACValueIndex`).
- **Dependencies:**
  - Native/Wine power primitives: `NtPowerInformation`, `RtlNtStatusToDosError`.
  - Registry APIs from `advapi32` (`RegOpenKeyExW`, `RegQueryValueExW`, etc.).
  - Wine debug helpers (`debugstr_w`, `debugstr_guid`, `wine_dbgstr_guid`).
- **Integration role:** Provides app-facing `powrprof.dll` entry points so Windows software can load and call power APIs under Wine, even when behavior is fallback or stubbed.
- **Risks:**
  - **Behavioral false positives:** several APIs report success but do nothing, which can mislead callers.
  - **Compatibility gaps:** many core APIs return `ERROR_FILE_NOT_FOUND` / `ERROR_CALL_NOT_IMPLEMENTED`.
  - **Potential semantic mismatch:** `IsPwrSuspendAllowed` requires `S1 && S2 && S3` (strict); callers may expect “any suspend state available”.
  - **Fake handles:** notification registration returns sentinel `0xdeadbeef`, not real OS-backed registration.
- **Study notes:**
  - Author comments explicitly document uncertainty about native registry layout and missing test fixtures.
  - This file is a compatibility scaffold; priority for future work is replacing success-stubs with real stateful behavior and matching native error semantics.

## `sources/gaming/wine/dlls/powrprof/powrprof.spec`
- **Purpose:** Export table defining `powrprof.dll` ABI (stdcall signatures) for Wine loader/runtime.
- **Important symbols/configuration:**
  - Exports legacy power-profile APIs (`ReadPwrScheme`, `SetActivePwrScheme`, etc.) and newer `Power*` APIs (`PowerEnumerate`, `PowerGetActiveScheme`, notification registration).
  - Signature declarations must match C prototypes exactly for stack/call compatibility.
- **Dependencies:** Tied directly to function implementations in `powrprof.c`; acts as contract to external Windows binaries.
- **Integration role:** ABI bridge layer ensuring applications can resolve expected `powrprof` symbols at runtime.
- **Risks:**
  - Export presence can imply functionality even when implementation is stubbed.
  - Any signature drift between `.spec` and C definitions would cause runtime breakage; current list appears aligned with provided source.
- **Study notes:** Use this file as the authoritative inventory of callable surface when planning test coverage or prioritizing implementation completeness.

