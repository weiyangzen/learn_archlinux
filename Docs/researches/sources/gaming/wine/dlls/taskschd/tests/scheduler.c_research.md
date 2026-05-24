# Research: sources/gaming/wine/dlls/taskschd/tests/scheduler.c

Source group: `group-019504-0845ecf14362`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/taskschd/tests/Makefile.in`

- **Purpose**: Defines the Wine test module for Task Scheduler (`taskschd`) COM API tests.
- **Important symbols/configuration**:
- `TESTDLL = taskschd.dll`: test target is associated with Task Scheduler DLL test suite.
- `IMPORTS = advapi32 oleaut32 ole32`: links token/security APIs and COM/OLE automation APIs used by tests.
- `SOURCES = scheduler.c`: single test source compilation unit.
- **Dependencies**: Wine test build system conventions plus Win32/COM import libs listed above.
- **Integration role**: Entry point in Wine’s `dlls/taskschd/tests` build; wires `scheduler.c` into automated regression runs.
- **Risks**:
- Missing imports would fail link because test code uses COM (`ole32`, `oleaut32`) and token APIs (`advapi32`).
- Single-source layout means all test coverage is concentrated; merge conflicts likely in `scheduler.c`.
- **Study notes**:
- Use this file as the minimal dependency map for understanding why `scheduler.c` can call COM/taskschd/token functions directly.

## `sources/gaming/wine/dlls/taskschd/tests/scheduler.c`

- **Purpose**: High-coverage Wine conformance tests for Task Scheduler 2.0 COM interfaces (`ITaskService`, `ITaskFolder`, `IRegisteredTask`, `ITaskDefinition`, trigger/action collections, enumerators).
- **Important symbols/configuration**:
- `is_process_elevated()`: helper gating expected `E_ACCESSDENIED` vs success.
- `test_Connect()`: validates connection lifecycle and pre/post-connect getters (`Connected`, `TargetServer`, user/domain).
- `test_GetFolder()`: path normalization/validation, folder create/get/delete semantics, edge cases for `NULL`, `""`, `/`, `\`, nested paths.
- `set_var()` + `test_FolderCollection()`: VARIANT index type coverage (`VT_I1`..`VT_UINT`), collection count snapshot behavior, `_NewEnum` / `IEnumVARIANT` semantics.
- `test_GetTask()`: task registration matrix by flags (`TASK_CREATE`, `TASK_UPDATE`, combined), retrieval, state/enabled checks, name/path behaviors, cleanup.
- `struct settings`, `test_settings_v1()`, `change_settings()`: version-1 compatibility defaults and mutability checks on `ITaskSettings`.
- `test_daily_trigger()`, `test_registration_trigger()`, `test_logon_trigger()`: trigger-specific property getters/setters, validation, defaults.
- `create_action()`: `IExecAction` property lifecycle (`Path`, `WorkingDirectory`, `Arguments`, `Id`).
- `test_TaskDefinition()`: XML parsing/validation (`SCHED_E_*` cases), registration info fields, data field roundtrip, trigger collection identity expectations.
- `test_get_Count_and_Item()`: `IRegisteredTaskCollection` count/item contract and index bounds.
- `START_TEST(scheduler)`: suite orchestration with `OleInitialize/OleUninitialize`.
- **Dependencies**:
- Win32/NT headers and APIs (`OpenProcessToken`, `GetTokenInformation`, computer/user/domain queries).
- COM/OLE types (`VARIANT`, `BSTR`, `IUnknown`, `IEnumVARIANT`) and Task Scheduler interfaces from `taskschd.h`.
- Wine test harness macros (`ok`, `todo_wine`, `broken`, `win_skip`, context push/pop).
- **Integration role**:
- Acts as executable spec for Wine’s Task Scheduler implementation fidelity versus Windows behavior across versions (Vista/Win7/Win8+/specific build quirks).
- Captures expected HRESULTs and object-model behavior; failing assertions signal regressions in `dlls/taskschd`.
- **Risks**:
- Environment-sensitive outcomes (elevation, domain/computer config, VM networking, OS-version differences) can cause flaky expectations.
- Heavy reliance on cleanup paths under `\Wine`; interrupted runs can leave state that affects later tests (partially mitigated by pre-cleanup).
- Several `todo_wine`/`broken(...)` branches indicate known divergence; changing implementation may require coordinated expectation updates.
- COM lifetime correctness is critical; leaks or missing releases can destabilize long test runs.
- **Study notes**:
- Treat this file as behavior documentation for API contracts, especially HRESULT edge cases and path parsing rules.
- Prioritize sections with `todo_wine` for implementation gap analysis.
- The XML test corpus (`xml0`..`xml7`) is a compact map of parser acceptance/rejection boundaries.

