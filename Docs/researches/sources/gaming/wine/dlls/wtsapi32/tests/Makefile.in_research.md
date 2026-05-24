# Research: sources/gaming/wine/dlls/wtsapi32/tests/Makefile.in

Source group: `group-019852-709cd440a6c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wtsapi32/tests/Makefile.in`
### Purpose
Build definition for the `wtsapi32` Wine test module.

### Important symbols/configuration
- `TESTDLL = wtsapi32.dll`: binds this test to the `wtsapi32` DLL test target.
- `IMPORTS = wtsapi32 advapi32 psapi`: links test code against WTS APIs, token/security APIs, and process APIs.
- `SOURCES = wtsapi.c`: single test source file.

### Dependencies
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` macros).
- Runtime DLLs: `wtsapi32`, `advapi32`, `psapi`.

### Integration role
- Registers and compiles the WTS API conformance/regression tests into Wine’s DLL test suite.

### Risks
- Minimal file-level risk; incorrect imports here would cause link/runtime symbol failures for tests.

### Study notes
- Use this file to quickly identify external DLL surface area exercised by tests.

---

## `sources/gaming/wine/dlls/wtsapi32/tests/wtsapi.c`
### Purpose
Conformance tests for `wtsapi32` behavior (process/session enumeration, session info queries, token query error path), including ANSI/Wide variants and edge-case parameter validation.

### Important symbols/configuration
- Dynamic function pointers:
  - `pWTSEnumerateProcessesExW`
  - `pWTSFreeMemoryExW`
  Loaded via `GetProcAddress` to support optional API availability.
- Key helpers:
  - `find_nt_process_info(...)`: walks `SYSTEM_PROCESS_INFORMATION` linked entries by PID.
  - `check_wts_process_info(...)`: cross-validates WTS process output against NT system info and process token SID.
  - `get_system_time_as_longlong()`: converts `FILETIME` for monotonic range checks.
- Test entrypoints:
  - `test_WTSEnumerateProcessesW`
  - `test_WTSQuerySessionInformation`
  - `test_WTSQueryUserToken`
  - `test_WTSEnumerateSessions`
- Compile-time settings:
  - `#define WIN32_NO_STATUS` with `<ntstatus.h>` usage.
  - `#define PSAPI_VERSION 1`.

### Dependencies
- Windows/Wine APIs: `wtsapi32`, `advapi32` token APIs, `NtQuerySystemInformation`, process/session functions.
- Wine test framework macros: `ok`, `todo_wine`, `todo_wine_if`, `win_skip`, `trace`, context push/pop.
- Structures: `WTS_PROCESS_INFOW`, `WTSINFOA/W`, `WTS_SESSION_INFOA/W`, `SYSTEM_PROCESS_INFORMATION`.

### Integration role
- Acts as a behavioral contract for Wine’s `wtsapi32` implementation:
  - Validates error codes on invalid parameters.
  - Validates returned buffers/counts and memory ownership (`WTSFreeMemory`, `WTSFreeMemoryExW`).
  - Verifies returned session/process metadata against OS-level references.

### Risks
- Environment-sensitive assertions:
  - Username/computername casing differences across Windows versions are handled case-insensitively, but other platform quirks may still vary.
  - Session list expectations (`Services`) are partially marked `todo_wine`.
- Privilege/visibility variance:
  - SID comparison only runs when `OpenProcess` succeeds; limited coverage for inaccessible processes.
- Time-window assertions (`t1 <= CurrentTime <= t2`) can be flaky under extreme timing anomalies.

### Study notes
- Good reference for expected WTS API parameter validation semantics (`ERROR_INVALID_PARAMETER`, `ERROR_INVALID_USER_BUFFER`).
- Demonstrates dual-path memory free rules (`WTSFreeMemory` vs `WTSFreeMemoryExW` for Ex enumerate results).
- `todo_wine` markers highlight known implementation gaps/instabilities worth tracking in Wine.

