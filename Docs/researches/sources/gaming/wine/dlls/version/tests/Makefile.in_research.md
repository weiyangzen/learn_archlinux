# Research: sources/gaming/wine/dlls/version/tests/Makefile.in

Source group: `group-019594-398eeb70f76b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/version/tests/Makefile.in`
- **Purpose**: Defines the Wine test DLL build unit for `dlls/version/tests`.
- **Important symbols/config**:
  - `TESTDLL = version.dll`: test module is bound to version API test target.
  - `IMPORTS = version shell32`: links tests against `version` and `shell32` runtime dependencies.
  - `SOURCES = info.c install.c version.rc`: compiles two C test suites plus embedded version resource data.
- **Dependencies**: Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- **Integration role**: Entry point for compiling and registering the version test binary used by Wine conformance runs.
- **Risks**: If `IMPORTS` or source list diverges from actual API usage, tests may fail at load/runtime instead of assertion time.
- **Study notes**: `version.rc` is not decorative; several assertions in `info.c` depend on exact string/version metadata from this resource.

## `sources/gaming/wine/dlls/version/tests/info.c`
- **Purpose**: Large conformance suite for version-resource APIs (`GetFileVersionInfo*`, `VerQueryValue*`, `GetFileVersionInfoEx*`) across ANSI/Unicode, malformed queries, legacy Windows behavior, and WoW64 redirection.
- **Important symbols/config**:
  - Global WoW64 state: `is_wow64`, `system_dir`, `syswow_dir`, function pointers for `Wow64Disable...`/`Revert...`.
  - Error-tolerance macros: `EXPECT_BAD_PATH__NOT_FOUND`, `EXPECT_INVALID__NOT_FOUND` encode cross-version accepted error codes.
  - Key tests:
    - `test_info_size()`: size API behavior for null/empty/real/missing files.
    - `test_info()`: fixed file info retrieval and root-path query variants (`NULL`, `""`, `"\\"`).
    - `test_32bit_win()`: A/W parity and conversion behavior for version blobs.
    - `test_VerQueryValueA()`: path parsing semantics, partial keys, translation-aware string lookup.
    - `test_VerQueryValue_EmptyData()`: crafted resource structure with empty-valued key.
    - `test_extra_block()`: parser handling of appended nonstandard blocks.
    - `test_GetFileVersionInfoEx()`: Ex flags (`FILE_VER_GET_LOCALISED`, `FILE_VER_GET_NEUTRAL`) and MUI language behavior.
    - `test_wow64_redirection()`: loaded-module vs file-path resolution differences under redirection control.
  - `START_TEST(info)` orchestrates capability probing and all test phases.
- **Dependencies**:
  - Win32 APIs from `kernel32`, `version.dll`, resource lookup APIs, heap/memory APIs.
  - Wine test framework (`ok`, `skip`, `todo_wine`, `win_skip`, `trace`).
  - Resource definitions from `verrsrc.h` and test executable version data (`version.rc`).
- **Integration role**: Acts as behavioral contract for Wine’s `version` implementation, including compatibility quirks with NT4/Win2k/XP-era results.
- **Risks**:
  - Highly environment-sensitive (installed files, language packs, WoW64, permissions to copy into system dirs).
  - Some assertions intentionally allow broad error sets; can mask subtle regressions.
  - Contains disabled crash-prone historical cases (`if (0)` blocks), so those paths are intentionally untested.
- **Study notes**:
  - Good reference for real-world ambiguity in Win32 API contracts (success with unchanged `LastError`, multiple valid failure codes).
  - Crafted packed structs (`rsrc_section_t`) are useful for parser-edge-case reasoning without external binaries.
  - WoW64 test demonstrates module-load side effects on version lookup path selection.

## `sources/gaming/wine/dlls/version/tests/install.c`
- **Purpose**: Conformance tests for file installation helper APIs `VerFindFileA` and `VerInstallFileA`.
- **Important symbols/config**:
  - `test_find_file()` exercises many combinations of filename, win/system/app dirs, `VFFF_ISSHAREDFILE`, and expected flags like `VFF_CURNEDEST`, `VFF_BUFFTOOSMALL`.
  - Uses temp file creation/current-directory mutation to test discovery and recommendation behavior.
  - `todo_wine_if(is_wow64)` marks known WoW64 divergence for shared `regedit.exe` cases.
  - `test_install_file()` focuses on invalid-parameter and nonexistent-source behavior; expects `0x10000` and empty temp output.
- **Dependencies**:
  - Version APIs (`VerFindFileA`, `VerInstallFileA`), shell path API (`SHGetSpecialFolderPathA`), filesystem APIs.
  - Wine test harness macros.
- **Integration role**: Validates legacy installer-support semantics in `version.dll`, especially path recommendation logic used by setup tooling.
- **Risks**:
  - Depends on host filesystem layout and permissions; path expectations can vary on unusual Windows-like environments.
  - Uses hardcoded nonexistent drives (`D:\...`) for negative tests; assumptions could be brittle if such paths exist.
  - Mutates current directory during run; may affect later tests if cleanup/regression ordering changes.
- **Study notes**:
  - Strong example of API contract testing by return-flag bitmasks plus buffer-length side effects, not just pass/fail.
  - Highlights historical compatibility pressure around shared-file install decisions.

## `sources/gaming/wine/dlls/version/tests/version.rc`
- **Purpose**: Defines deterministic version resource payload embedded in the test binary.
- **Important symbols/config**:
  - `VS_VERSION_INFO` with `FILEVERSION/PRODUCTVERSION 1,0,0,0`.
  - `StringFileInfo` block `040904E4` (en-US + CP1252) with intentionally overlapping/prefix-like key names (`Product`, `ProductName`, `Original`, `OriginalFilename`, etc.).
  - `VarFileInfo` translation set to `(0x0409, 1252)`.
- **Dependencies**: `winver.h` resource macros/types; consumed by `info.c` query-path tests.
- **Integration role**: Supplies known data shape for strict `VerQueryValueA/W` behavior checks (exact lengths, partial-key failures, translation routing).
- **Risks**:
  - Any key/value/order/content change can invalidate many assertions in `info.c`.
  - Locale/codepage edits alter translation IDs and break hardcoded query strings.
- **Study notes**:
  - The deliberate near-collision key set is central to testing parser correctness for full-key vs partial-key lookup behavior.

