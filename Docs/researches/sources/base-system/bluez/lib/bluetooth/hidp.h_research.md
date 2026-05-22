# Research: sources/base-system/bluez/lib/bluetooth/hidp.h

## Purpose
Header for HIDP (Human Interface Device Protocol) userspace control via ioctls and connection metadata structures.

## Important Symbols and Config
- MTU defaults: `HIDP_MINIMUM_MTU`, `HIDP_DEFAULT_MTU`.
- Ioctl commands: `HIDPCONNADD`, `HIDPCONNDEL`, `HIDPGETCONNLIST`, `HIDPGETCONNINFO`.
- Control constants: `HIDP_VIRTUAL_CABLE_UNPLUG`, `HIDP_BOOT_PROTOCOL_MODE`, `HIDP_BLUETOOTH_VENDOR_ID`.
- Request/info structs: `hidp_connadd_req`, `hidp_conndel_req`, `hidp_conninfo`, `hidp_connlist_req`.

## Dependencies
- Uses `bdaddr_t` and fixed-width integer types from BlueZ base headers.
- Relies on ioctl macros (`_IOW`, `_IOR`) from kernel headers included indirectly by consumers.

## Integration Role
- Bridge between userspace HID profile management and kernel HIDP connection handling.
- Used when creating/removing HIDP links and reading active HIDP connection state.

## Risks
- `hidp_connadd_req` contains raw descriptor pointer (`rd_data`); lifetime/ownership errors are possible.
- ABI coupling to kernel ioctl definitions makes mismatch-sensitive builds.

## Study Notes
- Mostly ABI definition surface, no logic.
- Important for older BR/EDR HID flows; modern BLE HID-over-GATT paths use different interfaces.
