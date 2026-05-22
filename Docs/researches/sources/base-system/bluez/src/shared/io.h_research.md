# Research: sources/base-system/bluez/src/shared/io.h

## Purpose
Shared backend-agnostic I/O abstraction contract for BlueZ components.

## Important symbols/config
- Types: `io_callback_func_t`, `io_destroy_func_t`, `io_glib_err_func_t`.
- Lifecycle: `io_new`, `io_destroy`, `io_get_fd`, `io_set_close_on_destroy`.
- Data plane: `io_send`, `io_shutdown`.
- Event registration: `io_set_read_handler`, `io_set_write_handler`, `io_set_disconnect_handler`.

## Dependencies
- C std/sys headers (`stdbool.h`, `sys/uio.h`).
- Implemented by `io-ell.c`, `io-glib.c`, `io-mainloop.c`.

## Integration role
Single facade consumed by protocol layers (`mgmt`, `micp`, others) so they do not care which loop backend is compiled.

## Risks
- API promises behavior (`io_set_ignore_errqueue`) not uniformly implemented across backends.

## Study notes
- Minimal header; most semantics are backend-defined and inferred from implementations.
