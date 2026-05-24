## `sources/gaming/wine/dlls/ntdll/tests/file.c` (chunk `...00002-of-00002`)

### Purpose
This chunk is the back half of Wine’s `ntdll` file-behavior conformance suite. It stress-tests Windows-compatible semantics for:
- sync vs overlapped file I/O (`ReadFile`/`WriteFile` and `NtReadFile`/`NtWriteFile`)
- EOF/zero-length reads and invalid parameter handling
- `NtFsControlFile` IOCTL behavior (including reparse-point operations)
- flush/query EA/read-only/mailslot edge cases
- custom and symlink reparse tags, path resolution, copy/move/delete/link interactions
- `NtSetIoCompletionEx` reserve-object semantics
- section mapping with `SEC_RESERVE` and file growth behavior

### Important symbols and configuration
- Test entry points defined here: `test_ioctl`, `test_flush_buffers_file`, `test_query_ea`, `test_file_readonly_access`, `test_mailslot_name`, `test_reparse_points`, `test_set_io_completion_ex`, `test_file_map_large_size`.
- Reparse helpers: `init_reparse_custom`, `init_reparse_mount_point`, `init_reparse_symlink`.
- Native APIs loaded dynamically in `START_TEST(file)` via `GetProcAddress` from `ntdll`/`kernel32`.
- Version-variance handling is explicit through `broken(...)` and many `todo_wine` assertions.
- Uses NT status-oriented validation (`STATUS_*`) alongside Win32 errors (`ERROR_*`).
- Symlink tests require `SeCreateSymbolicLinkPrivilege` (`AdjustTokenPrivileges` path).

### Dependencies
- Wine test framework macros (`ok`, `todo_wine`, `win_skip`, `broken`).
- NT structs/types: `IO_STATUS_BLOCK`, `OBJECT_ATTRIBUTES`, `UNICODE_STRING`, `REPARSE_DATA_BUFFER`, `REPARSE_GUID_DATA_BUFFER`, `FILE_*_INFORMATION`.
- Filesystem/OS capabilities: temp path/NT path conversion, reparse-point support on volume (`FILE_SUPPORTS_REPARSE_POINTS`), privilege model.
- Kernel object APIs: events, IO completion ports, reserve objects, section mapping.

### Integration role
This chunk defines expected Windows behavior contracts that Wine’s `ntdll` + server/filesystem layers must satisfy. It is both:
- a regression net for low-level I/O/reparse semantics
- a specification proxy for undocumented/underspecified edge behavior across Windows versions

### Risks and fragility points
- Highly environment-sensitive: privilege elevation, filesystem type, OS-version quirks.
- Some assertions intentionally tolerate divergent legacy behavior; failures can be subtle interpretation issues.
- Reparse tests are complex and stateful; cleanup/order mistakes can cascade.
- Async I/O tests depend on timing/signal semantics (`STATUS_PENDING`, wait results).

### Study notes
- Read this chunk as behavior matrices: `(API, flags, handle type, offset/size) -> (NTSTATUS, LastError, IO fields, file pointer effects)`.
- Track path-mode differences carefully: opened reparse point vs resolved target (`FILE_OPEN_REPARSE_POINT`, `FILE_FLAG_OPEN_REPARSE_POINT`).
- Treat `todo_wine` blocks as known compatibility gaps and likely implementation roadmap items.
- Correlate failures with specific syscall layers (`Nt*` direct vs Win32 wrappers) to isolate where behavior diverges.
