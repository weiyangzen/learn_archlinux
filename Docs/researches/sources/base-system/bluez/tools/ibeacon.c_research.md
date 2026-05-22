# Research: sources/base-system/bluez/tools/ibeacon.c

## Purpose
Test tool that programs a controller to broadcast a static-format Apple iBeacon-style LE advertisement over an HCI user channel, with controlled startup/shutdown sequence.

## Important symbols and config
- Runtime globals: `urandom_fd`, `struct bt_hci *hci_dev`.
- Startup pipeline:
  - `start_ibeacon` -> HCI reset -> read local features.
  - `local_features_callback` validates LE support bit.
  - `adv_tx_power_callback` composes advertising payload (flags + Apple manufacturer field + iBeacon type/length + zero UUID/major/minor + TX byte `0xc5`).
  - `adv_data_callback` then sets random address, advertising parameters, and enables advertising.
- Advertising parameters (`set_adv_parameters`):
  - non-connectable advertising (`type=0x03`), random own address, channel map `0x07`, interval `0x0800`.
- Graceful termination:
  - signal handler triggers `shutdown_device`.
  - disable advertising, reset controller, timeout fallback via `timeout_add`.
- CLI options: `-i/--index`, `-v/--version`, `-h/--help`.

## Dependencies
- BlueZ shared stack pieces: `src/shared/hci.h`, `mainloop`, `timeout`, `util`, plus `monitor/bt.h` structs.
- HCI user channel (`bt_hci_new_user_channel`) requiring suitable kernel/controller support and permissions.
- `/dev/urandom` for random static address material.

## Integration role
- Primarily a developer/test utility demonstrating raw LE advertising setup sequencing.
- Useful for validating controller command path outside full daemon ownership.

## Risks and edge cases
- Payload is mostly fixed test data (UUID/major/minor zeroed), not production beacon config.
- Uses user channel, which can conflict with active Bluetooth stack ownership.
- Random address generation only masks top bits (`cmd.addr[5] &= 0x3f`); callers should validate desired address class semantics.

## Study notes
- Good minimal reference for asynchronous HCI command chaining with BlueZ shared mainloop.
- Compare with modern BLE tooling for configurable beacon fields and safer coexistence models.
