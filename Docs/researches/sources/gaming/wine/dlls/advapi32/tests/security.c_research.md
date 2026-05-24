# Research: sources/gaming/wine/dlls/advapi32/tests/security.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/advapi32/tests/security.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/advapi32/tests/security.c/chunk-ef75358121e2-00001-of-00002_research.md` |
| 2 | 262144-384314 | `Docs/researches/chunks/sources/gaming/wine/dlls/advapi32/tests/security.c/chunk-ef75358121e2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ef75358121e2-00001-of-00002`

## Chunk Notes: `sources/gaming/wine/dlls/advapi32/tests/security.c` (bytes `0-262144`, chunk `1/2`)

### Purpose
This chunk is a large Wine conformance test suite for `advapi32`/security behavior, validating Win32 + NT security APIs against real Windows semantics (success paths, error codes, buffer sizing rules, ACL/SID/token semantics, and access-check behavior).

### Important Symbols and Configuration
- Dynamic API pointers: `pNtAccessCheck`, `pRtlAdjustPrivilege`, `pRtlDosPathNameToNtPathName_U`, `pAddMandatoryAce`, trustee helpers (`pBuildTrusteeWith*`, `pGetTrusteeNameA`).
- Compatibility access macros:
  - `PROCESS_ALL_ACCESS_NT4`, `PROCESS_ALL_ACCESS_VISTA`
  - `THREAD_ALL_ACCESS_NT4`, `THREAD_ALL_ACCESS_VISTA`
  - fallback definitions for missing constants (`PROCESS_QUERY_LIMITED_INFORMATION`, `EVENT_QUERY_STATE`, etc.).
- Core helpers:
  - `debugstr_sid()` for stable SID debug output.
  - `test_get_security_descriptor()`, `test_owner_equal()`, `test_group_equal()`.
  - `test_inherited_dacl()`, `validate_default_security_descriptor()`, `test_default_handle_security()`.

### Main Tested Areas in This Chunk
- SID conversion and SDDL parsing/formatting:
  - `ConvertStringSidToSidA`, `ConvertSidToStringSidA`
  - `CreateWellKnownSid`, `LookupAccountSid*`, `LookupAccountName*`
  - `ConvertStringSecurityDescriptorToSecurityDescriptor*`
  - `ConvertSecurityDescriptorToStringSecurityDescriptorA`
- Privilege/LUID APIs:
  - `AllocateLocallyUniqueId`, `LookupPrivilegeNameA`, `LookupPrivilegeValueA`
- Access checks and descriptors:
  - `AccessCheck`, `NtAccessCheck`, `MakeAbsoluteSD`, `MakeSelfRelativeSD`
  - `SetSecurityDescriptorControl`, `GetPrivateObjectSecurity`
- Token behavior:
  - `GetTokenInformation` (many classes), `SetTokenInformation(TokenDefaultDacl)`,
    impersonation levels, `CreateRestrictedToken`, `CheckTokenMembership`
- Object/file security:
  - `Get/SetFileSecurityA`, `Get/SetNamedSecurityInfoA`, `Get/SetSecurityInfo`
  - Process/thread/event/mutex/semaphore/named-pipe/file ACL and granted-access mapping
  - Inheritance behavior via `CreateFile*`, `NtCreateFile`

### Dependencies
- Win32/NT headers: `winbase.h`, `winnt.h`, `aclapi.h`, `sddl.h`, `ntsecapi.h`, `winternl.h`.
- NTDLL calls and status codes (`NtQueryObject`, `NtCreateFile`, `NtSetSecurityObject`, `STATUS_*` checks).
- Wine test framework: `ok`, `todo_wine`, `broken`, `skip`, `win_skip`, `trace`, `winetest_get_mainargs`.

### Integration Role
- Serves as regression and compatibility contract for Wine security implementations in `advapi32` and related kernel/ntdll pathways.
- Encodes cross-version Windows behavior differences explicitly (`broken`, `todo_wine`, optional SID aliases, locale/version quirks).
- Exercises interactions across APIs, not just unit-isolated calls (descriptor creation -> object assignment -> access checks -> lookup/serialization).

### Risks and Fragility
- Environment-sensitive behavior:
  - locale-dependent account names (`Everyone`, `None`), domain membership, token contents, available privileges.
- Version-dependent behavior:
  - many branches accept multiple expected errors/flags across Windows versions.
- Global/shared names can collide (`WineTestMutex`, `WineTestEvent`, `\\.\pipe\WineTestPipe`).
- Side effects:
  - temporary files/directories, impersonation state changes, privilege toggling.
- Heavy reliance on exact error codes and returned lengths can cause false failures if implementation differs subtly.

### Study Notes
- Treat this as behavior spec-by-tests for Wine security semantics.
- `todo_wine` markers identify known divergences and likely implementation gaps.
- This chunk ends mid-`test_filemap_security`; remaining mapping/security coverage likely continues in chunk `2/2`.

### Chunk 2: `chunk-ef75358121e2-00002-of-00002`

### `sources/gaming/wine/dlls/advapi32/tests/security.c` (chunk `ef75358121e2-00002-of-00002`)

**Purpose**
- This chunk is the back half of Wine’s `advapi32` security test suite.
- It stress-tests Windows security semantics around tokens, ACL/SACL handling, integrity labels, handle duplication, process creation with tokens, pseudo tokens/handles, and elevation behavior across OS versions.

**Important Symbols / Configuration**
- Core test entrypoints here: `test_thread_security`, `test_process_access`, `test_AddMandatoryAce`, `test_system_security_access`, `test_token_label`, `test_token_security_descriptor`, `test_duplicate_handle_access`, `test_create_process_token`, `test_duplicate_token`, `test_elevation`, plus many API validation tests.
- Child-mode dispatch in `START_TEST(security)` via `myARGV[2]`:
  - `"test_token_sd"` -> `test_child_token_sd`
  - `"test"` -> `test_process_security_child`
  - `"duplicate"` -> `test_duplicate_handle_access_child`
  - `"restricted"` -> `test_create_process_token_child`
- Dynamic/optional APIs:
  - `pAddMandatoryAce` (skips when unavailable)
  - `CreateEventExA` via `GetProcAddress`
- Version-flex logic uses `todo_wine`, `broken(...)`, and accepts multiple expected masks for Vista/Win8/Win10 differences.
- Ordering constraint: `test_token_security_descriptor()` is explicitly last because it modifies process token state.

**Dependencies**
- Heavy Win32 security API usage: token APIs (`OpenProcessToken`, `DuplicateTokenEx`, `GetTokenInformation`, `AdjustTokenPrivileges`, `SetTokenInformation`), ACL APIs (`InitializeAcl`, `AddAce`, `SetEntriesInAclW`, `GetExplicitEntriesFromAclW`), SD APIs (`Get/SetKernelObjectSecurity`, `GetSecurityInfo`), process/thread/object APIs (`CreateProcessAsUserA`, `DuplicateHandle`, `CreateEventA`, registry key APIs).
- Uses Wine test framework macros/helpers (`ok`, `skip`, `win_skip`, `todo_wine`, `broken`, `TEST_GRANTED_ACCESS`, `get_obj_access`, `wait_child_process`, `join_process`).

**Integration Role**
- Acts as a compatibility contract for Wine’s `advapi32` + object manager behavior against Windows.
- Verifies nuanced semantics, not just success/failure:
  - Generic-to-specific access mapping.
  - Privilege-gated SACL operations (`ACCESS_SYSTEM_SECURITY`, `SeSecurityPrivilege`).
  - Token label/linked-token propagation and non-propagation rules.
  - Cross-process `DuplicateHandle` authorization rules.
  - Child process/token inheritance boundaries.

**Risks / Fragility**
- Environment-sensitive tests: admin/UAC state, privilege availability, token elevation mode, OS-version behavior.
- Global side effects and shared names (`"test_event"`, `"test_dup"`, HKLM `SOFTWARE\\Wine\\SACLtest`, temp dirs) can collide under parallel runs.
- Timing sensitivity: waits with fixed `1000ms` (`WaitForSingleObject`) may be flaky under load.
- Some tests intentionally mutate privileges/token defaults; incorrect ordering can cascade failures.

**Study Notes**
- Good reference for real-world Windows security edge cases:
  - `DuplicateHandle` checks caller thread token and target process token semantics.
  - Linked tokens can differ in privileges/default DACL and are newly generated handles each query.
  - Token SD/label inheritance is intentionally limited in several duplication/child-process paths.
  - API parameter-validation behavior is explicitly asserted (`ERROR_INVALID_PARAMETER`, `ERROR_INSUFFICIENT_BUFFER`, `ERROR_INVALID_HANDLE`, etc.).
