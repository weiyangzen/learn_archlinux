# Research: sources/base-system/bluez/src/shared/mainloop-notify.c

## Purpose
Systemd notification and signalfd helper layer for BlueZ mainloop runtime.

## Important symbols/config
- `mainloop_notify_init`: connects to `NOTIFY_SOCKET`, sets watchdog timer from `WATCHDOG_USEC`.
- `mainloop_sd_notify`: sends status strings (`STATUS=...`, `WATCHDOG=1`, `STOPPING=1`).
- `mainloop_run_with_signal`: blocks SIGINT/SIGTERM/SIGUSR2/SIGCHLD via signalfd and routes to callback.
- `WATCHDOG_TRIGGER_FREQ=2`: pings watchdog at half configured period.

## Dependencies
- Internal: `timeout.h`, `io.h`, `mainloop.h`.
- System: UNIX datagram sockets, signalfd, signal mask APIs.

## Integration role
Bridges BlueZ daemon lifecycle to systemd and unifies signal handling without async signal handlers.

## Risks
- `signal_data` static/global is not actually assigned in run path, yet freed later; harmless (`free(NULL)`) but confusing maintenance signal.
- `atoi` conversion of `WATCHDOG_USEC` lacks strict validation.

## Study notes
- Auto-init notify socket only for `STATUS=Starting up` path.
