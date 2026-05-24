# Research: sources/gaming/wine/dlls/advapi32/tests/service.c

Source group: `group-018428-93cf4d6b0c45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/advapi32/tests/service.c`

**Purpose**
- Comprehensive Wine conformance test suite for Windows Service Control Manager (SCM) APIs in `advapi32`.
- Verifies parameter validation, access-right checks, buffer-sizing contracts, service lifecycle behavior, status/enumeration semantics, security descriptor queries, WoW64 path behavior, and notification callbacks.
- Encodes expected Windows behavior (including version-specific quirks) using `ok`, `todo_wine`, `broken`, and `skip`.

**Important symbols and configuration**
- Global fixtures:
- `spooler = "Spooler"` as a widely available real service anchor.
- `selfname[MAX_PATH]` for self-exec service command lines.
- Dynamic API pointers loaded in `init_function_pointers()`:
- `QueryServiceConfig2A/W`, `ChangeServiceConfig2A/W`, `EnumServicesStatusExA/W`, `QueryServiceStatusEx`, `QueryServiceObjectSecurity`, `NotifyServiceStatusChangeW`, `IsWow64Process`.
- Core test blocks:
- Handle/access tests: `test_open_scm`, `test_open_svc`, `test_close`, `test_LockServiceDatabase`.
- Create/delete semantics: `test_create_delete_svc`, `test_refcount`.
- Name/display mapping + buffer contracts: `test_get_displayname`, `test_get_servicekeyname`.
- Status/enumeration: `test_query_svc`, `test_enum_svc`, `test_enum_svc_ex`.
- Config flows: `test_sequence`, `test_queryconfig2`.
- Runtime behavior: `test_start_stop`, `test_servicenotify`, `test_wow64`, `test_EventLog`.
- Embedded test service:
- `service_main`, `ctrl_handler`, `run_service` used when argv includes `serve`.

**Dependencies**
- Windows service APIs (`winsvc.h`), ACL/security APIs (`aclapi.h`), locale/language APIs, registry/base Win32 headers.
- Wine test framework (`wine/test.h`) and macros for expected divergences.
- Environment/runtime dependencies:
- SCM permissions (many tests require `SC_MANAGER_CREATE_SERVICE`/`GENERIC_ALL`).
- Existing services (`Spooler`, `EventLog`).
- OS/version behavior differences (NT4, Win2k3, Win10 variants).
- WoW64-only branch uses filesystem paths under `C:\windows\syswow64` and `C:\windows\sysnative`.

**Integration role**
- Acts as a regression and compatibility contract for Wine’s `advapi32` service implementation.
- Prevents behavior drift in error codes, rights enforcement, struct packing/buffer sizing, state transitions, and async notification behavior.
- Documents expected Windows edge cases directly in executable assertions, including known Wine gaps (`todo_wine`).

**Risks and fragility**
- Flaky by nature in live systems:
- Service start/stop race conditions; mitigated by retry loops in enumeration tests.
- Privilege-sensitive: can skip or fail under restricted accounts.
- Host-mutating tests:
- Creates/deletes services and temporary files in Windows system dirs (WoW64 path cases).
- Locale/version sensitivity:
- Display names may be localized; explicit handling for non-English/UI language differences.
- Legacy compatibility branches (NT4-specific behavior) complicate maintenance.

**Study notes**
- Good reading order: `START_TEST` flow, then `test_create_delete_svc`, `test_enum_svc(_ex)`, `test_queryconfig2`, `test_start_stop`.
- This file is strong for extracting expected error-code matrices and buffer-size semantics (`ERROR_INSUFFICIENT_BUFFER`, `ERROR_MORE_DATA`, `ERROR_INVALID_PARAMETER`, `ERROR_ACCESS_DENIED`).
- `test_servicenotify` is key for async APC callback semantics and registration/cancellation edge cases.
- `test_refcount` clearly demonstrates “marked for delete” lifecycle tied to open handle count.

