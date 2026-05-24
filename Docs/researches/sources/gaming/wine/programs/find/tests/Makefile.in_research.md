# Research: sources/gaming/wine/programs/find/tests/Makefile.in

Source group: `group-020363-5445b99fde68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/find/tests/Makefile.in`

### Purpose
Build manifest for the Wine `find` program test module.

### Important symbols/configuration
- `TESTDLL = find.exe`
  - Registers this test binary under Wine’s test infrastructure.
- `IMPORTS = user32`
  - Declares runtime import dependency on `user32`.
- `SOURCES = find.c`
  - Single test source file compiled into this test target.

### Dependencies
- Wine build/test system conventions (`TESTDLL`, `IMPORTS`, `SOURCES` variables).
- `user32` at link/runtime (even though most logic is console/process APIs).

### Integration role
- Minimal wiring layer that makes `find.c` participate in repository-wide test runs for `find.exe` behavior compatibility.

### Risks
- Hidden dependency on Wine build macros/conventions; wrong variable values would silently exclude/incorrectly build tests.
- `user32` import may be historical/indirect; if removed upstream, this file can drift from actual requirements.

### Study notes
- Treat as declarative metadata, not behavior.
- Real coverage scope and edge cases are entirely in `find.c`.


## FILE: `sources/gaming/wine/programs/find/tests/find.c`

### Purpose
End-to-end behavioral tests for `find.exe`, validating command parsing, line matching, file vs stdin behavior, error output, exit codes, newline normalization, and encoding/codepage handling.

### Important symbols/configuration
- Process/pipe harness:
  - `run_find_stdin_()`: launches `find.exe`, feeds stdin via pipe, captures stdout, checks output + exit code.
  - `run_find_file_()`: writes temp file input, appends filename header expectation, invokes stdin runner with file arg.
  - `run_find_file_multi()`: multi-file/invalid-path/open-file scenario coverage.
- Assertion helpers:
  - `check_find_output()`: byte-level comparison with escaped debug rendering for non-printable/CR bytes.
- Encoding helpers:
  - `mangle_text()`: transforms expected bytes through current console codepage path; special-cases UTF-16LE BOM.
  - `run_find_unicode_()` + macros: shared unicode test path for stdin/file.
- Test groups:
  - `test_errors()`, `test_singleline_without_switches()`, `test_multiline()`,
    `test_unicode_support_stdin()`, `test_file_search()`, `test_unicode_support_file()`.
- Gating/known gaps:
  - `todo_wine` marks known Wine discrepancies.
  - `START_TEST(find)` skips error-string tests unless UI language is English.

### Dependencies
- Win32 APIs: `CreateProcessW`, `CreatePipe`, `ReadFile`, `WriteFile`, `GetExitCodeProcess`, temp-file APIs, path/text helpers.
- Wine test framework: `wine/test.h`, `ok_`, `skip`, `todo_wine`, `START_TEST`.
- System locale/codepage state (`GetConsoleCP`, `GetUserDefaultUILanguage`).

### Integration role
- Compatibility contract test for Wine’s `find.exe` implementation against Windows-like semantics.
- Feeds regression coverage for CLI parsing and text handling across encodings and I/O modes.

### Risks
- Locale/codepage sensitivity can cause environment-dependent outcomes.
- Some API return values are unchecked (e.g., `CreateProcessW`, `CreatePipe`, temp-file calls), so failures may produce misleading assertions.
- Fixed-size buffers (`WCHAR buffer[200]`, `cmd[4096]`, path arrays) rely on bounded inputs in tests.
- Output expectations include exact English strings and CRLF formatting, making tests brittle to localization/format drift.
- `todo_wine` sections indicate known incomplete parity (notably quoted args and UTF-16LE BOM handling).

### Study notes
- This is black-box testing via child process, not unit-level function testing.
- The unicode strategy intentionally validates whether searched text survives codepage mangling; when mangling removes `"test"`, expected exit code is forced to failure.
- File-mode assertions prepend the Windows `find` header (`---------- <FILE>`) with uppercase path normalization (`CharUpperA`).

