# Research: sources/gaming/wine/dlls/shell32/tests/shelldispatch.c

Source group: `group-019464-62d4951d99f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/shell32/tests/generated.c`
- **Purpose:** Auto-generated ABI conformance test for Shell/COM-related Win32 types; validates `sizeof`, alignment, field offsets, and signedness.
- **Important symbols/config:** `TEST_TYPE_SIZE`, `TEST_TYPE_ALIGN`, `TEST_FIELD_OFFSET`, `TEST_TARGET_*`; `_WIN64` vs non-`_WIN64` split with architecture-specific expectations; `START_TEST(generated)` calls `test_pack()`.
- **Dependencies:** Win32 headers (`windef.h`, `wtypes.h`, `shellapi.h`, `shlobj.h`, etc.) and `wine/test.h` assertions (`C_ASSERT`).
- **Integration role:** Guards Wine header/layout compatibility with Windows ABI so RPC/COM marshalling and Shell structs remain binary-correct.
- **Risks:** Generated file can drift from source generator data; many checks are compile-time-style assertions so coverage depends on compiler behavior/macros (`TYPE_ALIGNMENT` availability); architecture/packing mismatches can be noisy and wide-reaching.
- **Study notes:** Treat this as generated baseline, not hand-maintained logic; focus on the macro framework and `_WIN64` split, then spot-check key structs (`SHELLEXECUTEINFO*`, `SHFILEOPSTRUCT*`, `NOTIFYICONDATA*`, PIDL structs).

### `sources/gaming/wine/dlls/shell32/tests/msg.h`
- **Purpose:** Reusable helper for window message-sequence assertions in tests.
- **Important symbols/config:** `msg_flags_t` (`sent`, `posted`, `optional`, `defwinproc`, `hook`, `id`, etc.); `struct message`; `struct msg_sequence`; `ok_sequence_()` comparator with `todo_wine` handling and optional-message skipping.
- **Dependencies:** `windows.h`, `assert.h`, `wine/test.h`.
- **Integration role:** Provides standardized capture/compare mechanics for UI/message behavior tests across shell32 test files.
- **Risks:** Manual dynamic array growth (`malloc`/`realloc`) with `assert`-only OOM handling; behavior is sensitive to optional-flag ordering; sequence state is mutable and must be flushed correctly.
- **Study notes:** Read `ok_sequence_()` first, then `add_message()` and flush helpers; most test semantics are encoded in flag comparisons.

### `sources/gaming/wine/dlls/shell32/tests/progman_dde.c`
- **Purpose:** End-to-end tests for Program Manager DDE command handling (`CreateGroup`, `AddItem`, `DeleteItem`, `ShowGroup`, `DeleteGroup`, parsing rules, group listing, sanitization).
- **Important symbols/config:** `dde_execute()`, `dde_request()`, `check_exists()`, `check_window_exists()`; `use_common()` logic (admin + Vista-era behavior via `SHGetLocalizedName` probe); `ProgramsDir` selection between `CSIDL_PROGRAMS` and `CSIDL_COMMON_PROGRAMS`.
- **Dependencies:** DDE APIs (`dde.h`, `ddeml.h`), shell APIs (`shlobj.h`), Win32 window/file APIs, `wine/test.h`.
- **Integration role:** Verifies legacy PROGMAN DDE compatibility and parser behavior that some installers/scripts still depend on.
- **Risks:** Environment-sensitive (Explorer/progman availability, privileges, timing/poll loops); mutates real Programs directories in test environment; contains version-dependent expectations and `if (0)` blocks for dangerous cases.
- **Study notes:** Start from `START_TEST(progman_dde)` flow, then `test_parser()` for grammar rules, then lifecycle tests (`test_progman_dde`, `test_progman_dde2`, `test_name_sanitization`).

### `sources/gaming/wine/dlls/shell32/tests/recyclebin.c`
- **Purpose:** Validates recycle-bin query accounting before/after deleting a temp file with undo enabled.
- **Important symbols/config:** Dynamic function pointers `pSHQueryRecycleBinA`, `pSHFileOperationA`; `SHQUERYRBINFO`; `SHFILEOPSTRUCTA` with `FO_DELETE | FOF_ALLOWUNDO`.
- **Dependencies:** `shellapi.h`, Win32 file APIs, `wine/test.h`.
- **Integration role:** Regression coverage for `SHQueryRecycleBinA` and recycle-bin bookkeeping (`i64Size`, `i64NumItems`).
- **Risks:** Assumes recycle-bin semantics exist and are enabled; global/system recycle-bin state can make size/item deltas brittle; ANSI-only test path.
- **Study notes:** Core logic is linear in `test_query_recyclebin()`; key assertion is count/size delta after `SHFileOperationA`.

### `sources/gaming/wine/dlls/shell32/tests/rsrc.rc`
- **Purpose:** Test resource payload for shell folder/resource-loading tests.
- **Important symbols/config:** Neutral language string table with ID `1` => `"Folder Name Resource"`.
- **Dependencies:** Resource headers `windef.h`, `winuser.h`; RC toolchain.
- **Integration role:** Provides deterministic in-test string resource for companion tests that load/resolve resource strings.
- **Risks:** Minimal; only risk is mismatch with tests expecting this exact ID/string.
- **Study notes:** Tiny fixture file; verify consumers reference string ID `1`.

### `sources/gaming/wine/dlls/shell32/tests/shell32_test.h`
- **Purpose:** Shared helper declaration for `.lnk` creation in shell32 tests.
- **Important symbols/config:** `lnk_desc_t` descriptor fields (description, workdir, target path/PIDL, args, showcmd, icon, hotkey); macro `create_lnk(a,b)` forwarding `__LINE__` to `create_lnk_`.
- **Dependencies:** Shell types (`LPITEMIDLIST`, `WCHAR`, etc.) from including translation units.
- **Integration role:** Centralizes shortcut test data shape and call convention, improving consistency across tests.
- **Risks:** Header-only contract; any struct/layout or semantic drift vs implementation can break many tests.
- **Study notes:** Pair this header with the `create_lnk_` definition in source files to understand expected defaults and field precedence (`path` vs `pidl`).

### `sources/gaming/wine/dlls/shell32/tests/shelldispatch.c`
- **Purpose:** Broad COM automation test suite for Shell dispatch interfaces (`IShellDispatch*`, `Folder*`, `FolderItems*`, `ShellWindows`, `ShellFolderViewDual`, `ShellLinkDual2`, service checks, verbs, parse/namespace behavior).
- **Important symbols/config:** `EXPECT_HR`, `EXPECT_REF`; dynamic probe `pSHGetNameFromIDList`; extensive `VARIANT`-driven method coverage; version guards via `broken(...)`, `todo_wine`, and `if (0)` crash-avoid blocks.
- **Dependencies:** `shldisp.h`, `shlobj.h`, `shlwapi.h`, `winsvc.h`, COM (`CoCreateInstance`, `IDispatch`, type info), filesystem/window/service APIs, `wine/test.h`.
- **Integration role:** High-value behavioral compatibility net for shell automation and Explorer integration surfaces used by scripts, installers, and COM clients.
- **Risks:** Large OS-version variance and flaky edges (Explorer state, service state, desktop window behavior); relies on temp filesystem side effects; many TODO/broken expectations indicate known gaps.
- **Study notes:** Read by functional clusters: `test_namespace()` -> `test_items()` -> `test_ShellWindows()` -> `test_ShellLinkObject()`; these contain most interoperability and regression-sensitive logic.

