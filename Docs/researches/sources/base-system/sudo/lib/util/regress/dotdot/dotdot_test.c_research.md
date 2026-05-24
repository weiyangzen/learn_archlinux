# Research: sources/base-system/sudo/lib/util/regress/dotdot/dotdot_test.c

Source group: `group-008282-3fb01fa6652a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/lib/util/regress/dotdot/dotdot_test.c`

**Purpose**
- Regression test executable for `sudo_contains_dot_dot()`.
- Validates detection of path components representing parent-directory traversal (`..`) across a set of positive/negative string cases.

**Important symbols / configuration**
- `struct test_data { const char *str; bool expected; }`: table-driven test case schema.
- `static struct test_data test_data[]`: fixed test vectors, terminated by `{ NULL, false }`.
- `main(...)`: parses `-v` (ignored), iterates test table, compares actual vs expected, reports per-failure diagnostics and final summary.
- `SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this test build context.
- `sudo_dso_public int main(...)`: exported entry (consistent with sudo visibility conventions in test binaries).

**Dependencies**
- Internal sudo headers/utilities:
  - `sudo_util.h` (included twice; functionally redundant include)
  - `sudo_fatal.h`, `sudo_compat.h`, `sudo_queue.h`
- Key called APIs:
  - `initprogname`, `getprogname`
  - `sudo_contains_dot_dot`
  - `sudo_warnx`
- Standard C libs: `stdio.h`, `stdlib.h`, `string.h`, optional `stdbool.h` fallback via `compat/stdbool.h`.
- Uses `getopt()` for minimal CLI parsing.

**Integration role**
- Part of `lib/util/regress` test suite: guards correctness of path-sanitization helper logic used by sudo utility code.
- Return value equals error count, making it suitable for automated test harness pass/fail aggregation.

**Risks / edge observations**
- Coverage is intentionally narrow and string-literal based; no fuzzing, encoding/path separator variants, or platform-specific path semantics are exercised here.
- `-v` is accepted but ignored, so no verbosity differentiation.
- Duplicate `#include <sudo_util.h>` is harmless but indicates minor cleanup opportunity.

**Study notes**
- The expected matrix clarifies intended semantics:
  - True for standalone or segment `..` (`"..", "../", "foo/../bar", "/.."`).
  - False for lookalikes not equal to path segment `..` (`"..."`, `"foo../bar"`, `"foo/..bar"`).
- Good file to pair with implementation of `sudo_contains_dot_dot()` when tracing traversal-protection behavior.

