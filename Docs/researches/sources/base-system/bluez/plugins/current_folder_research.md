# Folder Research: sources/base-system/bluez/plugins

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/plugins/admin.c`

- Status: `OK`
- Implements BlueZ experimental admin policy control at adapter and device level. It exposes D-Bus interfaces for setting an adapter service allowlist and reporting whether each device is affected by that policy.
- - `ADMIN_POLICY_SET_INTERFACE` = `org.bluez.AdminPolicySet1`

### `sources/base-system/bluez/plugins/autopair.c`

- Status: `OK`
- Provides automatic PIN-code heuristics for legacy Bluetooth pairing, with special handling for Nintendo Wii family devices and class-based fallback behavior for common peripherals.
- - Wii identification tables:

### `sources/base-system/bluez/plugins/hostname.c`

- Status: `OK`
- Synchronizes Bluetooth adapter local name and class-of-device with host identity data, primarily from `org.freedesktop.hostname1`, with kernel/DMI fallbacks.
- - Hostname caches: `pretty_hostname`, `static_hostname`, `transient_hostname`.

### `sources/base-system/bluez/plugins/neard.c`

- Status: `OK`
- Implements BlueZ-side NFC handover integration with `neard` by exposing `org.neard.HandoverAgent` methods for OOB exchange (`RequestOOB`, `PushOOB`) and managing agent registration lifecycle.
- - D-Bus constants:

### `sources/base-system/bluez/plugins/policy.c`

- Status: `OK`
- Implements Bluetooth connection policy orchestration: profile chaining (A2DP/AVRCP/HFP-HSP), retry timers, auto-enable behavior, and disconnect-triggered auto-reconnection with configurable backoff.
- - Timer/retry constants: `CONTROL_CONNECT_TIMEOUT`, `*_RETRY_TIMEOUT`, `*_RETRIES`.

### `sources/base-system/bluez/plugins/sixaxis.c`

- Status: `OK`
- Handles USB cable pairing setup for supported game controllers (Sixaxis/DS4 family) by detecting hidraw devices via udev, creating temporary BlueZ devices, requesting user authorization, and programming the controller...
- - Pairing report constants:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
