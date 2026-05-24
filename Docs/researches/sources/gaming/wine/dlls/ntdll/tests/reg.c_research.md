# Research: sources/gaming/wine/dlls/ntdll/tests/reg.c

Source group: `group-019251-70dbdba51096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/ntdll/tests/reg.c`

**Purpose**
- Comprehensive Wine unit test suite for low-level registry behavior exposed by `ntdll` (`Nt*` + `Rtl*` APIs), validating Windows-compatible status codes, edge cases, and WOW64/symlink semantics.

**Important symbols / configuration**
- Dynamic API loading via `InitFunctionPtrs()` and `GetProcAddress`; hard-fails for required exports, soft-detects optional ones (`NtQueryLicenseValue`, `NtOpenKeyEx`, `NtNotifyChangeMultipleKeys`).
- Global test root: `winetestpath` (current user key path + `\WineTest`), created once in `START_TEST`.
- Core helpers:
  - `get_key_value()`, `check_key_value()` for value assertions.
  - `check_enum_value()` for subkey enumeration assertions.
  - `check_subkeys()` for rename validation.
  - `set_privileges()` for `SE_RESTORE_NAME` / `SE_BACKUP_NAME`.
- Large table-driven block: `query_reg_values_tests[]` + `query_routine()` to exercise `RtlQueryRegistryValues` flags (`DIRECT`, `NOEXPAND`, `NOVALUE`, `REQUIRED`, `DELETE`, `SUBKEY`, defaults, type/size handling).
- Uses Wine test macros `ok`, `todo_wine`, `broken`, `win_skip` for cross-version tolerance.

**Dependencies**
- Windows/Wine NT headers and status constants (`ntstatus.h`, `winternl.h`, `winreg.h`, etc.).
- Wine test harness (`wine/test.h`).
- Mix of `ntdll` native calls and Win32 registry helpers (`RegSetKeyValueW`, `RegDeleteTreeW`, `RegSaveKeyW`).

**Integration role**
- Acts as behavioral contract coverage for Wine `ntdll` registry implementation.
- Captures compatibility nuances across Windows versions (many expected-status alternatives and `broken(...)` notes).
- Validates advanced paths: key deletion semantics, value query buffer contracts, notification APIs, symbolic link keys, WOW64 redirection/reflection, key rename, and hive loading (`NtLoadKeyEx`).

**Risks / fragile points**
- Environment-sensitive tests:
  - WOW64-only logic in `test_redirection()`.
  - Privilege-dependent hive load/save (`test_NtRegLoadKeyEx()`).
  - Access restrictions under `HKLM\Software\...` paths can cause skips.
- Known OS-version variance handled inline; future changes may require expectation updates.
- Some crash-prone Windows behaviors are documented and intentionally disabled (`if (0)` blocks).
- Heavy reliance on exact NTSTATUS values; small kernel behavior differences can cause noisy failures.

**Study notes**
- Good reference for NT registry status-code matrix and object attribute/path parsing rules.
- `RtlQueryRegistryValues` section is the densest logic and best starting point for understanding callback/direct modes and default-data behavior.
- Symlink + WOW64 tests encode subtle real-world compatibility behavior likely to regress in emulation layers.


