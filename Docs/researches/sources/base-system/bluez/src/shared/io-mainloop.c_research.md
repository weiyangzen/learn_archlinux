# Research: sources/base-system/bluez/src/shared/io-mainloop.c

## Purpose
`io` implementation on top of BlueZ internal epoll mainloop (`mainloop_add_fd/modify_fd/remove_fd`).

## Important symbols/config
- `struct io`: plain fd + epoll event mask + three callback sets.
- `io_callback`: dispatches disconnect/read/write in one epoll callback.
- `io_cleanup`: runs destroy callbacks and optional fd close.
- `io_set_*_handler`: toggles `EPOLLIN`/`EPOLLOUT`/`EPOLLRDHUP` bits.
- `io_set_ignore_errqueue`: TODO/unimplemented (`false`).

## Dependencies
- Internal: `mainloop.h`, `util.h`, [`io.h`](../io.h_research.md).
- System: epoll constants, `writev`, `shutdown`.

## Integration role
Used where BlueZ ships its own mainloop backend (non-GLib/ELL path).

## Risks
- Relies on mainloop fd registry behavior (notably fd index constraints in `mainloop.c`).
- Callback self-removal sequencing is complex; incorrect user callback behavior can cause subtle event-mask churn.

## Study notes
- On HUP/ERR path, read/write callbacks are nulled before disconnect callback invocation.
- `mainloop_modify_fd` failures leave callbacks assigned but mask potentially stale.
