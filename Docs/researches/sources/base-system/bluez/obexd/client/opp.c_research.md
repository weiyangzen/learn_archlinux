# Research: sources/base-system/bluez/obexd/client/opp.c

## Purpose
Implements Object Push Profile client driver and `org.bluez.obex.ObjectPush1` D-Bus API for file send and business-card pull.

## Important symbols/config
- Interface constants: `OPP_INTERFACE`, `OPP_UUID`, `ERROR_INTERFACE`.
- Methods:
  - `SendFile(sourcefile)` -> OBEX PUT (`obc_transfer_put`), target name is basename.
  - `PullBusinessCard(targetfile)` -> OBEX GET `text/x-vcard`.
  - `ExchangeBusinessCards(...)` currently returns Not Implemented.
- Driver lifecycle:
  - `opp_probe`/`opp_remove` register/unregister session interface.
  - `opp_init`/`opp_exit` register/unregister `obc_driver`.

## Dependencies
- Session and transfer layers.
- DBus connection from `obex_get_dbus_connection()`.

## Integration role
Profile module loaded by manager for OPP sessions.

## Risks
- `ExchangeBusinessCards` stub may surprise API consumers expecting full OPP feature set.
- Limited validation on source path existence; defers errors to transfer creation/open.

## Study notes
- Authorization for cancel/control happens at transfer layer, not within OPP method handlers.
