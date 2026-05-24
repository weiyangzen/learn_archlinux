# Research: sources/gaming/wine/dlls/kernel32/tests/process.c

Source group: `group-018956-c966eac18633`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/kernel32/tests/process.c`

**Purpose**
- End-to-end conformance suite for `kernel32`/process behavior in Wine vs Windows.
- Validates process creation semantics, startup info propagation, command-line parsing, environment inheritance, handle/job behavior, suspend/debug flows, processor/system queries, and newer attribute APIs.
- Uses parent/child self-reinvocation to capture child-observed state into temp INI-style files, then asserts from parent.

**Important symbols / configuration**
- Access compatibility defines: `PROCESS_ALL_ACCESS_NT4`, `THREAD_ALL_ACCESS_NT4`.
- Dynamic API binding via `GetProcAddress` in `init()` for cross-version support (e.g., `IsWow64Process2`, `QueryFullProcessImageName*`, job APIs, pseudo console APIs, proc thread attributes, `GetProcessInformation`).
- Child-state serialization helpers:
  - `encodeA/encodeW`, `decodeA/decodeW`, fixed arena allocator (`grab_memory`, `release_memory`).
  - `doChild()` writes `[StartupInfoA/W]`, `[TEB]`, `[Arguments]`, `[Toolhelp]`, `[EnvironmentA/W]`, `[Misc]`, optional `[Console]`, `[StdHandle]`, `[ExitCode]`.
- Assertion wrappers for child INI reads: `okChildString`, `okChildInt`, `okChildHexInt`, etc.
- Extensive scenario tables for std-handle inheritance (`struct std_handle_test`, `ARG_*`, `HATTR_*`, `H_*`).

**Dependencies**
- Win32 + NT internals headers (`winbase.h`, `winternl.h`, `tlhelp32.h`, etc.).
- Wine test framework (`wine/test.h`) macros: `ok`, `todo_wine`, `win_skip`, `broken`, `trace`.
- Native NT calls (`NtQueryInformationProcess`, `NtQuerySystemInformationEx`, etc.) when available.
- Console, job object, toolhelp snapshot, proc/thread attribute, pseudo console, and processor topology APIs.

**Integration role**
- Acts as a high-signal behavioral contract for Wine process/runtime compatibility across Windows generations.
- Encodes version- and platform-specific expectations (including known divergences) to prevent regressions.
- Supports multi-mode invocation in `START_TEST(process)`:
  - Normal mode runs full suite.
  - Child modes (`dump`, `wait`, `sync`, `nested`, `parent`, `handlelist`, `nested_jobs`) support specific parent-driven tests.

**Risks / fragility points**
- Highly timing-sensitive areas: process teardown, job notifications, suspension/debug event ordering.
- OS-version divergence handled with `broken()/todo_wine`; expectations can drift as behavior changes.
- Environment comparisons truncate vars (`MAX_LISTED_ENV_VAR=128`), so long-variable edge cases are intentionally lossy.
- Uses fixed temporary buffers and manual formatting (`sprintf`/`vsprintf`) in test code; acceptable for controlled harness but brittle.
- Some tests are architecture-gated (`__i386__/__x86_64__`) and may not exercise all paths on other targets.

**Study notes**
- Start from control flow: `START_TEST(process)` + child-command dispatch in argv handling.
- Key reusable pattern: spawn self -> dump child-observed state -> `reload_child_info()` -> assert.
- Most complex areas worth focused reading:
  - `test_StdHandleInheritance()` matrix logic.
  - Job object chain tests (`test_job_list_attribute`, `test_nested_jobs*`, completion port signaling).
  - Suspended-process state/introspection tests (`test_SuspendProcessState`, `test_SuspendProcessNewThread`).
- Use `todo_wine`/`broken` markers as map of known compatibility gaps and historically unstable expectations.

