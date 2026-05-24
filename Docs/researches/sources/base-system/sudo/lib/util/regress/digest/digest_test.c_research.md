# Research: sources/base-system/sudo/lib/util/regress/digest/digest_test.c

Source group: `group-008281-4ade5d33f72c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/lib/util/regress/digest/digest_test.c`

### Purpose
- Regression test driver for `sudo_digest` SHA-2 implementations.
- Verifies output against embedded NIST short-message vectors for SHA-224, SHA-256, and SHA-512.

### Important Symbols / Configuration
- `struct test_vector { len, str, md }`: test case schema; terminated by sentinel `{0, NULL, NULL}`.
- `sha224_vectors`, `sha256_vectors`, `sha512_vectors`: large static vector tables.
- `run_tests(digest_type, test_vectors)`: core executor for one digest algorithm.
- `main()`: parses `-v` (ignored), runs 3 suites, prints summary, returns `errors`.
- `SUDO_ERROR_WRAP 0`: disables sudo error-wrapping behavior for this test binary.
- Globals: `errors`, `ntests`, and hex lookup table `hex`.

### Dependencies
- Internal sudo APIs: `sudo_digest_alloc/update/final/reset/free/getlen`, `sudo_warnx`, `sudo_fatalx`, `initprogname`, `getprogname`.
- Headers: `<sudo_digest.h>`, `<sudo_util.h>`, `<sudo_fatal.h>`, plus libc headers.
- Assumes digest output max fits fixed buffers (`md[64]`, `mdhex[129]`), guarded by runtime `digest_len` checks.

### Integration Role
- Lives under `lib/util/regress/digest`, so it functions as a conformance/regression gate for sudo’s digest abstraction.
- Confirms deterministic correctness of supported SHA-2 backends through a common API, independent of backend provider details.

### Risks / Gaps
- Warning text swaps expected/actual values in mismatch path:
  - Format says `expected %s, got %s` but passes `mdhex` then `test_vectors[i].md`.
- Only single-call `sudo_digest_update()` per case; does not test incremental/chunked updates.
- No negative-path coverage (allocation/update/final failures, invalid digest type behavior beyond fatal checks).
- Coverage is limited to listed algorithms; other digest types (if supported elsewhere) are not validated here.

### Study Notes
- Good example of table-driven C tests with sentinel termination and reusable context via `sudo_digest_reset()`.
- The `digest_len` runtime guard + fixed max buffers is a key safety pattern.
- Test summary metric is simple and CI-friendly (`tests run / errors / success rate`).

