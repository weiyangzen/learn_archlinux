# Research: sources/base-system/sudo/plugins/sudoers/regress/rationalize/check_rationalize.c

Source group: `group-008375-1162c43a7dd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/rationalize/check_rationalize.c`

### Purpose
Regression test executable for sudoers path canonicalization behavior via `rationalize_path()`. It verifies normalization of redundant slashes and `.` path segments and reports pass/fail counts.

### Important Symbols / Configuration
- `struct test_data { const char *input; const char *result; };`
  - Defines input path and expected normalized output.
- `rationalize_test_data[]`
  - Table-driven test cases (11 active cases) covering:
    - repeated `/` collapsing
    - leading `//` handling
    - `./` and trailing `/.` cleanup
    - preservation of relative path `./bin/ls` (case 1)
- `test_rationalize_path(int *ntests_out, int *errors_out)`
  - Copies each input into mutable `buf[1024]`, calls `rationalize_path(buf)`, compares with expected output.
  - Uses `strlcpy` bounds check; treats overflow as `ENAMETOOLONG`.
- `main(...)`
  - Initializes program name via `initprogname`.
  - Accepts `-v` (explicitly ignored, likely harness compatibility).
  - Runs test function and prints summary: tests, errors, success rate.
  - Exits with `errors` count (non-zero on failure).

### Dependencies
- Standard C: `stdio.h`, `stdlib.h`, `string.h`, `errno.h`.
- Sudo/sudoers internals via `<sudoers.h>`:
  - `rationalize_path`
  - logging helpers `sudo_warn`, `sudo_warnx`
  - program-name helpers `initprogname`, `getprogname`
- Build-time config via `<config.h>`.
- `SUDO_ERROR_WRAP 0` disables error-wrapping behavior for this unit.

### Integration Role
Part of sudoers regression suite (`regress/rationalize`). Acts as a focused correctness gate for path rationalization semantics used by policy/path handling code in sudoers.

### Risks / Gaps
- Fixed `buf[1024]` means very long-path behavior is only checked for copy overflow, not normalization correctness.
- Coverage is narrow:
  - no `..` segment cases
  - no empty-string/null input behavior
  - no unusual platform path edge cases
- Exits with raw error count; very large failures could truncate on some shells/CI expectations (minor practical risk).

### Study Notes
- This is a classic table-driven test pattern; easiest extension path is adding rows to `rationalize_test_data`.
- `rationalize_path` appears to mutate input buffer in place and/or return same pointer; test compares expected string against returned normalized buffer content.
- Case 1 (`"./bin/ls" -> "./bin/ls"`) implies normalization is conservative for relative `./` prefix, unlike absolute-path `./` cleanup.

