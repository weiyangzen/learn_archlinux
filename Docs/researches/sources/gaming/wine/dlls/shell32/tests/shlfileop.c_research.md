# Research: sources/gaming/wine/dlls/shell32/tests/shlfileop.c

Source group: `group-019466-a7cb72a35712`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shell32/tests/shlexec.c`

- **Purpose**: Comprehensive compatibility test suite for `ShellExecuteA`/`ShellExecuteExA`, `FindExecutableA`, URL/file URL handling, association/verb resolution, DDE execution flow, command-line parsing, shortcuts, executable launching, and working-directory behavior.
- **Important symbols/configuration**:
  - Global test state: `tmpdir`, `child_file`, `skip_shlexec_tests`, `skip_noassoc_tests`, `dllver`, `is_elevated`.
  - Child-report channel: INI-like output file + event signaling (`hEvent`) for parent/child synchronization.
  - Parsing helpers: `encodeA()/decodeA()`, `getChildString()`, `StrCmpPath()`, `okChild*()` assertions.
  - Core wrappers: `shell_execute_()` and `shell_execute_ex_()` normalize checks, timeout handling, env inheritance checks, and diagnostics via `shell_call`.
  - Registry setup/teardown: `create_test_association*()`, `create_test_verb_dde()`, `delete_test_association()`, recursive `myRegDeleteTreeA()`.
  - DDE machinery: callback `ddeCb`, shared map `"winetest_shlexec_dde_map"`, event `"winetest_shlexec_dde_ready"`, and IAT hook `hook_WaitForInputIdle()`.
  - Large behavior matrices: `filename_tests`, `cmdline_tests`, `argify_tests`, `fileurl_tests`, `dde_tests`, `dde_default_app_tests`.
- **Dependencies**:
  - Win32/Shell APIs: `ShellExecute*`, `FindExecutableA`, registry APIs, profile APIs, process APIs, DDEML (`Dde*`), URL/protocol associations.
  - COM/bootstrap pieces: `CoInitialize`, shortcut creation via `create_lnk` from `shell32_test.h`.
  - Wine test harness macros: `ok`, `todo_wine`, `broken`, `win_skip`.
- **Integration role**:
  - Acts as a behavioral contract for Wine `shell32` execution semantics across legacy/new Windows variants, especially around edge parsing and DDE timing.
  - Validates both success paths and historical quirks (NT4/Win9x/XP/Vista+/Win10 differences).
- **Risks / fragility points**:
  - Timing/race sensitivity in DDE tests (explicit workaround for Win10 `WaitForInputIdle` race).
  - Uses fixed-size buffers + `sprintf/vsprintf`; safe in test context but still brittle.
  - Modifies `HKCR` and filesystem state; cleanup failures can cascade into later tests.
  - Platform-conditional `todo_wine`/`broken` expectations can hide regressions if baselines drift.
- **Study notes**:
  - Key insight: `ShellExecute` argument construction is distinct from both `CreateProcess` and `CommandLineToArgvW`.
  - `%1/%2/%*` and `%~n` expansion rules are deeply tested; use this file as reference for verb command templating behavior.
  - The child INI-report pattern is reusable for other process-launch conformance tests.

## FILE: `sources/gaming/wine/dlls/shell32/tests/shlfileop.c`

- **Purpose**: Broad conformance tests for shell file operations (`SHFileOperationA/W`) plus related shell APIs (`SHGetFileInfo`, `SHCreateDirectoryEx`, `SHPathPrepareForWrite`, `SHGetNewLinkInfo`, `Shell_MergeMenus`) and modern `IFileOperation` progress notifications.
- **Important symbols/configuration**:
  - Test scaffolding: `init_shfo_tests()` / `clean_after_shfo_tests()` build and tear down dense file/dir fixtures.
  - Path marshaling: `set_curr_dir_path()` builds required double-null-terminated lists for `pFrom`/`pTo`.
  - Unified op checker: `check_file_operation_()` validates return code + `fAnyOperationsAborted`.
  - Legacy compatibility flags/errors: `DE_*` constants, `old_shell32` detection (`is_old_shell32()`).
  - Extensive scenario coverage per operation:
    - `test_delete`, `test_rename`, `test_copy`, `test_move` (wildcards, multi-dest, null/empty, invalid names, subtree/self moves).
    - `test_unicode` for W-API behavior and last-error behavior.
    - `test_get_file_info*` for struct-field semantics/icon lists/flag interactions.
  - COM notification harness:
    - `progress_sink` implementing `IFileOperationProgressSink`.
    - `progress_expected_notification` tables and strict sequence checking in `test_file_operation()`.
- **Dependencies**:
  - Shell and common controls: `shellapi.h`, `shlwapi.h`, `shlobj.h`, `commoncontrols.h`.
  - COM interfaces: `IFileOperation`, `IShellItem`, `IPersistIDList`, `IImageList`.
  - Standard Win32 filesystem/menu APIs and Wine test framework.
- **Integration role**:
  - Verifies Wine shell32 behavior from Win9x-era `SHFileOperation` quirks through Vista+ `IFileOperation` semantics.
  - Provides regression protection for copy/move/delete/rename edge cases and shell metadata APIs.
- **Risks / fragility points**:
  - Heavy filesystem mutation in current dir and absolute `C:\` locations (`c:\testdir3`, Unicode path), sensitive to permissions/policy.
  - Some tests are OS-version specific or skipped due hangs/quirks (e.g., rename on older Windows behavior).
  - Cleanup complexity is high; residue can impact downstream tests.
  - Return-code ambiguity across versions requires `broken()` allowances, which may obscure new deviations.
- **Study notes**:
  - `SHFileOperation` semantics are non-intuitive for multi-source/multi-target combinations; this file is effectively a behavior matrix.
  - Critical detail: many APIs return success while `GetLastError()` is reset/unchanged; tests assert this explicitly.
  - The `IFileOperationProgressSink` section is a strong reference for expected callback ordering and TSF/COPYENGINE result patterns.

