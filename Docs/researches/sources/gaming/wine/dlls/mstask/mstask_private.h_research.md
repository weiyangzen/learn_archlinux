# Research: sources/gaming/wine/dlls/mstask/mstask_private.h

Source group: `group-019127-33b18d58ea22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/mstask/Makefile.in`
- Purpose: Build definition for `mstask.dll` in Wine.
- Important symbols/configuration: `MODULE = mstask.dll`; `IMPORTS = rpcrt4 ole32 oleaut32`; source set includes COM/task logic plus IDL files.
- Dependencies: RPC runtime (`rpcrt4`), COM base (`ole32`), automation/BSTR/VARIANT support (`oleaut32`).
- Integration role: Declares compilation/link surface for the whole legacy Task Scheduler compatibility DLL.
- Risks: Import list is minimal and tightly coupled to COM/RPC APIs used throughout; missing imports would fail link/runtime.
- Study notes: Treat this as the authoritative module boundary for this subtree.

## `sources/gaming/wine/dlls/mstask/atsvc.idl`
- Purpose: Client-side RPC IDL include bridge for ATSVC job APIs.
- Important symbols/configuration: `#pragma makedep client`; includes `wine/atsvc.idl`.
- Dependencies: Wine’s shared ATSVC interface definition.
- Integration role: Generates client stubs/types used by `NetrJob*` wrappers in `mstask_main.c`.
- Risks: Behavior depends almost entirely on external `wine/atsvc.idl`; local file is just a build hook.
- Study notes: If ATSVC wire contract changes, impact lands here indirectly.

## `sources/gaming/wine/dlls/mstask/factory.c`
- Purpose: COM class factory for creating `CTaskScheduler` objects.
- Important symbols/configuration: `ClassFactoryImpl`; `MSTASK_ClassFactory`; `MSTASK_IClassFactory_*`; `CreateInstance` calls `TaskSchedulerConstructor`.
- Dependencies: COM (`IClassFactory`, `IUnknown`), global `dll_ref` from private header.
- Integration role: Entry point used by `DllGetClassObject` to instantiate scheduler objects.
- Risks: Factory `AddRef/Release` return constant values (`2/1`) rather than real object refcount; intentional pattern but nonstandard.
- Study notes: Factory lifetime is tied to module refcount (`dll_ref`), not per-factory heap allocation.

## `sources/gaming/wine/dlls/mstask/mstask.spec`
- Purpose: Export table for `mstask.dll` (stdcall names, private exports, stubs, wrappers).
- Important symbols/configuration: Private COM exports (`DllGetClassObject`, `DllCanUnloadNow`, register/unregister); ATSVC wrappers (`NetrJobAdd/Del/Enum/GetInfo`); many unimplemented stubs.
- Dependencies: Binary ABI expectations of Windows apps (including decorated `_Name@N` forms).
- Integration role: Defines external callable surface and maps to implementation/wrapper functions.
- Risks: Large stubbed surface can satisfy linking but fail functionality at runtime.
- Study notes: Use this to quickly identify implemented vs placeholder API coverage.

## `sources/gaming/wine/dlls/mstask/mstask_local.idl`
- Purpose: IDL registration dependency for local Task Scheduler COM interfaces.
- Important symbols/configuration: `#pragma makedep register`; includes `mstask.idl`.
- Dependencies: `mstask.idl` interface/CLSID definitions.
- Integration role: Ensures typelib/registration artifacts are generated in Wine build flow.
- Risks: Minimal local logic; correctness hinges on included IDL.
- Study notes: Build-system metadata file, not runtime behavior.

## `sources/gaming/wine/dlls/mstask/mstask_main.c`
- Purpose: DLL entry COM/RPC glue: class object dispatch, unload decision, ATSVC wrapper forwarding, MIDL alloc/bind helpers.
- Important symbols/configuration: `LONG dll_ref`; `DllGetClassObject`; `DllCanUnloadNow`; `NetrJob*_wrapper`; `MIDL_user_allocate/free`; `ATSVC_HANDLE_bind/unbind` using `ncalrpc`.
- Dependencies: `MSTASK_ClassFactory`, RPC binding APIs, ATSVC client stubs.
- Integration role: Connects exported ABI (spec file) to class factory and RPC transport.
- Risks: `ATSVC_HANDLE_bind` ignores server name and always uses local `ncalrpc`; remote scheduling semantics may diverge from Windows behavior.
- Study notes: This file is the runtime pivot between COM object model and RPC job APIs.

## `sources/gaming/wine/dlls/mstask/mstask_private.h`
- Purpose: Internal shared declarations across mstask implementation units.
- Important symbols/configuration: `dll_ref`; `MSTASK_ClassFactory`; constructors for scheduler/task/trigger; trigger helper APIs.
- Dependencies: COM task interface types from headers included by consumers.
- Integration role: Defines internal module contract and cross-file entry points.
- Risks: No encapsulation of mutable global refcount; correctness depends on disciplined increments/decrements in all objects.
- Study notes: Start here to map object graph and constructor call chain.

## `sources/gaming/wine/dlls/mstask/task.c`
- Purpose: Core `ITask` + `IPersistFile` implementation, including `.job` binary load/save and trigger scheduling logic.
- Important symbols/configuration: `TaskImpl`; `FIXDLEN_DATA`; `task_set_trigger`/`task_get_trigger`; `MSTASK_ITask_*`; `MSTASK_IPersistFile_*`; `TaskConstructor`.
- Dependencies: Task Scheduler 2.0 COM (`ITaskService`, `ITaskDefinition`, `IExecAction`, `IRegistrationInfo`) used to emulate legacy 1.0 task APIs; Win32 file/time APIs.
- Integration role: Main compatibility layer translating old mstask model and `.job` format into internal state/actions.
- Risks: Many partial or full stubs (`GetRunTimes`, `SetIdleWait`, retry settings, priority/task flags, UI edit, etc.); password ignored in `SetAccountInformation`; trigger computation supports only subset and may miss edge semantics; binary parsing/writing is format-sensitive and fragile.
- Study notes: High-value study areas are `.job` parser/writer (`load_job_data`, `Save`) and `GetNextRunTime` algorithm (daily/weekly/once/event handling).

## `sources/gaming/wine/dlls/mstask/task_scheduler.c`
- Purpose: `ITaskScheduler` implementation and task enumeration (`IEnumWorkItems`).
- Important symbols/configuration: `TaskSchedulerImpl`, `EnumWorkItemsImpl`; `TaskSchedulerConstructor`; `Activate/NewWorkItem/AddWorkItem/Delete/Enum`; filesystem scan of `%WINDIR%\Tasks\*`.
- Dependencies: COM Task Service (`CLSID_TaskScheduler` / `IID_ITaskService`), Win32 file enumeration and path APIs.
- Integration role: Front-door object created by class factory; creates/loads/saves/deletes legacy `.job` tasks and bridges to task objects.
- Risks: Enumeration is file-based and not strongly filtered by extension/type; `Clone` and `IsOfType` are stubs; computer targeting delegates to `ITaskService_Connect` but rest of flow still uses local `%WINDIR%\Tasks`.
- Study notes: Activation path is `NewWorkItem` -> `IPersistFile_Load`; new task creation enforces no dot in name (maps to `<name>.job`).

## `sources/gaming/wine/dlls/mstask/task_trigger.c`
- Purpose: `ITaskTrigger` wrapper object around parent `ITask` trigger slot.
- Important symbols/configuration: `TaskTriggerImpl`; `SetTrigger`/`GetTrigger` delegate to `task_set_trigger`/`task_get_trigger`; constructor stores parent task + trigger index.
- Dependencies: Parent `ITask` lifetime and trigger storage in `TaskImpl`.
- Integration role: Per-trigger COM façade used by `ITask_CreateTrigger`/`GetTrigger`.
- Risks: `GetTriggerString` unimplemented; correctness depends on parent task’s mutable trigger array and index stability after deletes.
- Study notes: Lightweight adapter; most validation/business rules live in `task.c`.

