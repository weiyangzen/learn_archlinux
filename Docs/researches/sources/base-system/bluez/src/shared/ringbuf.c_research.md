# ringbuf.c Research

## Purpose
Implements a power-of-two circular buffer used for buffered FD I/O and formatted writes in BlueZ shared utilities.

## Important Symbols and Config
- `struct ringbuf { buffer, size, in, out, in_tracing, in_data }` tracks logical producer/consumer offsets.
- `align_power2()` and `fls()` round requested size to the next power-of-two for mask-based wrapping.
- Core APIs: `ringbuf_write()`, `ringbuf_read()`, `ringbuf_vprintf()`, `ringbuf_drain()`, `ringbuf_peek()`.
- Tracing hook: `ringbuf_set_input_tracing()` calls callback for bytes entering the buffer.

## Dependencies
- `src/shared/util.h` (`new0`, `MIN`).
- POSIX vectored I/O (`readv`, `writev`).
- Standard libc (`vasprintf`, `memcpy`).

## Integration Role
Acts as a low-level reusable transport buffer for stream-like producers/consumers where non-blocking I/O and wrap-safe reads/writes are needed.

## Risks and Edge Cases
- Uses monotonic `in/out` counters with subtraction; behavior assumes `size_t` wrap is effectively unreachable in practical runtime.
- `ringbuf_vprintf()` allocates temporary string (`vasprintf`); repeated hot-path usage can fragment/overhead.
- Returns `-1` for full buffer in read path (`avail == 0`), which callers must treat differently from transient I/O errors.

## Study Notes
- Design keeps data contiguous via two `iovec` segments at wrap boundaries.
- Resetting `in/out` to zero when emptied avoids unbounded growth and simplifies long-run behavior.
