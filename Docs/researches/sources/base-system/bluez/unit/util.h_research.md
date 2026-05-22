# Research: sources/base-system/bluez/unit/util.h

## Purpose
`unit/util.h` defines shared test data structures, error constants, and helper prototypes consumed by OBEX-related unit tests.

## Important Symbols and Config
- `#define TEST_BUF_MAX 5`: fixed script slot capacity for send/recv sequences.
- Error enum:
- `TEST_ERROR_TIMEOUT`
- `TEST_ERROR_UNEXPECTED`
- Structures:
- `struct test_buf { data, len }` for scripted buffers.
- `struct test_data` aggregates script state, error object, timers, I/O IDs, OBEX handle, and mainloop.
- Public APIs from `unit/util.c`:
- error quark access, buffer dump/assert helpers,
- endpoint/OBEX creation,
- generic I/O and timeout callbacks.

## Dependencies
- Types from GLib and GObex are referenced transitively; this header is intentionally lightweight and pairs with `unit/util.c` for implementation.

## Integration Role
- Acts as contract between unit tests and the shared utility implementation.
- Standardizes how tests model script-driven I/O exchange and timeout/error handling.

## Risks
- `TEST_BUF_MAX` is small and compile-time fixed; tests with longer scripted exchanges need either chaining or structural changes.
- `struct test_data` is mutable and callback-driven; misuse can create subtle state-order bugs.

## Study Notes
- When adding tests, populate `recv[]`/`send[]` with terminating negative-length convention expected by `test_io_cb` behavior.
- Keep mainloop/timer/io-id lifecycle aligned with this struct’s ownership model.
