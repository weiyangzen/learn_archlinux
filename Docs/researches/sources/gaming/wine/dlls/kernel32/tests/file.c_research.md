# Research: sources/gaming/wine/dlls/kernel32/tests/file.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/kernel32/tests/file.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernel32/tests/file.c/chunk-14dd834da14d-00001-of-00002_research.md` |
| 2 | 262144-306191 | `Docs/researches/chunks/sources/gaming/wine/dlls/kernel32/tests/file.c/chunk-14dd834da14d-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-14dd834da14d-00001-of-00002`

### `sources/gaming/wine/dlls/kernel32/tests/file.c` (chunk 1 of 2)

**Purpose**
- Large Wine conformance test module for `kernel32`/file I/O behavior, comparing Wine vs Windows semantics across legacy and modern APIs.
- Encodes expected return values, `GetLastError()` codes, sharing/locking rules, path normalization, rename/replace semantics, async I/O, and privilege-sensitive operations.

**Important symbols / configuration**
- Dynamic API resolution in `InitFunctionPointers()` for optional APIs:
  - `pCopyFile2`, `pCreateFile2`, `pGetFinalPathNameByHandle[A/W]`, `pSetFileInformationByHandle`, `pOpenFileById`, `pReOpenFile`, etc.
- Core fixtures/helpers:
  - `filename` global test path buffer, `sillytext` payload, `struct test_list` (expected error tables), `create_file()`, `get_nt_pathW()`, `dumpmem()`.
- Behavioral model helpers:
  - `map_file_access()`, `is_sharing_compatible()`, `is_sharing_map_compatible()`, `file_map_access()`, `is_access_compatible()`.
- Compatibility markers:
  - Heavy use of `todo_wine`, `broken()`, `win_skip()` for version/OS divergence and unimplemented behavior.

**Dependencies**
- Win32 + NT APIs: `CreateFile*`, `CopyFile*`, `MoveFile*`, `ReplaceFile*`, `LockFile*`, `ReadFileScatter`/`WriteFileGather`, `GetFileInformationByHandleEx`, `SetFileInformationByHandle`, `NtCreateFile`, `NtUnlockFile`.
- Wine test harness: `wine/test.h` macros (`ok`, `trace`, `skip`, `todo_wine`).
- Headers include `winbase.h`, `winioctl.h`, `winternl.h`, `fileapi.h`, `ddk/ntifs.h`.

**Integration role**
- Acts as a specification-like regression suite for Wine’s `kernel32` file layer and NT path/handle translation behavior.
- Guards subtle compatibility contracts:
  - path parsing and wildcard rules,
  - open/share matrix correctness,
  - error code fidelity,
  - overlapped/APC completion semantics,
  - file metadata and rename/replace edge cases.

**Risks / fragility points**
- Environment-sensitive tests:
  - requires volume/device access in some paths (`\\?\X:`, volume GUID), admin/privilege cases (`SE_MANAGE_VOLUME_NAME`), filesystem-specific behavior.
- Timing-sensitive checks (`Sleep(30)` for write timestamps).
- Cross-version divergence handled via `broken()`/`todo_wine`; failures may be legitimate platform differences.
- Hardcoded drive assumptions (`C:` substitutions, Windows dir drive) can fail in unusual setups.
- Complex cleanup/stateful operations (mapped files, delete-on-close, rename chains) can cascade failures if earlier steps fail.

**Study notes**
- This chunk covers many major groups: legacy `_l*` APIs, `CreateFile[A/W/2]`, `CopyFile[A/W/2/Ex]`, `MoveFile[A/W]`, `DeleteFile[A/W]`, locking, file mapping, sharing/access matrices, async I/O (`GetOverlappedResult[Ex]`, APC), `GetFinalPathNameByHandle[A/W]`, `Get/SetFileInformationByHandle(Ex)`, `OpenFileById`, `ReOpenFile`, `SetFileValidData`, `ReplaceFile[A/W]`.
- The combinatorial tables (`test_file_sharing`, `test_overlapped`, `test_CreateFile`, `test_file_access`) are especially valuable as executable compatibility documentation.
- Chunk ends mid-function at `test_GetFileAttributesExW`; remaining behavior is in chunk 2.

### Chunk 2: `chunk-14dd834da14d-00002-of-00002`

## `sources/gaming/wine/dlls/kernel32/tests/file.c` (chunk-14dd834da14d-00002-of-00002)

### Purpose
This chunk is the tail of Wine’s `kernel32` file API test suite. It validates Windows-compatible behavior for:
- IO completion ports (`PostQueuedCompletionStatus`, `GetQueuedCompletionStatus[Ex]`)
- Overlapped/no-buffering reads and EOF behavior
- Read-only file access rules
- Stream enumeration edge cases (`FindFirstStreamW`)
- File time mutation semantics (`SetFileTime`)
- Hard links, moves/replaces, symbolic links, and POSIX-semantics flags
- Test registration in `START_TEST(file)`

### Important symbols and configuration
- `test_post_completion()`: checks queue semantics, timeout/error codes, APC interruption behavior (`WAIT_TIMEOUT`, `WAIT_IO_COMPLETION`), and Vista-specific divergence via `broken(...)`.
- `test_overlapped_read()`: uses `FILE_FLAG_OVERLAPPED | FILE_FLAG_NO_BUFFERING`; validates `ERROR_IO_PENDING` and EOF completion differences across OS versions.
- `test_file_readonly_access()`: enforces readonly behavior against `GENERIC_WRITE`, `DELETE`, `FILE_FLAG_DELETE_ON_CLOSE`.
- `test_hard_link()`, `test_move_file()`: verify exact Win32 error mappings (`ERROR_ALREADY_EXISTS`, `ERROR_ACCESS_DENIED`, `ERROR_SHARING_VIOLATION`).
- `test_eof()`: deeply probes `SetEndOfFile`, sparse/zero-fill effects, mapped-file constraints (`ERROR_USER_MAPPED_FILE`), and overlapped EOF status.
- `test_symbolic_link()`: privilege-dependent (`SeCreateSymbolicLinkPrivilege`), inspects reparse payload via `NtFsControlFile(FSCTL_GET_REPARSE_POINT)`.
- `test_posix_semantics()`: matrix over create dispositions and `FILE_FLAG_POSIX_SEMANTICS`/`FILE_FLAG_BACKUP_SEMANTICS`.
- `START_TEST(file)`: central orchestrator; this chunk shows this file’s test list includes all above functions.

### Dependencies
- Win32 APIs: file, directory, mapping, overlapped I/O, completion port, token/privilege, reparse-point APIs.
- NT layer calls: `NtQueryInformationFile`, `NtFsControlFile` and NTSTATUS constants.
- Wine test harness macros/utilities: `ok`, `todo_wine`, `broken`, `win_skip`, `winetest_push_context/pop_context`, debug string helpers.
- Optional function pointers initialized earlier (`InitFunctionPointers()`), e.g., `pGetQueuedCompletionStatusEx`, `pFindFirstStreamW`.

### Integration role
This chunk provides high-value compatibility assertions for subtle filesystem/kernel32 behavior and platform/version divergences. It is part of regression protection for Wine’s file API emulation and documents expected Windows edge-case semantics through executable tests.

### Risks and fragility points
- Environment-sensitive tests: permissions (symlink privilege), filesystem capabilities, sharing/mapping behavior.
- Version-dependent outcomes encoded with `broken(...)` / comments; future Windows/Wine behavior drift can cause flaky expectations.
- Hardcoded paths (e.g., `C:\windows`) and temp-directory reliance may be brittle in constrained CI environments.
- Timing/asynchrony (`APC`, overlapped completion) can expose race-sensitive failures.

### Study notes
- Read `test_eof()` and `test_symbolic_link()` first for the most nuanced behavior contracts.
- Use the expected error-code assertions as a compatibility checklist when implementing kernel32/file changes.
- `START_TEST(file)` is a map of coverage scope; this chunk is the final registration segment of a much larger file.
