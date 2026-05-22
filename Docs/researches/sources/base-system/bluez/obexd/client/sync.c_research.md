# Research: sources/base-system/bluez/obexd/client/sync.c

## Purpose
Implements IrMC synchronization client profile exposing `org.bluez.obex.Synchronization1` with phonebook get/put and location selection.

## Important symbols/config
- Service/target constants:
  - `SYNC_UUID`, `OBEX_SYNC_UUID="IRMC-SYNC"`, target length 9.
- Session data: `struct sync_data` stores selected phonebook path.
- Methods (`sync_methods`):
  - `SetLocation(location)` accepts internal/sim variants and maps to PB paths.
  - `GetPhonebook(targetfile)` issues GET transfer.
  - `PutPhonebook(sourcefile)` issues PUT transfer.
- Driver lifecycle:
  - `sync_probe`/`sync_remove` register per-session interface.
  - `sync_init`/`sync_exit` register driver.

## Dependencies
- Session and transfer APIs.
- DBus connection from `obex_get_dbus_connection`.

## Integration role
Legacy synchronization profile module, loaded by manager and active for SYNC sessions.

## Risks
- `sync->msg` is checked for in-progress transfer but never updated in this file, so that guard is ineffective.
- Limited location parsing conventions (`int/internal`, `sim*`) may not cover nonstandard peers.

## Study notes
- Defaults phonebook path to `telecom/pb.vcf` when not explicitly set.
