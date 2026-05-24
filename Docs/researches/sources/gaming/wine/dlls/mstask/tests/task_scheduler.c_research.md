# Research: sources/gaming/wine/dlls/mstask/tests/task_scheduler.c

Source group: `group-019128-f025b0b54e93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/mstask/tests/Makefile.in`
- **Purpose**: Defines the Wine test module build for `mstask.dll` tests.
- **Important symbols/config**:  
  - `TESTDLL = mstask.dll` binds tests to mstask component.  
  - `IMPORTS = ole32 user32` pulls COM/runtime and Win32 UI/system dependencies needed by tests.  
  - `SOURCES = task.c task_scheduler.c task_trigger.c` compiles three focused test units.
- **Dependencies**: Wine test harness build system, COM libraries (`ole32`), and Win32 APIs (`user32`).
- **Integration role**: Aggregates interface-level test coverage for Task Scheduler COM surfaces (`ITask`, `ITaskScheduler`, `ITaskTrigger`) into one test DLL.
- **Risks**: Missing imports or source ordering assumptions could cause unresolved externals (notably cross-file helper usage).
- **Study notes**: Treat this file as the test topology map; it tells you which behavioral areas are split across source files.

## FILE: `sources/gaming/wine/dlls/mstask/tests/task.c`
- **Purpose**: Validates `ITask` behavior: property getters/setters, trigger creation, runtime/status flow, flags/work-item payload handling, and account info edge cases.
- **Important symbols/config**:  
  - Global `scheduler` created in `START_TEST(task)` via `CoCreateInstance(CLSID_CTaskScheduler)`.  
  - `task_name`, `empty` test constants reused across cases.  
  - `path_resolve_name()` models Windows path normalization expectations for application names.  
  - `save_job()` uses `IPersistFile_Save` to persist task updates before status checks.  
  - `extern HRESULT taskscheduler_delete(...)` links to helper in `task_scheduler.c`.
- **Dependencies**: `mstask.h`, `corerror.h`, Wine `wine/test.h`, COM (`CoInitialize`, `CoTaskMemFree`), Win32 time/sleep/path APIs.
- **Integration role**: Covers task object semantics end-to-end, including interactions with scheduler persistence and service-observed state (`Run`, `Terminate`, polling `GetStatus`).
- **Risks**:  
  - Timing-sensitive polling loops (`Sleep(100)`, limited retries) can be flaky on slow environments.  
  - OS-version divergence is explicitly tolerated via `broken(...)` and multiple expected HRESULTs.  
  - Some null-arg crash cases are documented but disabled (`if (0)`), so unsafe-call behavior isn’t continuously asserted.
- **Study notes**:  
  - Good source for “real-world” contract nuances: status not updating dynamically, bitmask sanitization in `SetFlags`, default max runtime (`259200000` ms), and security-service-dependent account APIs.  
  - Cross-check `test_Run()` when debugging scheduler/service integration regressions.

## FILE: `sources/gaming/wine/dlls/mstask/tests/task_scheduler.c`
- **Purpose**: Tests `ITaskScheduler` object lifecycle and storage semantics: create/activate/delete, target computer APIs, enumeration, and persistent file behavior.
- **Important symbols/config**:  
  - `taskscheduler_delete()` retry helper handles transient `ERROR_SHARING_VIOLATION` after activation.  
  - `does_not_existW` drives negative `SetTargetComputer` path checks.  
  - `test_task_storage()` is the deepest persistence test: task naming rules, `.job` path expectations under `\Tasks`, dirty-state/load/class-ID checks via `IPersistFile`.
- **Dependencies**: COM (`CoCreateInstance`), `mstask.h`, `initguid.h`, `corerror.h`, file APIs (`GetWindowsDirectoryW`, `DeleteFileW`, `GetFileAttributesW`), string APIs.
- **Integration role**: Provides scheduler-level guarantees that task tests depend on, including activation error contracts and on-disk job file behavior.
- **Risks**:  
  - Environment/privilege-sensitive behavior (`E_ACCESSDENIED` for remote target computer actions).  
  - Direct assumptions about Windows task storage location and file semantics can vary across platforms/configurations.  
  - Race handling is best-effort (bounded retries only).
- **Study notes**:  
  - `test_task_storage()` is key for understanding how `NewWorkItem`, `AddWorkItem`, and `Activate` map to actual `.job` files and mutable “current file” identity.  
  - This file also exports a helper consumed by `task.c`, so it is both a test unit and shared utility provider.

## FILE: `sources/gaming/wine/dlls/mstask/tests/task_trigger.c`
- **Purpose**: Exercises `ITaskTrigger` and trigger management semantics, including validation rules, next-run-time calculation, trigger collection behavior, and reference/lifetime interactions.
- **Important symbols/config**:  
  - `compare_trigger_state_()` performs field-by-field struct assertions for `TASK_TRIGGER`.  
  - `test_SetTrigger_GetTrigger()` encodes many argument-validation and normalization rules (reserved fields zeroed, invalid date/time handling, random interval reset).  
  - `time_add_ms()` and `trigger_add_ms()` support deterministic-ish future scheduling checks.  
  - `test_GetNextRunTime()` covers disabled/no-trigger/event-trigger status codes and daily/weekly/once scheduling outputs.  
  - `obj_refcount()` and `test_trigger_manager()` probe COM lifetime coupling between task and trigger objects.
- **Dependencies**: `mstask.h`, `corerror.h`, Wine test macros, COM interfaces, Win32 time conversion (`SystemTimeToFileTime`, `FileTimeToSystemTime`).
- **Integration role**: Defines expected trigger contract details that scheduler runtime and task status logic must honor, especially for `GetNextRunTime`.
- **Risks**:  
  - Time-based assertions rely on current clock and short offsets; still somewhat race-prone despite adding safety margins.  
  - Some observed behavior intentionally contradicts docs (e.g., `GetTrigger` with invalid `cbTriggerSize` still succeeds), so implementation must follow de-facto behavior, not docs alone.  
  - Event-trigger semantics differ depending on trigger set composition (returns `S_OK` vs `SCHED_S_EVENT_TRIGGER` in tested scenarios), making regressions subtle.
- **Study notes**:  
  - This is the most behaviorally dense file for reverse-engineering mstask compatibility quirks.  
  - Use it as the authoritative matrix for trigger validation, normalization, and collection-index mutation after deletions.

