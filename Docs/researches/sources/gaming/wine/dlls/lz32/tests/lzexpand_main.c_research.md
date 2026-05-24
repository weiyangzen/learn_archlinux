# Research: sources/gaming/wine/dlls/lz32/tests/lzexpand_main.c

Source group: `group-018987-fe9aaa5cb175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/lz32/tests/Makefile.in`

**Purpose**
- Declares the Wine test module for `lz32.dll` and includes a single test source file.

**Important symbols/configuration**
- `TESTDLL = lz32.dll`: binds this test binary to the `lz32` DLL target.
- `IMPORTS = lz32`: links test code against the `lz32` API under test.
- `SOURCES = lzexpand_main.c`: only one compilation unit drives all test coverage here.

**Dependencies**
- Wine test build system conventions (`TESTDLL`, `IMPORTS`, `SOURCES`).
- Runtime dependency on `lz32` implementation being available.

**Integration role**
- Entry-point manifest for this test suite; without this file, `lzexpand_main.c` would not be built/executed in Wine’s test harness.

**Risks**
- Very narrow source set means all coverage depends on one file; no split by feature area.
- If `IMPORTS` drifts from actual DLL linkage needs, tests may fail at load/runtime rather than logic assertions.

**Study notes**
- Useful as a quick map of test ownership: this folder’s behavior is entirely defined by `lzexpand_main.c`.


### FILE: `sources/gaming/wine/dlls/lz32/tests/lzexpand_main.c`

**Purpose**
- End-to-end unit tests for legacy `lz32` APIs: `LZOpenFileA/W`, `LZRead`, `LZCopy`, plus filename fallback behavior for compressed-file naming (`*._`/trailing underscore patterns).

**Important symbols/configuration**
- Test fixtures:
  - File name variants (`filename`, `dotless`, `extless`, `_terminated`) in both ANSI and wide-char forms.
  - `compressed_file[]`: hardcoded SZDD-compressed payload.
  - `uncompressed_data`: expected decompressed text (`"This is a test file."`).
- Core helpers:
  - `full_file_path_name_in_a_CWD(...)`: builds expected absolute path, optionally short 8.3 path.
  - `create_file` / `delete_file` and `create_fileW` / `delete_fileW`: fixture lifecycle via `LZOpenFile*`.
- Main test blocks:
  - `test_LZOpenFileA`, `test_LZOpenFileW`: open/create/read/write/exist/delete semantics and `OFSTRUCT` field validation.
  - `*_existing_compressed` / `*_nonexisting_compressed`: compressed-name fallback resolution and error-path checks.
  - `test_LZRead`: decompression read correctness and EOF behavior (`todo_wine` marks known divergence).
  - `test_LZCopy`: copy+decompress path from compressed source to plain destination.
- Harness entry:
  - `START_TEST(lzexpand_main)` allocates shared buffer, runs all tests, frees buffer.

**Dependencies**
- Win32/Wine APIs: `LZOpenFileA/W`, `LZRead`, `LZCopy`, `LZClose`, `CreateFileA`, `WriteFile`, `ReadFile`, `DeleteFileA`, `GetFileAttributesA/W`, `GetCurrentDirectoryA`, `GetShortPathNameA`, `HeapAlloc/HeapFree`.
- Wine test framework macros: `ok`, `todo_wine`, `win_skip`, `START_TEST`.
- `OFSTRUCT` semantics from `winbase`/`lzexpand` headers.

**Integration role**
- Acts as behavioral contract for Wine’s `lz32` compatibility with Windows, especially around:
  - filename fallback rules for compressed files,
  - `OFSTRUCT` output fields and error propagation,
  - decompression correctness and copy semantics.
- Provides regression coverage for both ANSI and Unicode entry points.

**Risks**
- OS-version differences are explicitly acknowledged in comments; some expectations may be historically variant.
- Path-format sensitivity (long vs short path) can make assertions environment-dependent.
- `todo_wine` indicates known mismatch: EOF handling in `LZRead` differs from expected Windows behavior.
- Fixed fixture names in current directory can collide under parallel or non-isolated test execution.

**Study notes**
- Good focal points for deeper source research:
  - Wine `lz32` implementation paths handling `OF_EXIST` fallback to `xx_`.
  - Why `LZOpenFileW` still returns ANSI path via `OFSTRUCT.szPathName` and compatibility implications.
  - EOF/error contract for `LZRead` to resolve `todo_wine`.


