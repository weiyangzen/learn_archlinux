# Research: sources/base-system/bluez/src/shared/mainloop-ell.c

## Purpose
Mainloop adapter that delegates run/quit/signal operations to ELL `l_main_*`.

## Important symbols/config
- State: `is_initialized`, `exit_status`, `sig_func` workaround callback.
- Core functions: `mainloop_init`, `mainloop_run`, `mainloop_run_with_signal`, exit helpers.
- FD/timeout/signal registration APIs return `-ENOSYS` in this backend file.

## Dependencies
- ELL (`l_main_init`, `l_main_run`, `l_main_run_with_signal`).

## Integration role
Provides process-level loop lifecycle when BlueZ is built against ELL, while lower fd APIs are expected elsewhere.

## Risks
- Many `mainloop_*` functions are stubs (`-ENOSYS`), so callers requiring fd/timer ops must not rely on this translation unit alone.

## Study notes
- Contains explicit comment about sign/signature discrepancy between BlueZ and ELL signal callback types.
