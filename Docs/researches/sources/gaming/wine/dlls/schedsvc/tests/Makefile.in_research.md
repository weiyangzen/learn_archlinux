# Research: sources/gaming/wine/dlls/schedsvc/tests/Makefile.in

Source group: `group-019408-8b26ea5b11a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/schedsvc/tests/Makefile.in`

**Purpose**
- Defines the Wine test module build for Scheduler service tests.

**Important symbols/configuration**
- `TESTDLL = schedsvc.dll`: test binary target namespace.
- `IMPORTS = advapi32 rpcrt4 ole32`: links Win32/RPC/COM dependencies needed by tests.
- `SOURCES`: includes IDL wrappers and C test drivers:
  - `atsvc.idl`, `schrpc.idl` (RPC interface generation inputs)
  - `atsvcapi.c`, `rpcapi.c` (test logic)

**Dependencies / integration role**
- Drives WIDL/client-stub generation from the IDLs and compiles tests into Wine’s `schedsvc` test suite.

**Risks / study notes**
- Import list signals runtime reliance on RPC + COM allocation behavior.
- Any IDL mismatch with `wine/*.idl` upstream definitions will break test compile/link early.

---

## FILE: `sources/gaming/wine/dlls/schedsvc/tests/atsvc.idl`

**Purpose**
- Thin client-side IDL wrapper for ATSvc RPC tests.

**Important symbols/configuration**
- `#pragma makedep client`: request client-side dependency/stub generation.
- `#include "wine/atsvc.idl"`: reuses canonical ATSvc interface contract from Wine.

**Dependencies / integration role**
- Feeds generated declarations/stubs consumed by `atsvcapi.c` (`NetrJob*`, `ATSVC_HANDLE`, binding helpers).

**Risks / study notes**
- No local interface definitions; behavior fully tracks `wine/atsvc.idl`.
- Useful as a stable include indirection layer for tests.

---

## FILE: `sources/gaming/wine/dlls/schedsvc/tests/atsvcapi.c`

**Purpose**
- End-to-end RPC API tests for legacy AT Scheduler (`NetrJob*`) behavior against ATSvc.

**Important symbols/configuration**
- Global extern: `handle_t atsvc_handle` (provided by generated RPC client code).
- Local flags duplicated from `lmat.h` to avoid typedef conflicts:
  - `JOB_ADD_CURRENT_DATE`
  - `JOB_NONINTERACTIVE`
- `rpc_exception_filter(...)`: workaround for WIDL `RpcTryExcept` limitations; converts connection faults into skip/fail behavior.
- `START_TEST(atsvcapi)`: main flow:
  - Builds `ncalrpc` binding.
  - Adds job via `NetrJobAdd`.
  - Verifies invalid-id responses (`NetrJobGetInfo`, `NetrJobDel`).
  - Enumerates (`NetrJobEnum`) and cross-checks fields with `NetrJobGetInfo`.
  - Deletes created job and frees binding.
- RPC binding hooks:
  - `ATSVC_HANDLE_bind`
  - `ATSVC_HANDLE_unbind`

**Dependencies / integration role**
- Depends on Windows RPC (`rpcdce.h`), Task Scheduler legacy structs (`mstask.h`), generated `atsvc.h`, and Wine test harness.
- Integrates as conformance/compat checks for Wine’s `schedsvc` ATSvc implementation across Windows-version quirks.

**Risks**
- Environment-sensitive: service availability, permissions (`ERROR_ACCESS_DENIED`), platform capability (`ERROR_NOT_SUPPORTED` on newer Windows).
- Uses process-level exception filter + `ExitProcess`, so failures can terminate test process abruptly.
- Retries enum (`try_count=5`) indicate eventual-consistency timing risk in backend job visibility.

**Study notes**
- Good reference for expected `NetrJob*` error semantics and memory ownership (`MIDL_user_free` on RPC-returned buffers/strings).
- `broken(...)` usage documents known native divergence (Vista/2008, Win8+ behavior differences).

---

## FILE: `sources/gaming/wine/dlls/schedsvc/tests/rpcapi.c`

**Purpose**
- Comprehensive RPC tests for modern Task Scheduler (`SchRpc*`) surface: folders, task registration, enumeration, metadata/state.

**Important symbols/configuration**
- Global extern: `handle_t schrpc_handle`.
- `rpc_exception_filter(...)`: treats scheduler connection failures as skipped test run.
- Static XML task definition `xml1` used for registration scenarios.
- Scenario matrices:
  - `create_new_task[]` for create/update flag outcomes.
  - `open_existing_task[]` for behavior against existing task.
- `START_TEST(rpcapi)` validates:
  - RPC connect and `SchRpcHighestVersion`.
  - Folder lifecycle (`SchRpcCreateFolder`, `SchRpcDelete`) with path/flag edge cases.
  - Task register/retrieve/delete (`SchRpcRegisterTask`, `SchRpcRetrieveTask`).
  - Pagination and result-shape semantics for `SchRpcEnumFolders` / `SchRpcEnumTasks`.
  - Task state queries (`SchRpcGetTaskInfo`) and enablement (`SchRpcEnableTask`, with `todo_wine` expectations).
  - Null path registration behavior (GUID-like generated name path parsing via `IIDFromString`).
- Defines RPC allocator hooks:
  - `MIDL_user_allocate`
  - `MIDL_user_free`

**Dependencies / integration role**
- Depends on `schrpc.h` (from IDL), RPC runtime, Task Scheduler headers (`taskschd.h`), Wine test harness.
- Serves as a major behavioral contract for Wine `schedsvc` compatibility with native Windows Task Scheduler RPC semantics.

**Risks**
- High native-version variability; many assertions allow alternates (`broken(...)`, Vista/Win7/Win10 differences).
- Name ordering in enums may vary (directory randomization), so tests are partially nondeterministic by design.
- Contains intentionally disabled crash repro block (`if (0)`) documenting native crashes for invalid `SchRpcGetTaskInfo` calls.
- Permission variability (`E_ACCESSDENIED`) can short-circuit portions of coverage.

**Study notes**
- Strong source for expected HRESULT mapping (`HRESULT_FROM_WIN32(...)`) and pagination contracts (`start_index`, `count`, `S_OK` vs `S_FALSE`).
- Tracks current Wine gaps via `todo_wine` around enable/state transitions.

---

## FILE: `sources/gaming/wine/dlls/schedsvc/tests/schrpc.idl`

**Purpose**
- Thin client IDL wrapper for modern Scheduler RPC test stubs.

**Important symbols/configuration**
- `#pragma makedep client`
- `#include "wine/schrpc.idl"`

**Dependencies / integration role**
- Pulls canonical scheduler RPC interface into local test build; generated client declarations are consumed by `rpcapi.c`.

**Risks / study notes**
- Behavior and available APIs are fully inherited from `wine/schrpc.idl`; local file is intentionally minimal.

