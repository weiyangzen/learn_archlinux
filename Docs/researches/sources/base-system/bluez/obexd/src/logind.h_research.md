# Research: sources/base-system/bluez/obexd/src/logind.h

## Purpose
Header-level abstraction for logind activity gating with SYSTEMD and non-SYSTEMD implementations.

## Important symbols/config
- Callback typedefs: `logind_init_cb`, `logind_exit_cb`.
- SYSTEMD declarations: `logind_register`, `logind_unregister`, `logind_set`.
- Non-SYSTEMD inline stubs call init/exit immediately and no-op on `logind_set`.

## Dependencies
- GLib `gboolean` in callback signatures.
- `logind.c` implementation when SYSTEMD is enabled.

## Integration role
Lets callers use one API regardless of build target; non-systemd builds keep behavior enabled by default.

## Risks
- Stub behavior can mask activity-gating bugs because callbacks always run immediately.

## Study notes
- Clean portability shim: compile-time feature switch, runtime call-site unchanged.
