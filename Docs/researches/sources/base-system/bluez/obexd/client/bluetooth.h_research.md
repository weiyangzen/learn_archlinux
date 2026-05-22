# Research: sources/base-system/bluez/obexd/client/bluetooth.h

## Purpose
Declares initialization/teardown entry points for Bluetooth OBEX transport module.

## Important symbols/config
- `int bluetooth_init(void);`
- `void bluetooth_exit(void);`

## Dependencies
- None in header body.

## Integration role
Used by client manager module table to install transport backend before service drivers are used.

## Risks
- None in header itself.

## Study notes
- Transport symbol exposure is intentionally hidden; only lifecycle is public.
