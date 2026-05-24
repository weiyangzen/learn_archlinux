# Research: sources/gaming/wine/programs/cmd/tests/test_builtins.bat.exp

Source group: `group-020344-893900d9a4af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/cmd/tests/Makefile.in`
- **Purpose:** Declares the `cmd.exe` test module build inputs.
- **Important config/symbols:** `TESTDLL = cmd.exe`; `SOURCES = batch.c directory.c rsrc.rc`.
- **Dependencies:** Wine test build system conventions for `Makefile.in`.
- **Integration role:** Wires C test runners plus resource script into one test DLL/executable target.
- **Risks/study notes:** Small but critical registry of test sources; adding/removing test files must be reflected here or tests silently won’t build/run.

### `sources/gaming/wine/programs/cmd/tests/batch.c`
- **Purpose:** Core harness for resource-driven `.cmd/.bat` behavioral tests; executes scripts and compares output against `.exp`.
- **Important symbols/configuration:**
  - Path placeholders: `@pwd@`, `@drive@`, `@path@`, `@shortpath@`.
  - Escape placeholders: `@space@`, `@spaces@`, `@tab@`, `@formfeed@`, `@\xHH@`.
  - Compatibility controls: `@todo_wine@`, `@or_broken@`, resync marker `---`.
  - Main flow: `run_test()` -> `run_cmd()` -> `map_file()` -> `test_output()`/`compare_line()`.
- **Dependencies:** Win32 APIs (`CreateProcessA`, file mapping, resources), Wine test macros (`ok`, `todo_wine_if`, `broken`, `win_skip`), resources from `rsrc.rc`.
- **Integration role:** Executes embedded scripts (`TESTCMD`) with expected outputs (`TESTOUT`), or single-file mode via CLI args.
- **Risks:** Line-ending and locale/path normalization complexity; output race workaround (`map_file` retry loop); parser correctness for placeholder tokens is central to false pass/fail rates.
- **Study notes:** This file defines the “expectation language” used by all `.exp` files.

### `sources/gaming/wine/programs/cmd/tests/directory.c`
- **Purpose:** Focused tests for `cmd.exe /c dir ...` behavior, including stderr/stdout split, exit codes, and timestamp formatting.
- **Important symbols/configuration:**
  - Buffers: `stdout_buffer`, `stderr_buffer`, `MAX_BUFFER`.
  - Runner: `_run_dir()` spawns `cmd.exe /d /c dir ...` with captured pipes.
  - Validators: `test_basic()`, `test_timestamp()`, `find_line()` + `match_timestamp()`.
- **Dependencies:** Win32 process/pipe/time APIs, locale date/time format queries, Wine test macros.
- **Integration role:** Complements broad script-based tests with direct C-level assertions for `dir`.
- **Risks:** Locale-dependent timestamp checks are partially guarded by `skip`; fixed-size command buffer (`char cmd[256]`) can truncate long command lines.
- **Study notes:** Good example of targeted command-specific testing outside the generic resource harness.

### `sources/gaming/wine/programs/cmd/tests/rsrc.rc`
- **Purpose:** Embeds test scripts and expected outputs as resources.
- **Important symbols/configuration:** Resource types `TESTCMD` and `TESTOUT`; `@makedep` comments track file dependencies.
- **Dependencies:** Resource compiler + listed script/expected files.
- **Integration role:** `batch.c` enumerates `TESTCMD` resources and matches `<name>.exp` in `TESTOUT`.
- **Risks/study notes:** Any script added without matching `.exp` (or vice versa) is skipped/fails at runtime.

### `sources/gaming/wine/programs/cmd/tests/test_builtins.bat`
- **Purpose:** Large compatibility script testing `cmd` built-ins and command semantics under batch-file mode.
- **Important symbols/configuration:**
  - Uses `setlocal EnableDelayedExpansion`.
  - Repeated status probe pattern: `call :setError ... && ... || ...`.
  - Covers many commands: `echo`, `if/for`, `call`, `start`, `type`, `copy`, `move`, `mkdir`, `rmdir`, `set`, `choice`, etc.
- **Dependencies:** External commands/tools (`cmd.exe`, `choice`, sometimes `certutil`/others depending on sections), filesystem side effects.
- **Integration role:** One of the main workloads consumed by `batch.c` and validated by `.bat.exp`.
- **Risks:** Highly stateful; depends on environment, privileges, locale, and command availability; comments mark intentionally skipped popup/elevated cases.
- **Study notes:** Marked as duplicated with `test_builtins.cmd` for success/failure blocks; changes should stay synchronized.

### `sources/gaming/wine/programs/cmd/tests/test_builtins.bat.exp`
- **Purpose:** Expected output oracle for `test_builtins.bat`.
- **Important symbols/configuration:** Uses harness tokens (`@pwd@`, `@space@`, `@todo_wine@`, `@formfeed@`, `@or_broken@`) rather than literal machine-specific values.
- **Dependencies:** Parsed by `batch.c` comparison engine.
- **Integration role:** Encodes accepted Wine/native divergence and nondeterministic alternatives.
- **Risks:** Fragile to command text changes/order changes in source script; `@or_broken@` branches can mask regressions if overused.
- **Study notes:** Read alongside `compare_line()`/`test_output()` to understand matching semantics.

### `sources/gaming/wine/programs/cmd/tests/test_builtins.cmd`
- **Purpose:** Comprehensive master script for `cmd` parser/execution semantics, echoing, redirection, quoting, control flow, variable expansion, `for` modes, file ops, `set /a`, etc.
- **Important symbols/configuration:**
  - Extensive label/subroutine structure (`:setError`, helper routines for checks, validation mini-framework).
  - Explicit NT4/Windows-version behavior notes and guarded expectations.
  - Uses placeholder tokens (`@space@`, `@tab@`, `@\x..@`) interpreted by harness preprocessor.
- **Dependencies:** Built-ins plus several external utilities (`certutil`, `regedit`, `net`, etc.) in some sections; filesystem and environment mutation.
- **Integration role:** Primary regression corpus for command interpreter behavior; paired with `test_builtins.cmd.exp` and loaded via `rsrc.rc`.
- **Risks:** Very large and stateful; subtle quoting/escaping means edits are high-risk; some tests intentionally depend on historical quirks.
- **Study notes:** Best treated as topic clusters (echo, expansions, if/for, file ops, call/goto, setlocal); not as a linear script.

### `sources/gaming/wine/programs/cmd/tests/test_builtins.cmd.exp`
- **Purpose:** Full expected output for the comprehensive built-ins script.
- **Important symbols/configuration:** Heavy use of harness directives (`@todo_wine@`, `@or_broken@`, path/space/tab substitution tokens) to tolerate platform differences.
- **Dependencies:** `batch.c` matcher and placeholder replacement logic.
- **Integration role:** Canonical assertion surface for built-ins behavior regressions.
- **Risks:** Massive expectation file is hard to maintain; benign output-format changes can create large diffs.
- **Study notes:** `@or_broken@` often marks nondeterminism or known divergence; inspect those spots first when triaging failures.

### `sources/gaming/wine/programs/cmd/tests/test_cmdline.cmd`
- **Purpose:** Focused script for `cmd /c` and command-line parsing/quoting/qualifier behavior, plus batch invocation edge cases.
- **Important symbols/configuration:**
  - Structured sections (`Test 1..18`, invocation, quoting, qualifiers, delimiters, parameter passing).
  - Exercises weird quoting cases (`/c"..."`, embedded quotes, special chars, bracketed names).
  - Uses helper `:setError` for errorlevel checks.
- **Dependencies:** `cmd.exe` behavior, temporary script/file creation.
- **Integration role:** Complements built-ins coverage with argument parser and launcher semantics.
- **Risks:** Parsing rules are notoriously version-sensitive; many cases intentionally probe ambiguous grammar.
- **Study notes:** Useful minimal corpus for reproducing command-line parser regressions separately from huge built-ins suite.

### `sources/gaming/wine/programs/cmd/tests/test_cmdline.cmd.exp`
- **Purpose:** Expected output for command-line parsing tests.
- **Important symbols/configuration:** Includes normalization tokens (`@space@`, `@or_broken@`) for formatting differences and alternative accepted outputs.
- **Dependencies:** `batch.c` comparison engine and substitution rules.
- **Integration role:** Defines pass/fail for `cmd /c` quoting and invocation semantics tested in `test_cmdline.cmd`.
- **Risks/study notes:** Sensitive to tiny output formatting and quoting differences; `@or_broken@` entries indicate known unstable/variant results.

