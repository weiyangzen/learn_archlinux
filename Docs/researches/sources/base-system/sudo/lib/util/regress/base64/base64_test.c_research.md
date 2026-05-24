# Research: sources/base-system/sudo/lib/util/regress/base64/base64_test.c

Source group: `group-008278-9e82885710e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/sudo/lib/util/regress/base64/base64_test.c](/home/sansha/Github/learn_archlinux/sources/base-system/sudo/lib/util/regress/base64/base64_test.c)

- **Purpose**
  - Regression test binary for sudo’s Base64 helpers, validating both decode and encode paths across known vectors.
  - Confirms RFC-style padding cases (`=`, `==`, and no padding) plus one non-text byte-sequence vector.

- **Important symbols / configuration**
  - `struct base64_test { const char *ascii; const char *encoded; }`: table-driven test vectors.
  - `test_strings[]`: canonical mapping pairs used in both directions.
  - `bstring1[]`: raw byte test fixture, cast to `char *` for string comparison/use.
  - `SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this unit.
  - `main()`:
    - Parses `-v` (accepted but ignored).
    - Runs decode then encode for each vector.
    - Tracks `errors`, prints summary, exits with error count.

- **Dependencies**
  - Internal sudo utility APIs: `sudo_base64_decode`, `sudo_base64_encode`, `initprogname`, `getprogname`, `nitems`.
  - Headers: `<sudo_compat.h>`, `<sudo_util.h>`, plus libc headers and generated `<config.h>`.

- **Integration role**
  - Lives under `lib/util/regress/base64`, so it is part of sudo’s low-level util regression coverage.
  - Acts as a correctness guard for Base64 behavior used by higher-level sudo components that rely on util encoding/decoding.

- **Risks / limitations**
  - Uses `strcmp`/`strlen` on test data, so coverage is string-oriented; embedded-NUL binary payloads are not fully exercised.
  - Fixed `buf[64]` is safe for current vectors but limits extensibility unless vectors remain small.
  - `buf[len] = '\0'` assumes `len < sizeof(buf)` from decoder contract.

- **Study notes**
  - Test style is compact table-driven C with dual-direction checks per vector.
  - Exit code equals number of failures, which is CI-friendly.
  - Good place to extend if investigating Base64 edge behavior (invalid alphabet, whitespace tolerance, short buffers).

