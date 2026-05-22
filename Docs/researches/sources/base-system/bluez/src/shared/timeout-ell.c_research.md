# timeout-ell.c Research

## Purpose
Implements timeout abstraction (`timeout.h`) using Embedded Linux Library (ELL) timers.

## Important Symbols and Config
- Global `timeout_q` tracks active `struct l_timeout *` to avoid ID collisions.
- `struct timeout_data` stores callback, destroy hook, user data, and period.
- `timeout_add()` creates millisecond timers and retries up to 3 times to avoid zero/duplicate pointer-derived IDs.
- `timeout_callback()` executes user callback then unconditionally re-arms timeout using stored period.

## Dependencies
- `ell/ell.h` (`l_timeout_*`, `l_queue_*`, allocation helpers).
- `timeout.h` API contract.

## Integration Role
Provides ELL event-loop backend implementation for shared timer API.

## Risks and Edge Cases
- Unlike other backends, callback return value is ignored for repeat/stop semantics; timer always re-modifies itself.
- ID generation from pointer casts is process-lifetime fragile but collision-checked.

## Study Notes
- This backend behavior differs subtly from glib/mainloop variants and should be validated when porting tests/tools.
