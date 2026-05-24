# Research: sources/gaming/wine/dlls/kernel32/tests/directory.c

Source group: `group-018950-30bfd13c4450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/kernel32/tests/debugger.c`

**Purpose**
- Comprehensive Wine conformance tests for Windows debugging behavior in `kernel32`/`ntdll` paths: attach/detach, debug event ordering, breakpoint/single-step semantics, child-process debugging, WOW64 event patterns, kill-on-exit debug objects, output-debug-string behavior, and unhandled exception filtering.

**Important symbols / configuration**
- Core state types: `debugger_context`, `debuggee_thread`, `debugger_blackbox_t`, `child_blackbox`.
- Event orchestration helpers: `next_event*()`, `wait_for_breakpoint()`, `process_attach_events()`, `expect_*()` wrappers.
- Crash/auto-debug harness: `crash_and_debug()`, `doDebugger()`, `save_blackbox()/load_blackbox()`, registry save/restore for `AeDebug`.
- Native API pointers loaded dynamically: `NtCreateDebugObject`, `NtSetInformationDebugObject`, `DbgUi*`, `NtSuspendProcess/NtResumeProcess`, `CheckRemoteDebuggerPresent`, `GetMappedFileNameW`.
- Arch-sensitive code paths: `get_ip()/set_ip()`, machine-code blobs `loop_code`, `call_debug_service_code`, `OP_BP`.
- Main dispatcher in `START_TEST(debugger)` branches into helper child/debugger modes based on argv.

**Dependencies**
- Win32 debug APIs (`CreateProcess(...DEBUG_PROCESS...)`, `WaitForDebugEvent`, `ContinueDebugEvent`, `DebugActiveProcess*`, `DebugBreakProcess`).
- `ntdll` internals (`DbgUi*`, debug object syscalls).
- Wine test framework (`ok`, `todo_wine`, `win_skip`, `trace`) and Wine rbtree (`wine/rbtree.h`).
- Registry access to `HKLM\Software\Microsoft\Windows NT\CurrentVersion\AeDebug`.

**Integration role**
- Acts as regression/specification suite for debugger behavior expected by apps and debuggers.
- Encodes many Windows-version quirks with `broken()/todo_wine`, guiding Wine compatibility decisions without forcing false failures.

**Risks**
- Highly timing/order sensitive (`WAIT_EVENT_TIMEOUT`, thread races); can be flaky across OS versions.
- Uses privileged registry writes under HKLM; may skip/alter coverage without admin rights.
- Contains low-level assumptions (register preservation, breakpoint address, WOW64 DLL load order) that vary by platform/version.

**Study notes**
- Read flow in this order: `START_TEST` dispatch → `test_debug_loop`/`test_debugger` → helpers `next_event` + thread-context utilities.
- Track where expected nondeterminism is already documented (`todo_wine`, `broken`), especially for Win7/10/11 and WOW64.
- The blackbox file/event mechanism is central to parent/child synchronization and validating subprocess-side assertions.

---

## `sources/gaming/wine/dlls/kernel32/tests/directory.c`

**Purpose**
- Verifies directory/path API behavior and edge cases for ANSI/Unicode variants: windows/system directory getters, create/remove directory semantics, current-directory errors, and root drive handling.

**Important symbols / configuration**
- `init()` resolves `NtQueryObject`; `TEST_GRANTED_ACCESS` validates granted access bits on current-directory handle.
- Paired tests for `A/W` APIs: `test_GetWindowsDirectory*`, `test_GetSystemDirectory*`, `test_CreateDirectory*`, `test_RemoveDirectory*`.
- Explicit checks for special names (`"."`, `".."`, empty, `?`, `*`, trailing dots/spaces, nested nonexistent paths).
- `test_CreateDirectory_root()` validates `C:`/`C:\` behavior and admin-sensitive branches.

**Dependencies**
- `kernel32` filesystem/path APIs and NT object query (`NtQueryObject`).
- PEB access via `NtCurrentTeb()->Peb->ProcessParameters->CurrentDirectory.Handle`.

**Integration role**
- Provides baseline compatibility expectations for path normalization and error-code fidelity used by many higher-level file APIs.

**Risks**
- Drive-letter and privilege assumptions (`C:` existence/admin rights) can make behavior environment-dependent.
- Legacy divergences (Win9x/NT differences) are intentionally tolerated in some assertions.

**Study notes**
- Strong mirrored coverage between `A` and `W` variants; changes should usually be reflected in both.
- Pay attention to tests around trailing dot/space normalization, a frequent compatibility trap.

---

## `sources/gaming/wine/dlls/kernel32/tests/drive.c`

**Purpose**
- Tests drive classification and free-space reporting behavior for ANSI/Unicode APIs, including malformed drive specs and volume GUID paths.

**Important symbols / configuration**
- `test_GetDriveTypeA/W()`: iterates `A:`..`Z:` and cross-checks with `GetLogicalDrives()` bitmask.
- `test_GetDiskFreeSpaceA/W()`: probes `NULL`, empty, root paths, `C:\`, and volume GUID mount-point paths.
- Optional `pGetDiskFreeSpaceExA` used to sanity-check `GetDiskFreeSpaceA` totals on NT-family systems.

**Dependencies**
- `GetLogicalDrives`, `GetDriveType*`, `GetDiskFreeSpace*`, `GetVolumeNameForVolumeMountPoint*`.
- OS-version behavior via `GetVersion()` and optional proc resolution.

**Integration role**
- Defines expected drive/path parsing and capacity-query compatibility, critical for installers and storage checks.

**Risks**
- Hardware/environment sensitivity (removable media, empty drives, mapped drives).
- Different error codes across OS families are partially tolerated; assertions are sometimes broad.

**Study notes**
- The tests intentionally skip removable/no-root cases to avoid blocking dialogs or unreliable results.
- Volume GUID path checks are key for modern mount-point compatibility.

---

## `sources/gaming/wine/dlls/kernel32/tests/dummy.c`

**Purpose**
- Minimal test DLL used by other tests to expose its loaded module path.

**Important symbols / configuration**
- `DllMain` captures `HINSTANCE` on `DLL_PROCESS_ATTACH`.
- Exported `get_path(char *buffer, int buffer_size)` returns module path via `GetModuleFileNameA(instance, ...)`.
- `#pragma makedep testdll` hints build dependency usage in Wine test build system.

**Dependencies**
- Basic Win32 DLL lifecycle and module filename APIs.

**Integration role**
- Support artifact for tests needing deterministic DLL identity/path validation.

**Risks**
- Global `instance` assumes standard attach semantics; no thread-safety complexity but intentionally minimal.

**Study notes**
- Functionality is intentionally tiny; value is in being loadable/exported from a real DLL for harness tests.

---

## `sources/gaming/wine/dlls/kernel32/tests/dummy.spec`

**Purpose**
- Export specification for `dummy.c` test DLL.

**Important symbols / configuration**
- Declares one stdcall export: `get_path(ptr long)`.

**Dependencies**
- Wine `.spec` export mechanism for test DLL symbol exposure.

**Integration role**
- Ensures the helper DLL exposes the expected callable ABI to test callers.

**Risks**
- ABI mismatch risk if `dummy.c` signature changes without updating `.spec`.

**Study notes**
- Keep `.spec` and C prototype synchronized to avoid silent calling-convention/stack issues.

---

## `sources/gaming/wine/dlls/kernel32/tests/environ.c`

**Purpose**
- Broad conformance tests for environment-variable APIs, environment-block replacement, expansion behavior, and computer-name retrieval (`A/W` and Ex variants).

**Important symbols / configuration**
- Dynamic pointers: `GetComputerNameExA/W`, `GetUserProfileDirectoryA`, `SetEnvironmentStringsW`.
- `test_GetSetEnvironmentVariableA/W/AW`: case-insensitivity, empty vs removed vars, NULL/invalid parameter behavior, codepage-dependent A/W conversion (ACP 932 case).
- `test_ExpandEnvironmentStringsA/W`: exhaustive buffer-size/return-length matrix and unresolved-variable behavior.
- `test_SetEnvironmentStrings`: replaces process environment block and validates exact resulting variables.
- `test_Predefined`: verifies `%USERPROFILE%` against `GetUserProfileDirectoryA`.

**Dependencies**
- `kernel32`, `userenv.dll`, and locale/codepage behavior (`GetACP`, `WideCharToMultiByte`).
- Wine test macros with many legacy compatibility allowances (`broken`, `todo_wine`).

**Integration role**
- Acts as a specification for tricky env API edge behavior that frequently breaks scripts, installers, and runtime launchers.

**Risks**
- Highly OS-version-sensitive return conventions (NT4/XP/Vista/Win9x differences explicitly encoded).
- Locale-dependent tests (Shift-JIS ACP 932) are conditional and may hide regressions outside that locale.

**Study notes**
- The large table-driven expansion tests are high-value for preventing off-by-one and truncation regressions.
- `SetEnvironmentStringsW` tests model full environment replacement semantics, not just single-variable mutation.

---

## `sources/gaming/wine/dlls/kernel32/tests/fiber.c`

**Purpose**
- Validates fiber APIs, Fiber Local Storage (FLS), internal `RtlFls*` behavior, activation-context switching across fibers, and a deadlock regression during process/thread teardown.

**Important symbols / configuration**
- Dynamic API resolution for both public fiber/FLS APIs and internal `ntdll` routines (`RtlFlsAlloc/Free/Get/Set`, `RtlProcessFlsData`, PEB lock helpers).
- Fiber basics: `test_FiberHandling`, `FiberMainProc`, `ConvertThreadToFiber*`, `CreateFiber*`, `IsThreadAFiber`.
- Deep FLS internals: `test_FiberLocalStorage` inspects `TEB_FLS_DATA`, `GLOBAL_FLS_DATA`, callback chunks, linked-list membership, and slot reuse semantics.
- Callback behavior: `test_FiberLocalStorageCallback`, `test_FiberLocalStorageWithFibers`.
- Activation context correctness: `test_fiber_actctx` + subtests ensure actctx stack switches/preserves across fibers and thread lifetimes.
- Deadlock regression harness: `test_fls_exit_deadlock` and child mode in `START_TEST`.

**Dependencies**
- `kernel32` fiber/FLS APIs, `ntdll` internals, TEB/PEB structures from `winternl.h`.
- Activation context APIs (`CreateActCtxW`, `ActivateActCtx`, `GetCurrentActCtx`, etc.).
- Multi-thread/process synchronization primitives and Wine test harness.

**Integration role**
- Critical low-level behavioral spec for cooperative threading and per-fiber state management; catches regressions in internals and lifecycle edge cases.

**Risks**
- Uses internal structures and undocumented behavior that can shift across Windows versions/builds.
- Race-prone timing and synchronization paths (events, forced thread termination, shutdown).
- Some checks are skipped/conditional due to known crashes or legacy layouts.

**Study notes**
- Separate public-contract tests from internal-layout tests when triaging failures.
- The deadlock test is especially valuable for shutdown-path correctness and lock-order issues.
- Actctx subtests verify that fiber context carries activation stacks, not just thread-local state.

