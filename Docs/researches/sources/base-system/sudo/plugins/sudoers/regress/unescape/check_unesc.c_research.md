# Research: sources/base-system/sudo/plugins/sudoers/regress/unescape/check_unesc.c

Source group: `group-008380-942453db7bc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/plugins/sudoers/regress/unescape/check_unesc.c`

**Purpose**
- Regression test binary for sudoers string unescaping/joining behavior.
- Validates correctness and boundary safety for:
  - `strlcpy_unescape()` (does **not** unescape whitespace)
  - `unescape_string()` (does unescape whitespace)
  - `strvec_join()` with unescape callback and large input

**Important symbols and configuration**
- `struct test_data`: table-driven test case schema (`input`, expected `result`, expected return/length, `bufsize`).
- `strlcpy_unescape_test_data[]`: checks return value semantics, truncation behavior, escaping rules, and `bufsize==0` handling.
- `unescape_string_test_data[]`: checks in-place unescaping of spaces, commas, backslashes, empty strings.
- `test_strlcpy_unescape()`: verifies:
  - returned length matches expected
  - output string content
  - no write past specified buffer end (sentinel `'A'` check)
- `test_unescape_string()`: copies controlled byte count into buffer, null-terminates, unescapes in place, compares result.
- `test_strvec_join()`: stress/regression case with ~64 KiB argument, joins `["\\", long_A_string]` with separators `' '` and `'\n'`, expects exact output.
- `#define SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior in this test context.
- `sudo_dso_public int main(...)`: exported entry point style used in sudo test code.

**Dependencies**
- Standard C: `<stdio.h>`, `<stdlib.h>`, `<string.h>`.
- Sudo infrastructure via `<sudoers.h>`:
  - `strlcpy_unescape`, `unescape_string`, `strvec_join`
  - diagnostics (`sudo_warnx`)
  - program name helpers (`initprogname`, `getprogname`)
- CLI parsing via `getopt`/`optind`.

**Integration role**
- Part of sudoers regression suite under `regress/unescape`.
- Guards behavior contracts used by sudoers parsing/argument handling, especially escape processing and safe buffer handling.
- `main()` supports `-v` (ignored) to match harness conventions, then reports aggregated pass/error counts and exits with `errors` as status.

**Risks / edge cases surfaced**
- Buffer-boundary assumptions rely on sentinel at `buf[td->bufsize]`; test vector must keep `bufsize` within local array bounds.
- String compare-based assertions assume null-terminated output where expected; malformed function output could still be partially masked if test input setup is wrong.
- Large join test catches potential overflow/truncation/performance issues in vector join + unescape path.

**Study notes**
- Useful reference for exact semantic difference between `strlcpy_unescape()` and `unescape_string()` regarding whitespace.
- Good example of table-driven C regression tests with explicit length checks plus overflow sentinel validation.
- The `strvec_join` case documents a historical/high-risk path: escaped first arg + very large second arg + separator variation.

