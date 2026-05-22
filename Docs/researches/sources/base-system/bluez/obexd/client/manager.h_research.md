# Research: sources/base-system/bluez/obexd/client/manager.h

## Purpose
Declares OBEX client manager lifecycle functions.

## Important symbols/config
- `int client_manager_init(void);`
- `void client_manager_exit(void);`

## Dependencies
- None in header body.

## Integration role
Consumed by higher-level obexd startup/shutdown flow.

## Risks
- None in header.

## Study notes
- Implementation sets up `org.bluez.obex.Client1` plus all client modules.
