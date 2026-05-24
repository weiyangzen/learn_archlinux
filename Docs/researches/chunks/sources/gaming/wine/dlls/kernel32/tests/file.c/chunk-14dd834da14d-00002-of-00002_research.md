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
