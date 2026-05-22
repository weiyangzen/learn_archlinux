# Research: sources/base-system/bluez/src/shared/mainloop.h

## Purpose
Public interface for BlueZ mainloop operations (lifecycle, fd watch, timeout, signal, sd_notify).

## Important symbols/config
- Callback types: `mainloop_event_func`, `mainloop_timeout_func`, `mainloop_signal_func`, `mainloop_destroy_func`.
- Lifecycle methods: `mainloop_init/run/quit/exit_*`.
- Resource APIs: fd and timeout add/modify/remove.
- `mainloop_run_with_signal` and `mainloop_sd_notify` declarations.

## Dependencies
- Requires `signal.h` and epoll type definitions.

## Integration role
Contract used by shared modules (`io-mainloop`, notify, timeout utilities) regardless of backend variant.

## Risks
- API is broader than some backend implementations (ELL/GLib stubs return `-ENOSYS`).

## Study notes
- Keeps signatures stable across backend-specific translation units.
