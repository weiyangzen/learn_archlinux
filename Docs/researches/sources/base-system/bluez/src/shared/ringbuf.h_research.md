# ringbuf.h Research

## Purpose
Public API for a generic ring buffer abstraction used by shared BlueZ components.

## Important Symbols and Config
- Opaque type: `struct ringbuf`.
- Callback type: `ringbuf_tracing_func_t(const void *buf, size_t count, void *user_data)`.
- Lifecycle: `ringbuf_new()`, `ringbuf_free()`.
- Data ops: `ringbuf_len()`, `ringbuf_avail()`, `ringbuf_capacity()`, `ringbuf_drain()`, `ringbuf_peek()`.
- I/O ops: `ringbuf_write(fd)`, `ringbuf_read(fd)`.
- Formatting: `ringbuf_printf()` / `ringbuf_vprintf()` with format checking attributes.

## Dependencies
- `<stdarg.h>`, `<stdbool.h>`, libc types (`size_t`, `ssize_t`).

## Integration Role
Provides a stable interface boundary separating buffering clients from ring implementation details.

## Risks and Edge Cases
- Contract does not encode thread-safety; callers must serialize access.
- `ringbuf_printf` failure modes are integer/space dependent and require caller checks.

## Study Notes
- Header is intentionally small and implementation-agnostic, enabling reuse across tools/tests.
