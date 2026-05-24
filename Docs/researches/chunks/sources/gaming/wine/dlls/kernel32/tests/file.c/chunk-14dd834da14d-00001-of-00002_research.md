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
