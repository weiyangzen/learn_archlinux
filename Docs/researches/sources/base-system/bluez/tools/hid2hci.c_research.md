# Research: sources/base-system/bluez/tools/hid2hci.c

## Purpose
Mode-switch utility for combo devices that boot as HID but can be switched to Bluetooth HCI mode (and partially back), using vendor/device-specific transport methods.

## Important symbols and config
- Modes: `enum mode { HCI, HID }`.
- Switching backends:
  - `usb_switch_csr` (vendor control transfer heuristic).
  - `usb_switch_csr2` (feature report via USB class request; HID->HCI only).
  - `usb_switch_dell` (Dell report-based method).
  - `hid_switch_logitech` and `hid_logitech_send_report` (hiddev ioctls, report id `0x10`).
- USB ioctl wrappers:
  - `control_message(...)` via `USBFS_IOCTL_CONTROL`.
  - interface claim/disconnect via `USBFS_IOCTL_DISCONNECT` and `usbfs_disconnect` flags.
- udev integration:
  - Resolves sysfs path to `udev_device`, finds parent `usb_device`, opens `/dev/bus/usb/BBB/DDD`.
- CLI contract:
  - Required `--devpath` and `--method`; optional `--mode` (default `hci`).

## Dependencies
- `libudev` device enumeration.
- Linux-specific `usbfs` and `hiddev` ioctls/types.
- Direct access to USB bus device nodes (permissions/capabilities dependent).

## Integration role
- Invoked by udev rules during hotplug/resume to prepare hardware for BlueZ HCI stack usage.
- Encapsulates chipset/vendor switch sequences outside daemon startup paths.

## Risks and edge cases
- Highly device-specific logic; unsupported firmware variants fail with generic switch errors.
- Some methods intentionally cannot switch back to HID (`csr2` path).
- Uses low-level USB ioctls that may fail under containerization or restrictive device ACLs.
- Program initializes `rc = 1` and never sets success path to `0`, so exit status behavior appears questionable.

## Study notes
- Pair this file with `hid2hci.rules` to understand when each method is selected.
- Switching success criteria are sometimes inferred indirectly (e.g., timeout treated as success for certain devices).
