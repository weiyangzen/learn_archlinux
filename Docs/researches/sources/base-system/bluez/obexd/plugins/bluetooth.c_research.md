# Research: sources/base-system/bluez/obexd/plugins/bluetooth.c

## Purpose
Implements the OBEX transport driver for Bluetooth and bridges OBEX service drivers to BlueZ `org.bluez.ProfileManager1` via D-Bus `Profile1` objects.

## Important symbols/config
- `struct bluetooth_profile`: maps one OBEX service driver to one Profile1 export path.
- `service2uuid()`: maps OBEX service IDs to UUID strings (OPP/FTP/PBAP/IrMC/PCSuite/SyncEvolution/MAS/MNS).
- `register_profile()`: exports `org.bluez.Profile1`, then calls `RegisterProfile` on BlueZ.
- `profile_new_connection()`: receives Unix FD from BlueZ and hands it to `obex_server_new_connection()`.
- Transport config: `BT_RX_MTU` and `BT_TX_MTU` set to `32767`; stream mode toggles based on socket type.
- Lifecycle: `bluetooth_init()`/`bluetooth_exit()` routed through `logind_register()` callbacks.

## Dependencies
- BlueZ/libbluetooth headers (`bluetooth.h`, `uuid.h`) and BT I/O helper (`btio`).
- GLib + gdbus wrappers.
- OBEX daemon internals: transport/service/server/session framework.

## Integration role
- Registers as `obex_transport_driver` named `bluetooth`.
- Watches `org.bluez` appearance/disappearance; dynamically (un)registers all Profile1 interfaces.
- Uses each service driver’s SDP record template (`driver->record`) when available.

## Risks
- If BlueZ restarts, profile path bookkeeping must stay consistent; code handles this, but transient registration failures leave services unavailable.
- `profile_new_connection()` closes invalid FDs; correctness depends on remote daemon behavior and error paths.
- Hard-coded MTU defaults may not be optimal for every adapter/link.

## Study notes
- This file is transport-only; profile protocol behavior is implemented in per-service plugins.
- Good starting point for understanding OBEX over Bluetooth setup and D-Bus handshake sequencing.
