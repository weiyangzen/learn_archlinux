# Research: sources/gaming/wine/dlls/wevtsvc/wevtsvc.spec

Source group: `group-019625-dce98fc67925`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/wevtsvc/Makefile.in`
- **Purpose:** Build definition for Wine’s `wevtsvc.dll` (Event Log Service module).
- **Important configuration:**
  - `MODULE = wevtsvc.dll`
  - `IMPORTS = rpcrt4 advapi32`
  - `SOURCES = wevtsvc.c`
- **Dependencies:** Declares linkage to RPC runtime (`rpcrt4`) and service/security APIs (`advapi32`).
- **Integration role:** Registers this DLL as a service module in Wine’s build graph with a single implementation file.
- **Risks/notes:** `rpcrt4` does not appear used in the shown C file, so it may be anticipatory or legacy; worth checking for dead import cleanup.

### `sources/gaming/wine/dlls/wevtsvc/wevtsvc.c`
- **Purpose:** Minimal Windows Event Log service host loop for Wine; handles service lifecycle with SCM.
- **Important symbols/flow:**
  - `WINE_DEFAULT_DEBUG_CHANNEL(eventlog)` for trace/error logging.
  - Globals: `svc_handle` (`SERVICE_STATUS_HANDLE`), `done_event` (`HANDLE`).
  - `eventlog_update_status(state)`: fills `SERVICE_STATUS` and calls `SetServiceStatus`.
  - `eventlog_handler(control)`: reacts to `SERVICE_CONTROL_STOP` / `SERVICE_CONTROL_SHUTDOWN` by setting `STOP_PENDING` and signaling `done_event`; otherwise reaffirms `RUNNING`.
  - `ServiceMain(argc, argv)`: registers control handler for `"EventLog"`, sets `RUNNING`, waits on `done_event`, then sets `STOPPED`.
- **Dependencies:** Win32 service APIs (`RegisterServiceCtrlHandlerW`, `SetServiceStatus`), sync APIs (`CreateEventW`, `WaitForSingleObject`, `SetEvent`, `CloseHandle`), debug macros from Wine.
- **Integration role:** Acts as the SCM entrypoint implementation exported via spec; currently a lifecycle stub with no event-processing logic.
- **Risks:**
  - No error handling for `CreateEventW` / `WaitForSingleObject` / `CloseHandle`.
  - `eventlog_handler` assumes `done_event` is valid when stop/shutdown arrives.
  - Always sets `dwControlsAccepted` to stop/shutdown regardless of current state.
  - Ignores `argc/argv`; acceptable for stub, but no config path.
- **Study notes:** Good example of the minimal service pattern in Wine: register handler -> report running -> block on event -> report stopped.

### `sources/gaming/wine/dlls/wevtsvc/wevtsvc.spec`
- **Purpose:** Export definition for service entrypoint.
- **Important symbol/configuration:**
  - `@ stdcall -private ServiceMain(long ptr)`
- **Dependencies:** Tied directly to `ServiceMain` implemented in `wevtsvc.c`.
- **Integration role:** Exposes `ServiceMain` with stdcall ABI for internal/service-manager use; `-private` indicates non-public API surface.
- **Risks/notes:** Signature mapping must stay aligned with C declaration (`DWORD`, `LPWSTR *`) and calling convention; mismatch would break service startup.

