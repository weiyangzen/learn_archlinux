# Research: sources/base-system/sudo/lib/util/regress/regex/regex_test.c

Source group: `group-008295-7a89a97a227b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/util/regress/regex/regex_test.c`

**Purpose**
- Regression test executable for `sudo_regex_compile()`.
- Verifies acceptance/rejection behavior for tricky regex patterns, especially invalid/escaped quantifier combinations (`+`, `*`, `?`, `{m,n}` forms).

**Important symbols / configuration**
- `struct regex_test { const char *pattern; bool result; }`: table-driven expected outcomes.
- `static struct regex_test test_data[]`: core test matrix; mostly malformed repetition syntax plus escaped variants expected to pass.
- `main(...)`:
  - Initializes program name via `initprogname(...)`.
  - Accepts `-v` but intentionally ignores it (compat with broader regress harness conventions).
  - Iterates tests, calls `sudo_regex_compile(NULL, td->pattern, &errstr)`, compares with expected `td->result`.
  - Reports mismatches via `sudo_warnx(...)`.
  - Prints aggregate success rate and returns `errors` as process exit code.
- `#define SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this unit.
- `sudo_dso_public int main(...)`: exported symbol style consistent with sudo portability/build conventions.

**Dependencies**
- Standard: `<regex.h>`, `<stdio.h>`, `<stdlib.h>`, `<string.h>`, `<sys/types.h>`, optional `<stdbool.h>`.
- Sudo internals: `<sudo_compat.h>`, `<sudo_fatal.h>`, `<sudo_util.h>`.
- Relies specifically on utility-layer APIs:
  - `sudo_regex_compile(...)`
  - `initprogname(...)`, `getprogname(...)`
  - `sudo_warnx(...)`
  - `getopt`, `optind` from libc environment.

**Integration role**
- Lives under `lib/util/regress/regex`, so it is a focused regression target for sudo util regex compilation logic.
- Guards parser behavior for invalid repetition syntax and escaping rules; likely catches cross-platform regex-engine differences normalized by sudo’s wrapper.

**Risks / limitations**
- Narrow scope: only compile-time validity is checked; no match/execution behavior is tested.
- `errstr` is ignored in assertions, so error classification/messages are unverified.
- Test matrix is static and hand-curated; may miss edge cases (locale, multibyte, anchors, grouping, character classes).
- Boundary assumptions (e.g., `{256}` expected false) encode policy that could vary if implementation limits change.

**Study notes**
- Useful entry point for understanding sudo’s regex validation policy before runtime matching.
- Compare these cases with `sudo_regex_compile` implementation to map why each pattern is accepted/rejected.
- If extending tests, preserve table-driven style and add explicit expected booleans for each new syntax edge case.

