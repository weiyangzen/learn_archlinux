# Research: sources/gaming/wine/dlls/scardsvr/scardsvr.spec

Source group: `group-019403-8f35408fbf04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/scardsvr/Makefile.in`
- **Purpose**: Declares build metadata for Wine’s `scardsvr.dll` module (smart card service host DLL).
- **Important configuration/symbols**:
  - `MODULE = scardsvr.dll`: output binary name.
  - `IMPORTS = advapi32`: links against Windows service/control manager APIs (e.g., `RegisterServiceCtrlHandlerExW`, `SetServiceStatus`).
  - `SOURCES = scardsvr.c`: single implementation unit, so behavior is fully concentrated there.
- **Dependencies**:
  - Build/runtime dependency on `advapi32` import layer.
- **Integration role**:
  - Registers this service DLL in Wine’s DLL build graph with minimal surface area.
- **Risks**:
  - Single-source module means missing functionality in `scardsvr.c` directly translates to service-level gaps.
  - If additional smart card functionality is expected, current build file indicates it is not yet present.
- **Study notes**:
  - Confirm whether this DLL is loaded via `svchost`-style hosting in Wine service infrastructure and whether additional imports are needed for fuller parity.

---

### `sources/gaming/wine/dlls/scardsvr/scardsvr.c`
- **Purpose**: Implements a minimal Windows-style smart card service entrypoint (`CalaisMain`) and control handler for start/stop lifecycle.
- **Important symbols/configuration**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(winscard)`: logs routed under `winscard`.
  - Globals:
    - `service_handle`: handle returned by `RegisterServiceCtrlHandlerExW`.
    - `stop_event`: manual-reset event used to block service main loop until stop/shutdown.
  - `service_handler(...)`:
    - Handles `SERVICE_CONTROL_STOP` and `SERVICE_CONTROL_SHUTDOWN`.
    - Transitions to `SERVICE_STOP_PENDING`, signals `stop_event`.
    - Unknown controls logged via `FIXME`, service kept `RUNNING`.
  - `CalaisMain(...)`:
    - Creates stop event.
    - Registers control handler under service name `"scardsvr"`.
    - Publishes `SERVICE_RUNNING`, then waits indefinitely.
    - On event signal, publishes `SERVICE_STOPPED`.
- **Dependencies**:
  - Win32 service APIs (`winsvc.h`, `winbase.h`), Wine debug infra.
  - `advapi32` import declared at build level.
- **Integration role**:
  - Provides the service process-facing lifecycle contract so SCM interactions succeed, even though no real smart-card backend work is implemented here.
- **Risks**:
  - Functional stub behavior: no smart card device/session management logic.
  - Resource handling: `stop_event` is never explicitly closed (likely process-lifetime acceptable, but still a leak pattern).
  - Error handling is minimal (e.g., `CreateEventW` failure not checked before wait path).
  - Unknown controls are accepted/logged but not semantically handled; may diverge from Windows behavior for extended controls.
- **Study notes**:
  - Compare against native `SCardSvr` behavior to identify missing control codes and initialization side effects.
  - Check where `InitSmartCardService` is expected to be invoked and whether that path is intentionally deferred.

---

### `sources/gaming/wine/dlls/scardsvr/scardsvr.spec`
- **Purpose**: Defines exported entrypoints for `scardsvr.dll` and marks implementation maturity.
- **Important symbols/configuration**:
  - `CalaisMain(long ptr)` exported as `stdcall`, `-private` (service entrypoint, not public API surface).
  - `InitSmartCardService` declared as `stub` (not implemented).
  - `SvchostPushServiceGlobals` commented out stub line, indicating potential future/export consideration.
- **Dependencies**:
  - Tied to Wine spec/ordinal export mechanism and service host expectations.
- **Integration role**:
  - Exposes only the minimum callable symbol for service startup while explicitly documenting missing smart-card init API.
- **Risks**:
  - Any consumer expecting `InitSmartCardService` functionality will hit stub behavior.
  - Commented-out export hints possible interface incompleteness versus Windows.
- **Study notes**:
  - Trace callsites (if any) for `InitSmartCardService` in the wider tree to estimate real-world impact.
  - Validate whether `-private CalaisMain` visibility matches how Wine service launcher resolves service mains.

