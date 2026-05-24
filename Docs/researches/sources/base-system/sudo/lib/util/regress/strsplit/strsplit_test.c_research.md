# Research: sources/base-system/sudo/lib/util/regress/strsplit/strsplit_test.c

Source group: `group-008297-25f43ec575f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/strsplit/strsplit_test.c`

- **Purpose**
  - Regression test driver for `sudo_strsplit()`.
  - Verifies tokenization behavior across leading/trailing whitespace, repeated delimiters, tab delimiters, truncated input via explicit end pointer, and empty input.

- **Important symbols / configuration**
  - `struct strsplit_test { input, input_len, output }`: table-driven test case definition.
  - `test_data[]`: ordered test vectors; sentinel-terminated with `{ NULL, 0, NULL }`.
  - `input_len` is critical: tests can intentionally stop parsing before C-string end (`test4` uses `sizeof(...) - 5`).
  - `main()`:
    - Initializes program name with `initprogname(...)`.
    - Accepts `-v` but ignores it (compat with generic test harness style).
    - Calls `sudo_strsplit(input, input_end, " \t", &ep)` first with input, then repeatedly with `NULL` to continue scanning.
    - Checks both token length (`ep - cp`) and token content (`strncmp`).
    - Expects final `sudo_strsplit(NULL, ...)` to return `NULL` when tokens exhausted.
    - Reports summary and returns error count as exit status.

- **Dependencies**
  - Standard headers: `stdio.h`, `stdlib.h`, `string.h`, `unistd.h`.
  - Sudo-specific APIs:
    - `<sudo_compat.h>` for portability glue.
    - `<sudo_fatal.h>` for warning output (`sudo_warnx_nodebug`).
    - `<sudo_util.h>` for `sudo_strsplit`, `initprogname`, `getprogname`.
  - Build-time `<config.h>`.

- **Integration role**
  - Lives under `lib/util/regress`, so this is a utility-level regression test rather than production logic.
  - Protects behavior contract of `sudo_strsplit()` used by other sudo components that parse whitespace-delimited command fragments.
  - Suitable for automated test runs where nonzero exit means failure.

- **Risks / edge observations**
  - No quoted-string or escape-sequence cases; coverage is whitespace tokenization only.
  - `-v` is accepted but has no effect, so verbosity debugging is limited.
  - Success rate uses integer math (`%` truncated), acceptable for simple summary.
  - Return value is raw error count; large counts could exceed typical shell status range, though unlikely here.

- **Study notes**
  - This file demonstrates the API contract of `sudo_strsplit` clearly:
    - Start with non-`NULL` input.
    - Continue with `NULL`.
    - `ep` marks token end without requiring NUL termination.
    - Parsing is bounded by explicit `input_end`, enabling partial-buffer parsing.

