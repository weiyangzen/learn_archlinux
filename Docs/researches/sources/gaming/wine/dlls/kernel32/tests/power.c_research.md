# Research: sources/gaming/wine/dlls/kernel32/tests/power.c

Source group: `group-018955-6c8da52f9f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/pipe.c`

- **Purpose**: Comprehensive Wine conformance test suite for Win32 named/anonymous pipe behavior (`kernel32`), covering sync/async I/O, message vs byte mode semantics, connection lifecycle, cancellation, impersonation, process/session metadata APIs, and regression-sensitive edge cases.
- **Important symbols/configuration**:
  - `PIPENAME`, `PIPE_NAME`: canonical test pipe names; many subtests append suffixes per server variant.
  - `NB_SERVER_LOOPS`: drives repeated server/client stress passes.
  - Late-bound API pointers: `pCancelIoEx`, `pCancelSynchronousIo`, `pGetNamedPipe*Id`, `pGetOverlappedResultEx`, `pDuplicateTokenEx`; tests skip/fallback when unavailable.
  - Test helper macros/functions: `test_pipe_info`, `test_file_access`, `test_peek_pipe`, `overlapped_*`, `test_flush_*`, `cancel_overlapped`, `overlapped_transact*`.
  - Multi-thread/process helpers: echo server thread variants (`serverThreadMain1..5`), RPC read-thread wrapper (`RpcReadFile`), child-process command dispatch in `START_TEST(pipe)`.
- **Dependencies**:
  - Win32/NT APIs: pipe APIs (`CreateNamedPipe`, `ConnectNamedPipe`, `TransactNamedPipe`, `PeekNamedPipe`, etc.), overlapped I/O, APCs, completion ports, security/token APIs, `NtQueryInformationFile`, `NtFsControlFile(FSCTL_PIPE_PEEK)`.
  - Wine test harness: `ok`, `todo_wine`, `win_skip`, `trace`, `wait_child_process`, `winetest_get_mainargs`.
- **Integration role**:
  - Acts as behavioral contract for Wine’s `kernel32` + server-side pipe implementation (`ntdll`/server interactions indirectly), including documented and de-facto Windows quirks.
  - Encodes expected error codes and state transitions across many edge conditions, helping prevent regressions in low-level IPC semantics.
- **Risks / fragile areas**:
  - Timing-sensitive paths (`Sleep`, short waits, async polling) can be flaky on slow/loaded environments.
  - Several `todo_wine` expectations indicate known divergence from Windows; changing core pipe behavior may flip many assertions.
  - Cross-thread/cross-process tests rely on strict ordering; incorrect cleanup could leak handles or deadlock (alarm thread exists to catch hangs).
  - Some behavior is version-specific (`>= Win 8` comments, optional APIs), so portability across Windows generations/Wine configs is nuanced.
- **Study notes**:
  - Read in clusters: lifecycle/basic I/O (`test_CreateNamedPipe`, `test_DisconnectNamedPipe`), overlapped transport (`test_overlapped_transport`, helpers), transact semantics (`test_TransactNamedPipe`), identity/impersonation (`test_impersonation`, `test_namedpipe_*_id`), cancellation (`test_CancelSynchronousIo`).
  - Helper abstractions are key; many assertions are centralized there and encode subtle contract details.

## `sources/gaming/wine/dlls/kernel32/tests/power.c`

- **Purpose**: Focused conformance test for `GetSystemPowerStatus`, validating returned field consistency rather than fixed device-specific values.
- **Important symbols/configuration**:
  - `test_GetSystemPowerStatus()` is the only test body.
  - Uses battery-related constants (`BATTERY_FLAG_*`, `BATTERY_LIFE_UNKNOWN`, `BATTERY_PERCENTAGE_UNKNOWN`, `AC_LINE_ONLINE`) to branch expected outcomes for battery-present vs no-battery systems.
- **Dependencies**:
  - Win32 API: `GetSystemPowerStatus`.
  - Wine test harness: `ok`, `skip`, `trace`.
- **Integration role**:
  - Guards kernel32 power-status mapping logic against invalid combinations (e.g., charge flags vs percentage/lifetime fields).
  - Keeps tests robust across desktops/laptops by deriving expectations from returned state category instead of hardcoding absolute values.
- **Risks / fragile areas**:
  - Environment-dependent hardware state (charging transitions, battery presence) can cause intermittent results if status changes during test.
  - Explicitly notes `GetSystemPowerStatus(NULL)` is crashy (guarded by `if (0)`), documenting unsafe call behavior without executing it.
- **Study notes**:
  - Good example of “coherence testing” for dynamic system APIs: checks relational invariants (`LifeTime <= FullLifeTime`, unknown fields when no battery/charging) rather than static fixtures.

