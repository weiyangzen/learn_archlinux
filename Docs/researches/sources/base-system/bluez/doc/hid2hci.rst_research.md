# Research: sources/base-system/bluez/doc/hid2hci.rst

## Purpose
Documents `hid2hci`, a vendor-method utility for switching compatible Bluetooth USB devices between HID and HCI modes.

## Important symbols/config
- Mode toggle: `--mode=hid|hci`.
- Vendor method selection: `csr`, `csr2`, `logitech-hdi`, `dell`.
- Device path input via sysfs (`--devpath`).

## Dependencies
- Hardware that supports mode switching firmware path.
- Correct vendor method for the target dongle/device.

## Integration role
Enables devices that enumerate as HID to be repurposed as HCI adapters for BlueZ stack use.

## Risks
- Wrong method may fail silently or leave device in unusable state until replug.
- Narrow vendor coverage.

## Study notes
- Short but operationally critical in mixed-purpose USB dongle environments.
