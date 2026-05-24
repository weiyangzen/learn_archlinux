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
