# Research: sources/gaming/wine/programs/services/tests/Makefile.in

Source group: `group-020419-6eb985c86702`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/services/tests/Makefile.in`

**Purpose**
- Defines build inputs for the Wine `services` test module.

**Important symbols / configuration**
- `TESTDLL = services.exe`: test binary name registered with Wine test infrastructure.
- `IMPORTS = user32 advapi32`: explicit Win32 DLL imports required by tests.
- `SOURCES = service.c`: single translation unit containing all test/service logic.

**Dependencies**
- Build-time dependency on Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` semantics).
- Runtime API surface mostly from `advapi32` (SCM/service APIs) and `user32` (window station/window/monitor tests).

**Integration role**
- Minimal manifest glue that compiles and links the service behavior tests into Wine’s automated test suite.

**Risks**
- If import list drifts from actual API usage, link/runtime failures can appear on some configurations.
- Single-source setup means all scenarios fail to build if `service.c` breaks.

**Study notes**
- Treat this as test registration metadata; all behavioral meaning is in `service.c`.

---

## `sources/gaming/wine/programs/services/tests/service.c`

**Purpose**
- End-to-end conformance tests for Windows service behavior in Wine, including:
  - SCM lifecycle (`CreateService`, `StartService`, `ControlService`, `DeleteService`)
  - Service status transitions and process metadata
  - Service control handler semantics
  - Non-interactive desktop/window-station behavior
  - Monitor enumeration in service context
  - Behavior when service process is force-terminated.

**Important symbols / configuration**
- Global state:
  - `service_name`, `named_pipe_name`: dynamically generated per test run.
  - `pipe_handle`, `event_handle`, `current_event`, `event_cs`: host/service synchronization via named pipe + event queue.
  - `scm_handle`: SC Manager handle for service creation/control.
- Service-side helpers:
  - `send_msg()`, `service_ok()`, `service_trace()`, `service_event()`: structured IPC messages (`TRACE:`, `OK:`, `FAIL:`, `EVENT:`).
  - `service_process()`: enters `StartServiceCtrlDispatcherA` and runs chosen service main.
  - `service_main()` / `no_stop_main()`: two service behavior variants.
  - `service_handler()` / `no_stop_handler()`: control-code handling paths.
- Host-side orchestration:
  - `register_service()`: crafts command line to relaunch same module in “service mode”.
  - `pipe_thread()`: reads service assertions/events and maps to Wine test macros.
  - `expect_event()`: waits for semantic milestones (`RUNNING`, `CUSTOM`, `STOP`).
  - `test_service()`, `test_no_stop()`, `test_kill_service_process()`: scenario suites.
- Entry split:
  - `START_TEST(service)` branches by `argc`:
    - normal test runner mode (`argc < 3`)
    - spawned service child mode (`argc >= 3`).

**Dependencies**
- Win32 service APIs (`advapi32`): `OpenSCManagerA`, `CreateServiceA`, `StartServiceA`, `SetServiceStatus`, `NotifyServiceStatusChangeW`, etc.
- User/windowing APIs (`user32`): `GetProcessWindowStation`, `CreateWindowA`, `EnumDisplayMonitors`, `GetMonitorInfoA`.
- Wine test framework (`wine/test.h`): `ok`, `skip`, `todo_wine`, `win_skip`, `trace`, `broken`.

**Integration role**
- Validates Wine’s `services.exe` + SCM interoperability across both control-path and GUI-subsystem edge behavior inside service processes.
- Uses self-hosted child invocation to simulate real SCM-launched service executables while preserving test assertions in parent process.
- Encodes expected Windows-compatible status values and event ordering, serving as regression guardrails.

**Risks**
- Timing sensitivity:
  - `Sleep(50)`, `Sleep(1000)`, `SleepEx(3000/5000, TRUE)` can cause flakes under load/slow CI.
- Environment assumptions:
  - Monitor expectations hardcode `1024x768` and device `"WinDisc"`; fragile if backend/display model changes.
- IPC robustness:
  - Fixed-size buffers + `sprintf`/`vsprintf` in test-only code risk overflow if message sizes change.
- Privilege variance:
  - Service creation requires rights; code handles `ERROR_ACCESS_DENIED` via skip, reducing coverage in restricted environments.
- Race windows:
  - Event queue allows only one pending event (`current_event`); unexpected rapid multi-events could trigger false failures.

**Study notes**
- Key design pattern: test binary doubles as both controller and service payload, selected by command-line mode.
- The custom control code `128` is used to run in-service UI/monitor checks and return nonstandard code (`0xdeadbeef`) without stopping service.
- `todo_wine` and `broken(...)` markers identify known divergence points vs native Windows; useful for prioritizing compatibility work.

