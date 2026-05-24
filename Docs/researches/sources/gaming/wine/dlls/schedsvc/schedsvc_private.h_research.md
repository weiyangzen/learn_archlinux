# Research: sources/gaming/wine/dlls/schedsvc/schedsvc_private.h

Source group: `group-019407-b11a25215528`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/schedsvc/Makefile.in`
- Purpose: Build definition for `schedsvc.dll` in Wine.
- Important symbols/configuration: `MODULE = schedsvc.dll`; `IMPORTS = rpcrt4 advapi32 ole32 xmllite`; `SOURCES` includes ATSvc RPC, SchRpc RPC, and service entrypoint files.
- Dependencies: RPC runtime (`rpcrt4`), Windows service/security/process APIs (`advapi32`), COM (`ole32`), XML parser (`xmllite`).
- Integration role: Wires legacy AT RPC (`atsvc.*`) and Task Scheduler v2 RPC (`schrpc.*`) into one service DLL.
- Risks: Build-level coupling means missing import libs or IDL-generated artifacts will break the whole service module.
- Study notes: Good map of feature surface; start here to identify which translation units implement which RPC family.

## `sources/gaming/wine/dlls/schedsvc/atsvc.c`
- Purpose: Implements legacy ATSvc RPC (`NetrJobAdd/Del/Enum/GetInfo`) and `.job` file scheduling/runtime logic.
- Important symbols/configuration: `struct job_t`, `struct running_job_t`, global `at_job_list`/`running_job_list`, `current_jobid`, `CRITICAL_SECTION at_job_list_section`; parsers/writers for `FIXDLEN_DATA` and `TASK_TRIGGER`; scheduler functions `get_next_runtime`, `check_task_time`, `check_missed_task_time`, `check_task_state`.
- Dependencies: Win32 file/process/time APIs, Wine list/debug helpers, `mstask.h` trigger structs, private service hooks (`add_process_to_queue`).
- Integration role: Maintains in-memory mirror of `%WINDIR%\Tasks\*.job`, decides run windows, starts/stops processes, persists status back into job files, exposes legacy remote management RPC.
- Risks/limitations: Many `FIXME`s (AT_INFO parsing, trigger semantics, flags); trigger support is partial (some types unhandled); uses magic flag bits (`0x04000000`, `0x08000000`, `0x0c000000`); potential race edges between file watcher updates and runtime state; incomplete deletion path (`NetrJobDel` deletes file but does not directly remove list entry).
- Study notes: Focus on `load_job_data()` format parsing and `trigger_get_next_runtime()` recurrence math; these are correctness-critical.

## `sources/gaming/wine/dlls/schedsvc/atsvc.idl`
- Purpose: Server-side IDL build hook for ATSvc.
- Important symbols/configuration: `#pragma makedep server`; includes canonical `wine/atsvc.idl`.
- Dependencies: Wine IDL toolchain and shared ATSvc interface definitions.
- Integration role: Generates server stubs/spec artifacts consumed by `atsvc.c` and RPC registration.
- Risks: Interface drift if `wine/atsvc.idl` changes and implementation lags.
- Study notes: Minimal wrapper; real contract lives in included Wine IDL.

## `sources/gaming/wine/dlls/schedsvc/schedsvc.c`
- Purpose: Implements Task Scheduler service RPC operations (`SchRpc*`) for task folder/task file management and limited task metadata parsing.
- Important symbols/configuration: `SchRpcHighestVersion`; path resolver `get_full_name`; directory creator `create_directory`; XML IO (`write_xml_utf8`, `read_xml`, encoding detection); XML reader pipeline (`read_task_info_from_xml`, `read_task_settings`); implemented RPCs include register/retrieve/create folder/enumerate/delete/get task info; many others are `E_NOTIMPL`.
- Dependencies: Win32 filesystem/encoding APIs, COM stream APIs, `IXmlReader` from `xmllite`, task scheduler RPC types (`schrpc.h`, `taskschd.h`), private `schedsvc_auto_start()`.
- Integration role: Provides v2 scheduler RPC surface backed by filesystem under system `\tasks\`; auto-enables service startup when task is registered.
- Risks/limitations: Heavy stub coverage (`Run`, `Stop`, `EnableTask`, security APIs, runtime queries); simplistic XML handling (writes comment/BOM and strips XML declaration heuristically); `get_full_name()` uses system directory + `\tasks\` path assumptions.
- Study notes: Best understood as partial filesystem-backed façade, not full Windows Task Scheduler behavior.

## `sources/gaming/wine/dlls/schedsvc/schedsvc.spec`
- Purpose: Export spec for service entrypoint.
- Important symbols/configuration: Private stdcall export `ServiceMain(long ptr)`.
- Dependencies: Wine loader/service hosting infrastructure.
- Integration role: Exposes function used by service manager to start this DLL service.
- Risks: Minimal; incorrect signature/export name would prevent service startup.
- Study notes: Confirms runtime entrypoint location (`svc_main.c`).

## `sources/gaming/wine/dlls/schedsvc/schedsvc_private.h`
- Purpose: Internal cross-file API for scheduler service internals.
- Important symbols/configuration: Declarations for task loading, runtime checks, process queueing, auto-start toggle, and list mutation (`add_job/remove_job`).
- Dependencies: Shared by `atsvc.c`, `schedsvc.c`, `svc_main.c`.
- Integration role: Defines coupling between RPC handlers and monitor thread logic.
- Risks: No explicit ownership/lifecycle comments for globals; behavior contracts are implicit.
- Study notes: Use as quick call graph index across translation units.

## `sources/gaming/wine/dlls/schedsvc/schrpc.idl`
- Purpose: Server-side IDL build hook for Task Scheduler RPC.
- Important symbols/configuration: `#pragma makedep server`; includes `wine/schrpc.idl`.
- Dependencies: Wine IDL-generated scheduler RPC interfaces.
- Integration role: Generates stubs/interfaces used by `schedsvc.c` and RPC registration in service main.
- Risks: Same interface-drift risk as ATSvc wrapper.
- Study notes: Thin delegating wrapper; real RPC contract is upstream IDL.

## `sources/gaming/wine/dlls/schedsvc/svc_main.c`
- Purpose: Windows service host for Task Scheduler: lifecycle, RPC server setup, filesystem monitoring, timer-driven scheduling, and process-exit tracking.
- Important symbols/configuration: `ServiceMain`; monitor thread `tasks_monitor_thread`; SCM helpers (`schedsvc_auto_start`, status updates, control handler); RPC init/teardown (`RPC_init`, `RPC_finish`); job object completion port for child-process exit events.
- Dependencies: Service APIs (`winsvc`), RPC runtime, directory change notifications, waitable timers, job objects/IO completion ports; calls into `atsvc.c` scheduling primitives.
- Integration role: Central orchestrator: loads existing AT jobs, monitors `%WINDIR%\Tasks`, triggers execution windows, updates status on process exit, and serves both RPC interfaces.
- Risks/limitations: Error paths in monitor setup can early-return without full cleanup; directory-change handling assumes mostly single notification entry (`FIXME` on multiple entries); scheduling depends on file timestamp/state consistency.
- Study notes: Main runtime control flow is `ServiceMain -> tasks_monitor_thread` with event loop over stop/timer/job-port/fs notifications.

