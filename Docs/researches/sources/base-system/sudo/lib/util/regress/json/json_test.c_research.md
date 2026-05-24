# Research: sources/base-system/sudo/lib/util/regress/json/json_test.c

Source group: `group-008289-2c1c3c6b22b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/lib/util/regress/json/json_test.c`

### Purpose
Regression test for sudo’s JSON utility API (`sudo_json_*`). It validates:
- container initialization and object/array open/close flow
- acceptance/rejection of specific `json_value` types
- string escaping/control-character encoding
- integer boundary handling (`LLONG_MIN`, `LLONG_MAX`, `0xffffffff`)
- final emitted JSON text against a fixed expected buffer (`outbuf`)

### Important symbols / configuration
- `outbuf`: canonical expected JSON output (including indentation and escaping).
- `struct json_container jsonc`: mutable JSON output state and buffer.
- `struct json_value value`: reused typed value payload for insert operations.
- `main(argc, argv)`:
  - accepts `-v` but intentionally ignores it (test harness compatibility).
  - tracks `ntests` and `errors`.
- `#define SUDO_ERROR_WRAP 0`: disables wrapped error behavior in this test context.
- `sudo_dso_public`: exported `main` symbol decoration used by sudo build conventions.

### Dependencies
- Internal sudo headers/APIs:
  - `sudo_json.h` (`sudo_json_init`, `open/close object/array`, `add_value`, `free`)
  - `sudo_util.h`, `sudo_fatal.h`, `sudo_compat.h`
- C/POSIX libs: `stdio`, `stdlib`, `string.h`, `unistd.h`, `limits.h`.
- Uses `getopt`, `strcmp`, `LLONG_MIN/MAX`.

### Integration role
- Lives under `lib/util/regress/json`, so it is part of the regression suite for low-level util code.
- Acts as a behavioral contract for JSON formatting and type policy:
  - invalid `type` rejected
  - direct insertion of `JSON_ARRAY`/`JSON_OBJECT` values rejected (must use open/close APIs)
  - emitted text shape must remain stable (important for downstream consumers and golden-output tests).

### Risks / gaps
- If `strcmp(outbuf, jsonc.buf) != 0`, it prints diff but does **not** increment `errors`; test can report success despite output mismatch.
- Output comparison is strict string equality, so harmless formatting changes will fail (or only print mismatch due to issue above).
- Some operations (array/object close) are not included in `ntests` counters, so success-rate metric is approximate.
- Only one structural scenario is tested; nested/empty objects, malformed close-order paths, and allocation-failure behavior are not covered here.

### Study notes
- Good reference for expected API usage order: `init -> open object -> add scalars -> open array -> add scalars -> close array -> close object -> free`.
- Demonstrates JSON escaping expectations:
  - backslash and control chars are escaped
  - non-printable bytes emitted as `\uXXXX` where applicable.
- Useful fixture when auditing changes in `sudo_json_add_value` type validation or formatting logic.

