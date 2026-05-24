# Research: sources/gaming/wine/dlls/netapi32/tests/Makefile.in

Source group: `group-019220-bc51bdcc17c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/netapi32/tests/Makefile.in`
- **Purpose**: Defines the Wine test module build inputs for `netapi32` conformance tests.
- **Important symbols/config**:
  - `TESTDLL = netapi32.dll` ties tests to the target DLL.
  - `IMPORTS = advapi32 netapi32` declares runtime import dependencies.
  - `SOURCES = access.c apibuf.c ds.c wksta.c` enumerates test executables/units.
- **Dependencies**: Wine build/test harness, `advapi32`, `netapi32`.
- **Integration role**: Entry point for compiling and linking this test suite into Wine’s `dlls/netapi32/tests` pipeline.
- **Risks**: Missing/incorrect source list silently drops coverage; import list drift can break runtime loading.
- **Study notes**: Treat this file as coverage map for this group; each listed C file corresponds to one API-area test cluster.

### FILE: `sources/gaming/wine/dlls/netapi32/tests/access.c`
- **Purpose**: Broad conformance tests for user/account/group APIs and WebDAV UNC/HTTP conversion helpers in `netapi32`.
- **Important symbols/config**:
  - Test fixtures: `user_name`, `computer_name`, `sTooLongName`, `sTooLongPassword`, `sTestUserOldPass`.
  - Dynamic API pointers: `pDavGetHTTPFromUNCPath`, `pDavGetUNCFromHTTPPath` via `GetProcAddress`.
  - Helpers: `create_test_user()`, `delete_test_user()`.
  - Major test blocks: `run_usergetinfo_tests`, `run_querydisplayinformation1_tests`, `run_usermodalsget_tests`, `run_userhandling_tests`, `run_localgroupgetinfo_tests`, `test_DavGetHTTPFromUNCPath`, `test_DavGetUNCFromHTTPPath`.
- **Dependencies**: Win32 Net* APIs (`NetUserAdd/GetInfo/Del`, `NetQueryDisplayInformation`, `NetUserModalsGet`, `NetLocalGroup*`), `NetApiBuffer*`, `GetUserNameW/GetComputerNameW`, Wine test macros (`ok`, `skip`, `todo_wine`, `broken`).
- **Integration role**: Validates behavior parity (including edge/error cases and OS-version deviations) for account-management and DAV path translation.
- **Risks**:
  - Environment sensitivity: requires permissions to add/delete local users; workstation/network state affects outcomes.
  - Flaky cross-version behavior captured via `todo_wine`/`broken`; expectations intentionally non-strict in some paths.
  - Potential system side effects if cleanup (`NetUserDel`) fails.
- **Study notes**: Good reference for expected Windows error-code matrices and buffer-size contract patterns (`ERROR_INSUFFICIENT_BUFFER`, returned required length semantics).

### FILE: `sources/gaming/wine/dlls/netapi32/tests/apibuf.c`
- **Purpose**: Conformance tests for NetAPI buffer lifecycle routines.
- **Important symbols/config**:
  - Core API coverage: `NetApiBufferAllocate`, `NetApiBufferReallocate`, `NetApiBufferSize`, `NetApiBufferFree`.
  - Edge cases: `NULL` pointers, zero-size allocation, realloc from `NULL`, realloc-to-zero, last-error preservation checks.
- **Dependencies**: `lmapibuf.h`, `lmerr.h`, `wine/test.h`, basic Win32 error handling (`SetLastError`, `GetLastError`).
- **Integration role**: Guards allocator contract relied on by other NetAPI tests/functions that return NetApiBuffer-managed memory.
- **Risks**:
  - Implementation mismatch on pointer-clearing and last-error behavior can cause cascading failures in callers.
  - Zero-length and null-parameter behavior must stay consistent with Windows semantics.
- **Study notes**: This file is a compact spec for memory API semantics; especially useful for validating ABI-compatible error handling.

### FILE: `sources/gaming/wine/dlls/netapi32/tests/ds.c`
- **Purpose**: Tests directory-service role query API behavior (`DsRoleGetPrimaryDomainInformation`).
- **Important symbols/config**:
  - `test_params()` checks invalid parameter/class handling.
  - `test_get()` checks valid info levels: `DsRolePrimaryDomainInfoBasic`, `DsRoleUpgradeStatus`, `DsRoleOperationState`.
  - Uses `DsRoleFreeMemory` for all successful allocations.
- **Dependencies**: `dsrole.h`, Wine test macros, Win32 error conventions.
- **Integration role**: Confirms `netapi32` DS-role shims return Windows-like status codes and alloc/free behavior.
- **Risks**:
  - Partial implementation indicated by `todo_wine` around upgrade/operation-state levels.
  - Incorrect parameter validation can break callers expecting strict `ERROR_INVALID_PARAMETER`.
- **Study notes**: Minimal but high-signal coverage; good starting point for DS-role completeness gaps in Wine.

### FILE: `sources/gaming/wine/dlls/netapi32/tests/wksta.c`
- **Purpose**: Conformance tests for workstation-related NetAPI functions.
- **Important symbols/config**:
  - Optional internal API pointer: `pNetpGetComputerName`.
  - Identity fixtures: `user_name`, `computer_name`.
  - Test blocks: `run_get_comp_name_tests`, `run_wkstausergetinfo_tests`, `run_wkstatransportenum_tests`, `run_wkstajoininfo_tests`.
  - Validates multiple info levels for `NetWkstaUserGetInfo` (`0`, `1`, `1101`) and transport enumeration parameter contracts.
- **Dependencies**: `lmwksta.h`, `lmjoin.h`, `lmapibuf.h`, Win32 identity APIs, Wine test harness.
- **Integration role**: Verifies workstation service integration and network transport/join-status plumbing in `netapi32`.
- **Risks**:
  - Runtime dependency on workstation service/network adapters leads to conditional skips or alternate expected errors.
  - Parameter-validation behavior includes OS/RPC-specific outcomes (`STATUS_ACCESS_VIOLATION`, `RPC_X_NULL_REF_POINTER`), requiring tolerant assertions.
- **Study notes**: Strong source for service-state-dependent behavior and for distinguishing strict success paths vs environment-gated paths.

