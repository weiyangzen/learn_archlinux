# Research: sources/base-system/bluez/unit/test-ringbuf.c

## Purpose
Verifies ring buffer sizing/alignment invariants and basic formatted-write/read/drain behavior of `src/shared/ringbuf`.

## Important Symbols / Config
- Helper power-of-two functions: `nlpo2`, `fls`, `align_power2` cross-checked in `test_power2` for values 1..999999.
- `test_alloc`: repeatedly creates ring buffers for sizes 2..9999 and checks `capacity == avail` at init.
- `test_printf`: uses 500-byte request (expected rounded capacity 512), writes variable-length strings via `ringbuf_printf`, validates `ringbuf_peek`, then drains.
- Registered tests: `/ringbuf/power2`, `/ringbuf/alloc`, `/ringbuf/printf`.

## Dependencies
- `src/shared/ringbuf.h` and shared tester.
- libc `asprintf`, string comparisons.

## Integration Role
- Sanity net for underlying ring buffer used by shared I/O pipelines.
- Specifically guards allocation alignment behavior and data consistency after formatted writes.

## Risks
- No explicit wrap-around multi-write stress across retained unread data.
- Focuses on simple producer/consumer sequence, not concurrent access.

## Study Notes
- Demonstrates expected capacity rounding semantics (requested non-power-of-two rounds up to next power-of-two).
