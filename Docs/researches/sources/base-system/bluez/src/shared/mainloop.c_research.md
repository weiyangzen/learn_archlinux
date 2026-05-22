# Research: sources/base-system/bluez/src/shared/mainloop.c

## Purpose
Core epoll-based BlueZ mainloop implementation with fd event dispatch and timerfd-backed timeouts.

## Important symbols/config
- Globals: `epoll_fd`, `epoll_terminate`, `exit_status`.
- Registry: `mainloop_list[MAX_MAINLOOP_ENTRIES]` keyed by fd index.
- API: `mainloop_add_fd/modify_fd/remove_fd`, timeout add/modify/remove using `timerfd`.
- `mainloop_run`: blocking `epoll_wait` loop + full cleanup pass on exit.

## Dependencies
- Linux epoll/timerfd/signalfd headers.
- Notify integration: `mainloop_sd_notify`, `mainloop_notify_exit`.

## Integration role
Backbone event loop for non-GLib/ELL BlueZ builds; consumed by `io-mainloop.c` and timeout wrappers.

## Risks
- Hard fd index limit (`fd <= 127`) due array indexing strategy; large fd numbers fail with `-EINVAL`.
- Single global loop state makes reentrancy/multi-loop scenarios unsupported.

## Study notes
- Timeout callbacks run via `EPOLLONESHOT`; caller must `mainloop_modify_timeout` to re-arm.
