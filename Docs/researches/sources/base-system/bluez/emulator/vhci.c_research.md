# Research: sources/base-system/bluez/emulator/vhci.c

## Purpose
Wrapper around `/dev/vhci` that creates an emulated controller, binds it to `btdev`, and exposes debugfs/devcoredump control helpers.

## Important Symbols / Config
- `vhci_open`: sends vendor create request (`HCI_PRIMARY`/`HCI_AMP`), reads assigned index.
- I/O bridge: `vhci_read_callback` -> `btdev_receive_h4`, `vhci_write_callback` <- `btdev`.
- Pause/resume input: `vhci_pause_input` toggles read handler.
- Debugfs helpers: `vhci_set_force_suspend`, `vhci_set_force_wakeup`, `vhci_set_aosp_capable`, `vhci_set_force_static_address`, opcode writer.
- Devcoredump helpers: force dump write and read/cleanup from `/sys/class/devcoredump`.

## Dependencies
- `src/shared/io`, `src/shared/util`, `btdev`, Bluetooth HCI headers, debugfs/devcoredump filesystem paths.

## Integration Role
Central controller transport used by `hciemu.c` and `main.c` local VHCI mode.

## Risks
- Hard dependency on kernel interfaces (`/dev/vhci`, debugfs paths).
- `vhci_read_devcd` scans for `devcd*` entries and assumes compatible sysfs layout.

## Study Notes
- Distinguish core transport functions from optional debugfs feature toggles.
