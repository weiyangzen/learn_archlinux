# Research: sources/base-system/bluez/src/shared/mainloop-glib.c

## Purpose
GLib-loop adapter for basic run/quit/exit and systemd notify integration.

## Important symbols/config
- `static GMainLoop *main_loop` and `exit_status`.
- `mainloop_quit` emits `STOPPING=1` via `mainloop_sd_notify`.
- `mainloop_run` unrefs loop then calls `mainloop_notify_exit`.
- fd/timeout/signal APIs in this file return `-ENOSYS`.

## Dependencies
- GLib main loop APIs.
- Internal notify glue: `mainloop-notify.h`.

## Integration role
Used where process main loop is GLib-based and BlueZ wants common exit/notify semantics.

## Risks
- Same as ELL adapter: unsupported fd/timer methods if this backend is used without complementary implementation.

## Study notes
- Keeps lifecycle minimal and symmetric with other mainloop backends.
