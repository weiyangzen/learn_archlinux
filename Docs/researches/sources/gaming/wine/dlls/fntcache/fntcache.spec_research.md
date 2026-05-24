# Research: sources/gaming/wine/dlls/fntcache/fntcache.spec

Source group: `group-018832-2527daad0a3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/fntcache/Makefile.in`
- **Purpose**: Build definition for Wine’s `fntcache.dll` module (Font Cache service DLL).
- **Important symbols/config**:
  - `MODULE = fntcache.dll`
  - `IMPORTS = advapi32` (service/control-manager APIs come from here)
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefers native Windows DLL when available)
  - `SOURCES = main.c` (single implementation unit)
- **Dependencies**: Build-time Wine make system; runtime reliance on `advapi32`.
- **Integration role**: Declares this as a service-oriented DLL in Wine’s DLL tree with minimal source surface.
- **Risks/constraints**:
  - `--prefer-native` can mask Wine implementation behavior during mixed native/builtin runs.
  - Single-source layout means all service lifecycle logic is concentrated in `main.c`.
- **Study notes**: Verify how `prefer-native` affects fallback/debug scenarios in this subsystem.

## `sources/gaming/wine/dlls/fntcache/fntcache.spec`
- **Purpose**: Export table for the DLL’s callable entry points.
- **Important symbols/config**:
  - `DllRegisterServer()` and `DllUnregisterServer()` are exported as `-private`.
  - `ServiceMain(long ptr)` exported as `-private`, matching service entry use.
- **Dependencies**: Wine spec-based export mechanism; service startup path expects `ServiceMain`.
- **Integration role**: Bridges loader/SCM-facing entry points to implementation in `main.c`.
- **Risks/constraints**:
  - All exports marked private: intended for internal/system use, not public app ABI.
  - Signature mismatches between spec and C prototype would be high-impact.
- **Study notes**: Confirm whether register/unregister are implemented elsewhere or intentionally stubbed in this unit set.

## `sources/gaming/wine/dlls/fntcache/main.c`
- **Purpose**: Minimal Windows service loop for `FontCache` inside Wine.
- **Important symbols/config**:
  - `WINE_DEFAULT_DEBUG_CHANNEL(fontcache)` enables trace/fixme logging channel.
  - Globals: `service_handle`, `stop_event`.
  - `service_handler(...)`: handles control codes; stop/shutdown transitions to `SERVICE_STOP_PENDING`, signals `stop_event`.
  - `ServiceMain(...)`: creates manual-reset stop event, registers handler via `RegisterServiceCtrlHandlerExW(L"FontCache", ...)`, reports `SERVICE_RUNNING`, blocks on `WaitForSingleObject(stop_event, INFINITE)`, then reports `SERVICE_STOPPED`.
- **Dependencies**:
  - Win32/service APIs: `CreateEventW`, `RegisterServiceCtrlHandlerExW`, `SetServiceStatus`, `SetEvent`, `WaitForSingleObject`.
  - Headers: `windows.h`, `winsvc.h`, `wine/debug.h`.
- **Integration role**: Provides service lifecycle compliance (start/run/stop) rather than font-cache logic; likely a compatibility scaffold for software expecting the service.
- **Risks/constraints**:
  - No validation/failure handling for `CreateEventW` failure before wait path.
  - No cleanup (`CloseHandle`) for `stop_event` on normal exit.
  - Unknown control codes only logged (`FIXME`) and treated as running.
  - No worker thread/task work; service is effectively idle until stop.
- **Study notes**:
  - Service name is hardcoded `"FontCache"`; check external service registration metadata for exact name coupling.
  - This file is about lifecycle semantics, not cache implementation behavior.

