# Research: sources/gaming/wine/dlls/taskschd/folder_collection.c

Source group: `group-019503-419c138acca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/taskschd/Makefile.in`
- **Purpose:** Build script for Wine’s `taskschd.dll` implementation.
- **Important symbols/config:**  
  - `MODULE = taskschd.dll`  
  - `IMPORTS = oleaut32 ole32 advapi32 xmllite rpcrt4` (COM, automation, XML, RPC stack)  
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (prefer native DLL behavior)  
  - `SOURCES` includes COM implementation files plus IDL/typelib inputs.
- **Dependencies:** Wine build system + imported Windows-style runtime libs listed above.
- **Integration role:** Defines compile/link unit boundaries for all scheduler COM/RPC pieces in this directory.
- **Risks:** Build-level native-preference flag can change runtime fallback behavior vs builtin.
- **Study notes:** Start here to map which source files own COM server, folder/task objects, and RPC glue.

## `sources/gaming/wine/dlls/taskschd/folder.c`
- **Purpose:** Implements `ITaskFolder` and folder-level operations (navigate/create/delete/register/get tasks).
- **Important symbols/config:**  
  - `TaskFolder` struct (`ref`, `path`) with COM lifetime methods.  
  - `TaskFolder_create()` validates path, optionally creates folder via RPC or validates existence via `SchRpcEnumFolders`.  
  - `get_full_path()` normalizes parent/child path joining with backslashes.  
  - Folder/task mutators call `SchRpcCreateFolder`, `SchRpcDelete`, `RegisteredTask_create`.
- **Dependencies:** `schrpc.h` RPC client API, `TaskFolderCollection_create`, `TaskDefinition_create`, `RegisteredTask_create`.
- **Integration role:** Main directory-style entrypoint used from `ITaskService::GetFolder` and collection/item APIs.
- **Risks:**  
  - Many flags/security/user fields are accepted but ignored (`FIXME`), so behavior diverges from Windows security semantics.  
  - Delete operations for folder/task both map to `SchRpcDelete`; correctness depends on server-side path interpretation.
- **Study notes:** Follow `TaskFolder_RegisterTask*` and `TaskFolder_create` to understand write/read paths into scheduler RPC.

## `sources/gaming/wine/dlls/taskschd/folder_collection.c`
- **Purpose:** Implements `ITaskFolderCollection` and `IEnumVARIANT` enumeration for child folders.
- **Important symbols/config:**  
  - `TaskFolderCollection_create()` materializes folder names via `SchRpcEnumFolders`.  
  - `folders_get_Item()` supports index (1-based) and `BSTR` name lookup.  
  - `EnumVARIANT` implementation wraps folder names into `VT_DISPATCH` (`ITaskFolder`).
- **Dependencies:** RPC `SchRpcEnumFolders`, `TaskFolder_create`, MIDL allocator/free pair.
- **Integration role:** Backing object for `ITaskFolder::GetFolders` and COM automation iteration (`_NewEnum`).
- **Risks:**  
  - Variant integer conversion is permissive and type-lossy (`get_var_int`), potential edge-case mismatch on large numeric variants.  
  - Enumerator returns `E_POINTER` after creating a folder if `var==NULL` in `Next`, causing avoidable churn.
- **Study notes:** Good reference for Wine’s COM collection pattern + ownership rules of RPC-allocated string arrays.

## `sources/gaming/wine/dlls/taskschd/regtask.c`
- **Purpose:** Implements `IRegisteredTask` and `IRegisteredTaskCollection`.
- **Important symbols/config:**  
  - `RegisteredTask_create()` has two modes: create (`SchRpcRegisterTask`) vs open/read (`SchRpcRetrieveTask` + `ITaskDefinition_put_XmlText`).  
  - `regtask_get_State`/`get_Enabled` delegate to `SchRpcGetTaskInfo`.  
  - Collection count/item use `SchRpcEnumTasks`; item fetch is 1-based.
- **Dependencies:** RPC scheduler methods, `TaskDefinition_create`, `get_full_path`.
- **Integration role:** Task object returned by folder APIs; links XML definition layer (`task.c`) with scheduler RPC persistence.
- **Risks:**  
  - Many runtime methods are stubs (`Run`, `Stop`, instances, run-times, security descriptor).  
  - In `regtasks_get_Item`, `VariantChangeType` result is stored but `start_index` is read from original `index`; likely indexing bug for non-UI4 input.
- **Study notes:** Compare create/open branches to understand where task XML is authoritative vs scheduler-side state.

## `sources/gaming/wine/dlls/taskschd/schrpc.idl`
- **Purpose:** Local IDL forwarding unit for scheduler RPC client generation.
- **Important symbols/config:** `#pragma makedep client`, `#include "wine/schrpc.idl"`.
- **Dependencies:** Shared Wine RPC definition in `wine/schrpc.idl`.
- **Integration role:** Ensures this DLL builds client-side stubs for scheduler RPC calls used throughout folder/task code.
- **Risks:** Very thin wrapper; compatibility depends entirely on upstream `wine/schrpc.idl`.
- **Study notes:** If RPC signatures seem odd, inspect included shared IDL, not this file.

## `sources/gaming/wine/dlls/taskschd/task.c`
- **Purpose:** Core COM implementation for task scheduler object model: task definition, triggers, actions, settings, principal, registration info, service connect flow, XML read/write.
- **Important symbols/config:**  
  - Object implementations: `TaskService`, `TaskDefinition`, `TaskSettings`, `RegistrationInfo`, `Principal`, `TriggerCollection`, trigger types (`DailyTrigger`, `RegistrationTrigger`, `LogonTrigger`), `Actions`/`ExecAction`, `RepetitionPattern`.  
  - XML serialization: `TaskDefinition_get_XmlText()` + helpers (`write_*`).  
  - XML parsing: `TaskDefinition_put_XmlText()` + `read_*` routines using `IXmlReader`.  
  - Service connection: `TaskService_Connect()` starts `Schedule` service, binds `ncalrpc`, calls `SchRpcHighestVersion`.
- **Dependencies:** COM/OLE (`oleaut32`, `ole32`), `xmllite`, service control manager APIs, scheduler RPC (`schrpc.h`), plus helper constructors from same file.
- **Integration role:** Main in-memory model and parser/serializer that `folder.c`/`regtask.c` use to register/retrieve tasks.
- **Risks:**  
  - Large surface of `E_NOTIMPL`/`FIXME` in triggers/actions/principal/settings and automation methods.  
  - XML support is partial (`read_triggers`, `read_actions`, `write_triggers`, `write_actions` mostly stubbed), so round-trip fidelity is limited.  
  - `xml_indent` is global static state, not per-call/thread-safe for concurrent serialization.  
  - `TaskDefinition_put_XmlText` clears existing state before full parse success, so malformed XML can drop prior object state.
- **Study notes:** Start with `TaskService_Connect` -> `TaskFolder_*`/`RegisteredTask_create` -> `TaskDefinition_put/get_XmlText` to trace end-to-end behavior.

## `sources/gaming/wine/dlls/taskschd/taskschd.c`
- **Purpose:** DLL COM class factory plumbing for Task Scheduler class exposure.
- **Important symbols/config:**  
  - `TaskScheduler_factory` and static `TaskScheduler_cf` with constructor `TaskService_create`.  
  - `DllGetClassObject()` recognizes only `CLSID_TaskScheduler`.
- **Dependencies:** COM class factory API, `taskschd_private.h` constructors.
- **Integration role:** Entry point that instantiates the `ITaskService` implementation in `task.c`.
- **Risks:** `LockServer` is stubbed; only one CLSID supported.
- **Study notes:** Minimal but critical for activation path; useful when debugging COM registration/class activation failures.

## `sources/gaming/wine/dlls/taskschd/taskschd.spec`
- **Purpose:** Wine export specification for `taskschd.dll`.
- **Important symbols/config:** Exposes `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`; `DllGetVersion` is stub.
- **Dependencies:** Wine loader/export system.
- **Integration role:** Defines externally visible entry points consumed by COM/runtime loader.
- **Risks:** `DllGetVersion` stub may affect apps probing version-specific behavior.
- **Study notes:** Pair with `taskschd.c` to verify which exports are actually implemented vs placeholder.

## `sources/gaming/wine/dlls/taskschd/taskschd_private.h`
- **Purpose:** Internal interface header for cross-file constructors/helpers.
- **Important symbols/config:** Prototypes for `TaskService_create`, `TaskDefinition_create`, folder/task/collection constructors, and `get_full_path`.
- **Dependencies:** Shared include for all module C files.
- **Integration role:** Defines the private contract between `taskschd.c`, `folder.c`, `folder_collection.c`, `regtask.c`, `task.c`.
- **Risks:** No ownership annotations; callers must infer reference/lifetime rules from implementations.
- **Study notes:** Good index of major object factories in this module.

## `sources/gaming/wine/dlls/taskschd/taskschd_tlb.idl`
- **Purpose:** Typelib build unit for Task Scheduler COM interfaces.
- **Important symbols/config:** `#pragma makedep regtypelib`, includes `taskschd.idl`.
- **Dependencies:** IDL definitions from `taskschd.idl` and Wine typelib generation.
- **Integration role:** Produces type library metadata used by automation/IDispatch clients.
- **Risks:** Depends on completeness/accuracy of upstream IDL; runtime implementations here are only partial.
- **Study notes:** Use alongside implementation stubs to identify COM contract gaps (declared vs implemented).

