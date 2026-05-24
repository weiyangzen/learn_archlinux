# Research: sources/gaming/wine/dlls/kernel32/tests/console.c

Source group: `group-018949-f9a65aad4f2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/kernel32/tests/console.c`

### Purpose
Comprehensive Wine conformance test suite for Win32 console behavior (`kernel32` + some `ntdll` paths).  
It verifies API semantics, error codes, state transitions, and cross-version quirks for input/output, screen buffers, handles, process/console attachment, control events, fonts, titles, pseudo consoles, and low-level ConDrv object access.

### Important symbols and configuration
- Dynamic API probes:
  - `pCreatePseudoConsole`, `pClosePseudoConsole`, `pOpenConsoleW`, `pVerifyConsoleIoHandle`, `pNtCompareObjects`, etc., loaded in `init_function_pointers()`.
- Feature gate:
  - `skip_nt` disables NT-native path tests when ConDrv-style handles are unavailable.
- Core verification helpers:
  - `okCURSOR`, `okCHAR`, `resetContent()`, `CONTENT(c)`, `TEST_ATTRIB` vs `DEFAULT_ATTRIB`.
- Test orchestration:
  - `START_TEST(console)` handles child-mode dispatch via argv (`attach_console`, `alloc_console`, `ctrl_handler`, `check_console`, `--pseudo-console`, etc.).
- Cross-version compatibility handling:
  - Heavy use of `todo_wine`, `broken(...)`, `win_skip(...)` for known Windows/Wine differences.

### Dependencies
- Win32 headers/APIs: `windows.h`, `winternl.h`, `winioctl.h`, console APIs, process APIs, registry, synchronization, pipes.
- NT calls: `NtCreateFile`, `NtWaitForSingleObject`, `NtQueryInformationFile`, `NtQueryVolumeInformationFile`, `RtlGetCurrentPeb`, `RtlInitUnicodeString`.
- Wine test harness: `wine/test.h` (`ok`, `trace`, `skip`, `todo_wine`, context helpers).

### Integration role
- Acts as a high-surface regression contract for Wine console emulation.
- Exercises both user-facing behavior and implementation-sensitive internals (ConDrv handles, object signaling, inheritance, process group/CTRL-C semantics).
- Validates many edge/error cases that applications and runtimes rely on; failures here indicate compatibility regressions across multiple subsystems.

### Risks and fragility points
- Environment-sensitive behavior:
  - Locale/codepage/font availability, console host differences, Windows version variance.
- Timing-sensitive tests:
  - Async ctrl-handler dispatch and wait/signal behavior can be flaky.
- Global state mutations:
  - Changes console mode, active screen buffers, std handles, control handlers, and briefly edits HKCU console font settings; cleanup correctness is critical.
- Multi-process complexity:
  - Child process orchestration, inherited handles, and detached/new-console flags can hide nondeterministic failures.

### Study notes
- Best read in clusters:
  1. Buffer/cursor/write/read primitives (`testWrite*`, `test_ReadConsoleOutput*`, `test_WriteConsoleOutput*`).
  2. Handle validity and NT object semantics (`create_unbound_handle`, `test_wait`, `test_FreeConsole*`, `test_file_info`).
  3. Process/console lifecycle (`test_AttachConsole*`, `test_AllocConsole*`, `test_CreateProcessCUI`, `test_CtrlHandlerSubsystem`).
  4. Advanced/modern features (`test_pseudo_console`, `OpenConsoleW`, font/title info-ex APIs).
- `todo_wine` markers effectively map known Wine gaps and are useful as implementation backlog hints.

