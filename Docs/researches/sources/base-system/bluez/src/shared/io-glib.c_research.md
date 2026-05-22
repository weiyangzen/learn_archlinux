# Research: sources/base-system/bluez/src/shared/io-glib.c

## Purpose
GLib-backed `io` abstraction with optional special error-watch source for sockets with noisy `MSG_ERRQUEUE` activity.

## Important symbols/config
- `IO_ERR_WATCH_RATELIMIT`: 500ms backoff when only `POLLERR` without `SO_ERROR`.
- `struct io`: `GIOChannel` + read/write/disconnect watchers.
- `io_set_handler`: central selector for `G_IO_IN`/`OUT`/`HUP`.
- Custom `io_glib_add_err_watch_full`: creates `GSource` that suppresses busy-looping on benign errqueue wakeups.
- `io_set_ignore_errqueue`: toggles use of custom source (`err_watch` flag).

## Dependencies
- GLib (`GIOChannel`, `GSource`, `g_io_add_watch_full`).
- Socket APIs (`getsockopt(SO_ERROR)`).

## Integration role
Backend for projects/components using GLib mainloop; preserves same surface API as other `io` backends.

## Risks
- Shared static `io_err_watch_wakeup` coordinates wakeups globally; high-traffic multi-socket scenarios may have coupled timing behavior.
- Watch callbacks removed/replaced by source IDs; stale IDs would break teardown if external mutation occurs.

## Study notes
- Handles `G_IO_ERR|G_IO_NVAL` differently for disconnect vs read/write.
- Includes a compatibility shim `io_glib_add_err_watch` that wraps callback userdata allocation.
