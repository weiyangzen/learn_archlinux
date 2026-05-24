# Research: sources/gaming/wine/programs/fc/tests/Makefile.in

Source group: `group-020361-3ddd513ff5e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/fc/tests/Makefile.in`
- **Purpose:** Declares Wine test build inputs for `fc` program tests.
- **Important symbols/configuration:**
- `TESTDLL = fc.exe` sets the test module target name.
- `SOURCES = fc.c` includes a single test source file.
- **Dependencies:** Wine test build system conventions (`TESTDLL`, `SOURCES`) and the `fc.c` test implementation.
- **Integration role:** Hooks this test into Wine’s test harness so `fc` behavior is validated during test runs.
- **Risks:** Minimal file-level risk; misnaming target/source would silently exclude or break test compilation.
- **Study notes:** This is purely wiring; all behavioral coverage is in `fc.c`.

### `sources/gaming/wine/programs/fc/tests/fc.c`
- **Purpose:** End-to-end functional test for `fc.exe` diff output and exit codes using temporary files and captured stdout/stderr.
- **Important symbols/configuration:**
- `MAX_BUF` (512) bounds captured output buffers.
- Global temp/output state: `tmpfile1`, `tmpfile2`, `stdout_buf`, `stderr_buf`, `stdout_size`, `stderr_size`.
- Helpers:
- `read_all_from_handle()` reads child pipe output into fixed buffer.
- `create_temp_file()` and `write_to_file()` prepare test files.
- `run_fc()` spawns `fc.exe file1 file2`, captures stdio, returns process exit code.
- Output validators:
- `check_nodiff()` validates exact “no differences” English output format.
- `check_diff()` validates exact diff block format (`Comparing files`, `*****` sections, CRLF expectations).
- Test driver:
- `test_diff_output()` table-drives 15 scenarios (empty files, added/removed lines, substitutions, tabs, newline/CRLF variants).
- `START_TEST(fc)` enforces English UI locale, creates temp files, runs tests, cleans up.
- **Dependencies:**
- Win32 APIs: file/process/pipe primitives (`CreateProcessA`, `CreatePipe`, `ReadFile`, `GetExitCodeProcess`, etc.).
- Wine test framework: `ok`, `skip`, `todo_wine_if`, `START_TEST`, `ARRAY_SIZE`.
- Locale constants/macros: `GetUserDefaultUILanguage`, `PRIMARYLANGID`, `LANG_ENGLISH`.
- **Integration role:** Validates Wine’s `fc` command compatibility against expected Windows-like CLI behavior, including output text shape and exit code semantics.
- **Risks:**
- Locale-fragile by design: string matching requires English UI.
- Output-fragile: strict CRLF/text matching may break on harmless formatting changes.
- Buffer limit risk: `MAX_BUF` can fail if output exceeds 512 bytes (`insufficient buffer` path).
- Safety gap: unchecked `strchr(...)+1` assumes expected newlines exist; malformed output could cause invalid pointer use in checks.
- One scenario (`tests[10]`) marked `todo_wine_if`, indicating known divergence/unstable behavior.
- **Study notes:**
- This is black-box process-level testing, not unit testing internal algorithms.
- The test matrix is the key spec artifact: it documents how line-level diffs are expected to be grouped and printed.
- Stderr is expected empty for all listed cases; non-empty stderr is treated as abnormal.

