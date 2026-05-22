# Research: sources/base-system/bluez/src/shared/io-ell.c

## Purpose
ELL-backed implementation of the shared `io` abstraction (`struct io`) used by BlueZ modules for fd I/O, watch handlers, and lifecycle cleanup.

## Important symbols/config
- `struct io`: wraps `struct l_io *l_io` plus read/write/disconnect watch slots.
- `struct io_watch`: callback + destroy + user data, ref-holds `io`.
- `io_set_read_handler`, `io_set_write_handler`, `io_set_disconnect_handler`: map BlueZ callbacks to `l_io_*_handler`.
- `io_send`: `writev` loop with `EINTR` retry; returns negative errno.
- `io_set_ignore_errqueue`: TODO/unimplemented (`false`).

## Dependencies
- External: `ell/ell.h` (`l_io_new`, `l_io_set_*`, `l_io_destroy`).
- Internal API contract: [`io.h`](../io.h_research.md).

## Integration role
Selected at build/runtime backend level to provide event-driven fd handling where ELL mainloop is used.

## Risks
- Errqueue ignore mode is stubbed out; callers expecting TX timestamp errqueue behavior get no effect.
- Watch teardown depends on correct `watch_destroy` path; misuse in callers can create missed callbacks.

## Study notes
- Refcounting is atomic via GCC builtins.
- Disconnect callback uses `disc_callback` (void return) while read/write are boolean continuation callbacks.
