# Research: sources/virtualization-containers/runc/libcontainer/nsenter/test/escape_test.go

Source group: `group-037044-87eb0693fa01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/libcontainer/nsenter/test/escape.c`
- **Purpose**: Implements `escape_json_string(char *s)`, a C helper that JSON-escapes a mutable, heap-allocated C string under minimal RFC4627-style rules, plus explicit escaping of `DEL` (`0x7f`).
- **Important symbols/config**
  - `DEL '\x7f'`: treated like control chars and escaped as `\u007f`.
  - `hex(char i)`: nibble-to-hex helper (`0..15 -> '0'..'f'`), guarded by `test_assert` in test mode.
  - `need_escape(char c)`: returns extra bytes needed (`0`, `1`, or `5`) to precompute output size.
  - `escape_json_string(char *s)`:
    - Fast path: returns original `s` if no escaping needed.
    - Slow path: allocates new buffer, writes escapes, frees original `s`, returns new pointer.
    - OOM path: frees `s`, returns `strdup("escape_json_string: out of memory")` (or `NULL` if that also fails).
  - `ESCAPE_TEST` enables `assert` checks to keep size-counting and encoding logic in sync.
- **Dependencies**: Standard C library (`malloc/free/strdup`, `assert` when enabled).
- **Integration role**: Core logic under test by Go+cgo test harness in sibling files.
- **Risks**
  - **Ownership contract is strict**: input must be malloc-owned; passing stack/static/non-heap memory would be unsafe because function may `free(s)`.
  - Embedded NUL cannot be represented/processed beyond first `\0` (C-string semantics).
  - OOM behavior returns an error string as normal output channel (and may still return `NULL`).
- **Study notes**
  - Escapes: `"`, `\`, `\b`, `\n`, `\r`, `\t`, `\f`, ASCII `0x01..0x1f`, and `0x7f`.
  - Non-ASCII bytes are preserved (not converted to `\uXXXX`), matching byte-oriented behavior.

### `sources/virtualization-containers/runc/libcontainer/nsenter/test/escape.go`
- **Purpose**: cgo-backed unit test implementation for `escape_json_string`, placed in a non-`_test.go` file so `import "C"` works with `go test`.
- **Important symbols/config**
  - `#cgo CFLAGS: -DESCAPE_TEST=1`: enables C `assert` checks during tests.
  - `extern char *escape_json_string(char *str);`: links to C function.
  - `testEscapeJSONString`: converts Go string to C (`C.CString`), calls C function, converts back (`C.GoString`), frees returned pointer.
  - `testEscapeJSON`: table-driven cases covering plain text, quotes/backslashes, control chars, `DEL`, C-string NUL truncation behavior, and UTF-8 bytes.
- **Dependencies**: `cgo`, C stdlib via `C.free`, Go `testing`, `unsafe`.
- **Integration role**: Exercises C implementation from Go test runner with representative input/output expectations.
- **Risks**
  - Test intentionally reflects C-string semantics: input containing `\x00` is truncated (`"\000"` case expects `""`).
  - OOM/error-string path is not explicitly asserted.
- **Study notes**
  - This file contains real test logic; wrapper file exists only for discovery by `go test`.
  - Good coverage of escaping matrix and byte-preservation behavior.

### `sources/virtualization-containers/runc/libcontainer/nsenter/test/escape_test.go`
- **Purpose**: Minimal `go test` entrypoint (`TestEscapeJSON`) that calls `testEscapeJSON`.
- **Important symbols/config**
  - `TestEscapeJSON(t *testing.T)`: wrapper only.
- **Dependencies**: Go `testing`; same package `escapetest`.
- **Integration role**: Ensures test discovery works while cgo logic remains in `escape.go`.
- **Risks**: No direct logic risk; purely structural.
- **Study notes**: Pattern is intentional for cgo-based tests where main test function needs to live outside `_test.go` with `import "C"`.

