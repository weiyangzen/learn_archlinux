# Research: sources/base-system/sudo/lib/util/regress/fnmatch/fnm_test.in

Source group: `group-008283-7e525a76cb20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/util/regress/fnmatch/fnm_test.c`

**Purpose**
- Small regression test runner for `fnmatch(3)` behavior in sudo’s util test suite.
- Reads test vectors from stdin or a file and checks returned `fnmatch()` status against expected numeric result.

**Important symbols / configuration**
- `main(int argc, char *argv[])`: orchestrates argument parsing, test-file reading, execution, and summary.
- `initprogname()`, `getprogname()` from sudo utility layer: program identity and usage output.
- Compile-time switch:
  - `#ifdef HAVE_FNMATCH` uses system `<fnmatch.h>`
  - `#else` falls back to `<compat/fnmatch.h>`
- Recognized flag strings map to `fnmatch` flags:
  - `FNM_NOESCAPE`, `FNM_PATHNAME`, `FNM_PERIOD`, `FNM_LEADING_DIR`, `FNM_CASEFOLD`
- Input format per row: `pattern string flags expected_result`

**Dependencies**
- C stdlib/stdio/string/unistd.
- `fnmatch` API (system or sudo compat implementation).
- Sudo internal headers: `<sudo_compat.h>`, `<sudo_util.h>`.

**Integration role**
- Acts as a regression harness under `lib/util/regress/fnmatch/` to validate glob/fnmatch semantics.
- Returns `errors` as process exit code, enabling CI/test harness pass/fail integration.
- Prints aggregate success rate for human-readable test runs.

**Risks / limitations**
- Uses `fscanf("%s %s %s %d\n", ...)` into fixed 1024-byte buffers without field widths; malformed/oversized tokens can overflow.
- Only one textual flag token is supported per test line; no combined flags syntax.
- Unknown flag text silently results in `flags = 0` (e.g., `NONE` works implicitly, but typos are not detected).
- Tokenized parsing cannot represent patterns/strings containing whitespace.
- Expected result is raw integer; portability depends on platform/compat `fnmatch` return conventions.

**Study notes**
- Good example of minimal C regression harness style in sudo: parse -> execute -> compare -> summarize -> exit by error count.
- `-v` accepted but ignored, likely for compatibility with broader test-driver conventions.

---

## `sources/base-system/sudo/lib/util/regress/fnmatch/fnm_test.in`

**Purpose**
- Test vector file consumed by `fnm_test.c`.
- Encodes known-match and known-nonmatch cases for character classes and selected flags.

**Important symbols / configuration**
- Each line: `pattern string flag expected_status`.
- Uses POSIX character classes: `[[:alpha:]]`, `[[:alnum:]]`, `[[:upper:]]`, `[[:space:]]`.
- Includes flags `FNM_PATHNAME`, `FNM_CASEFOLD`, `FNM_PERIOD`, and `NONE` (implicitly zero flags due to parser behavior).
- Example negative case: `[[:opper:]]` (invalid class name) expects nonzero result (`1`).

**Dependencies**
- Coupled directly to `fnm_test.c` parser assumptions:
  - exactly 4 whitespace-separated fields,
  - one flag token,
  - integer expected result.
- Semantics depend on underlying `fnmatch` implementation chosen at build time.

**Integration role**
- Provides baseline regression coverage for path matching, case folding, leading period handling, and bracket-expression behavior.

**Risks / limitations**
- `NONE` is not explicitly recognized by code; relies on fallback behavior (`flags=0`), which may hide misspelled flag names.
- Narrow coverage set (few lines); does not exercise combined flags, escaping behavior, or edge cases (empty string, slash boundaries beyond simple case).
- Expected mismatch code value (`1`) assumes current implementation conventions.

**Study notes**
- Useful seed file for extending portability tests: add explicit checks for unknown flags, multi-flag syntax (if parser evolves), and implementation-specific returns.

