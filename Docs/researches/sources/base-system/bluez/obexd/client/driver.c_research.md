# Research: sources/base-system/bluez/obexd/client/driver.c

## Purpose
Maintains registry of OBEX client service drivers (`struct obc_driver`) and provides lookup by service name or UUID.

## Important symbols/config
- Global registry: `static GSList *drivers`.
- APIs:
  - `obc_driver_find(pattern)` matches case-insensitive against `.service` and `.uuid`.
  - `obc_driver_register(driver)` validates uniqueness by service.
  - `obc_driver_unregister(driver)` removes existing driver.

## Dependencies
- GLib `GSList`, string comparison.
- Logging via `obexd/src/log.h`.

## Integration role
Central hub used by modules (`opp.c`, `ftp.c`, `pbap.c`, `map.c`, `sync.c`, `bip.c`) and by `session.c` when selecting driver for requested service.

## Risks
- No explicit synchronization; assumes single-threaded/main-loop context.
- Duplicate-check only uses service name (not UUID), allowing UUID collisions across different services.

## Study notes
- Registration failures return negative errno (`-EINVAL`, `-EPERM`) for callers to propagate.
