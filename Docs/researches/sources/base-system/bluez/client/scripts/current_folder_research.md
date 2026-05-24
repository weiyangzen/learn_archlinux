# Folder Research: sources/base-system/bluez/client/scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 18
- Recursive files: 18
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/client/scripts/advertise-broadcast.bt`

- Status: `OK`
- Minimal `bluetoothctl` script to power up the adapter and switch advertising mode to `broadcast`.
- - `power on`: enables controller operations.

### `sources/base-system/bluez/client/scripts/advertise-on.bt`

- Status: `OK`
- Simple automation script that powers on Bluetooth and enables advertising with default settings.
- - `power on`

### `sources/base-system/bluez/client/scripts/advertise-peripheral.bt`

- Status: `OK`
- Powers on the adapter and sets advertising type to peripheral mode.
- - `power on`

### `sources/base-system/bluez/client/scripts/broadcast-assistant.bt`

- Status: `OK`
- Guided workflow script/comments for operating a Broadcast Assistant scenario: discover a Scan Delegator, connect, discover broadcast sources, and push selected BIS streams.
- - Active command: `power on`, `scan on`.

### `sources/base-system/bluez/client/scripts/broadcast-delegator.bt`

- Status: `OK`
- Configures a broadcast sink endpoint and starts advertising so a Broadcast Assistant can connect.
- - `endpoint.register 00001851-0000-1000-8000-00805f9b34fb 0x06`

### `sources/base-system/bluez/client/scripts/broadcast-sink.bt`

- Status: `OK`
- Registers a broadcast sink endpoint, selects transport automatically, acquires transport automatically, then enables advertising.
- - `endpoint.register 00001851-0000-1000-8000-00805f9b34fb 0x06`

### `sources/base-system/bluez/client/scripts/broadcast-source-2bis.bt`

- Status: `OK`
- Creates a broadcast source with two BIS stream configurations under the same preset, then acquires both resulting transport fds.
- - `endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06`

### `sources/base-system/bluez/client/scripts/broadcast-source-pbp.bt`

- Status: `OK`
- Sets up a broadcast source with Public Broadcast Profile (PBP) signaling in Extended Advertising before endpoint registration/configuration and transport acquisition.
- - `advertise.service 0x1856 0x00 0x00` adds PBP service data to EA.

### `sources/base-system/bluez/client/scripts/broadcast-source.bt`

- Status: `OK`
- Canonical single-BIS broadcast source setup: register endpoint, configure preset, then acquire transport.
- - `endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06`

### `sources/base-system/bluez/client/scripts/gatt-batt.bt`

- Status: `OK`
- Registers a minimal local GATT Battery Service application with one readable/notifiable Battery Level characteristic.
- - `gatt.register-service 0x180f` (Battery Service UUID16).

### `sources/base-system/bluez/client/scripts/power-on-off.bt`

- Status: `OK`
- Basic lifecycle script that powers the adapter on, powers it off, and exits the client.
- - `power on`

### `sources/base-system/bluez/client/scripts/power-on.bt`

- Status: `OK`
- Turns Bluetooth power on, shows adapter status, and exits.
- - `power on`

### `sources/base-system/bluez/client/scripts/preset-custom.bt`

- Status: `OK`
- Defines custom endpoint presets for two UUIDs via interactive parameter entry, encoding codec/transport behavior for LE Audio endpoints.
- - `endpoint.presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 custom`

### `sources/base-system/bluez/client/scripts/scan-bredr.bt`

- Status: `OK`
- Enables Bluetooth power and starts BR/EDR discovery scan.
- - `power on`

### `sources/base-system/bluez/client/scripts/scan-delegator.bt`

- Status: `OK`
- Scenario script/playbook for Scan Delegator operation: register endpoint, advertise for assistant connection, then receive/select/acquire delegated broadcast transports.
- - Executed commands: `power on`, endpoint registration (`00001851-...`), prompt answers (`y`, `a`, `3`, `4`), `advertise on`.

### `sources/base-system/bluez/client/scripts/scan-le.bt`

- Status: `OK`
- Powers on Bluetooth and starts LE scanning.
- - `power on`

### `sources/base-system/bluez/client/scripts/scan-on-off.bt`

- Status: `OK`
- Toggles scanning on, prints controller state, turns scanning off, then exits.
- - `scan on`

### `sources/base-system/bluez/client/scripts/scan-on.bt`

- Status: `OK`
- Simple helper to power on and enable scanning.
- - `power on`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
