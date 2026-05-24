# Research: sources/gaming/wine/dlls/ntdll/tests/file.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/ntdll/tests/file.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/tests/file.c/chunk-65fe96fd3c50-00001-of-00002_research.md` |
| 2 | 262144-378478 | `Docs/researches/chunks/sources/gaming/wine/dlls/ntdll/tests/file.c/chunk-65fe96fd3c50-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-65fe96fd3c50-00001-of-00002`

### `sources/gaming/wine/dlls/ntdll/tests/file.c` (chunk `00001/00002`)
**Scope note:** This chunk is a large partial view of Wine’s `ntdll` file-API conformance tests; it ends mid-function (`test_read_write`).

- **Purpose**
  - Validates Windows NT file semantics at the `Nt*` layer (not just Win32 wrappers), including open/create modes, read/write, delete/disposition, rename/link, completion ports/APCs, file metadata queries, and volume info.
  - Encodes expected NTSTATUS behavior across OS versions (`broken(...)`, `todo_wine`, `win_skip`, `flaky`) to track Wine/Windows divergences.

- **Important symbols / configuration**
  - Dynamic NTDLL imports via function pointers (`pNtCreateFile`, `pNtSetInformationFile`, `pNtQueryInformationFile`, `pNtRemoveIoCompletionEx`, etc.) because no standard import lib assumption.
  - Helpers:
    - `create_temp_file()` for temp handles (`FILE_FLAG_DELETE_ON_CLOSE`).
    - `get_pending_msgs()` for IOCP queue depth.
    - APC callbacks (`apc`, `user_apc_proc`) for alertable I/O behavior.
    - `nt_get_file_attrs()`, `rename_file()`, `delete_object()`.
  - Test constants: `CKEY_FIRST/SECOND`, `CVALUE_FIRST`, `TEST_BUF_LEN`, `TEST_OVERLAPPED_READ_SIZE`.
  - Heavy use of `OBJECT_ATTRIBUTES`, `UNICODE_STRING`, `IO_STATUS_BLOCK`, `FILE_*_INFORMATION` structs, and `FILE_INFORMATION_CLASS` / `FS_INFORMATION_CLASS` variants.

- **Dependencies**
  - Wine test harness: `wine/test.h` macros (`ok`, `todo_wine`, `win_skip`, `broken`, `flaky`).
  - Windows headers/APIs: `winternl.h`, `ntifs.h`, `winioctl.h`, `winuser.h`, `winnls.h`, plus Win32 file/pipe/IOCP APIs.
  - Runtime/environment assumptions in some tests: temp filesystem behavior, WoW64 redirection availability, specific FS traits (several checks assume NTFS-like values).

- **Integration role**
  - Acts as a behavioral spec and regression net for Wine’s `ntdll` file subsystem.
  - Exercises both direct NT syscalls and interactions with Win32-visible effects (sharing, delete-pending visibility, hard links/renames, completion signaling).
  - Provides compatibility mapping for legacy/newer Windows behavior (e.g., `FileDispositionInformationEx`, `FileRenameInformationEx`, `FileFsFullSizeInformationEx`).

- **Key risk areas in this chunk**
  - **Flaky/time-sensitive async paths:** APC ordering, event signaling, and completion port delivery depend on timing and thread alertable state.
  - **Environment-coupled assertions:** fixed sector/allocation expectations and filesystem capability assumptions can fail outside expected CI environments.
  - **Version-fragile status checks:** many branches tolerate multiple NTSTATUS values; changing kernel behavior can break strict assertions.
  - **Huge scenario density:** rename/link/disposition matrices are extensive; easy to miss edge-case regressions when modifying core file semantics.

- **Study notes**
  - Use this file as a status-code reference matrix for `NtCreateFile` dispositions and `NtSetInformationFile` classes.
  - Pay attention to `RootDirectory` + relative name cases; many subtle path-resolution behaviors are validated here.
  - The IO completion tests clarify priority/interaction rules between queued APCs and completion port packets.
  - `todo_wine` markers identify known Wine gaps; good starting points for implementation work in `ntdll`/server file handling.

### Chunk 2: `chunk-65fe96fd3c50-00002-of-00002`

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
