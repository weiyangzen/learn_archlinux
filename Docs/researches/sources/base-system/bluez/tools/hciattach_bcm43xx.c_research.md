# Research: sources/base-system/bluez/tools/hciattach_bcm43xx.c

## Purpose
Broadcom BCM43xx UART attach backend: resets chip, identifies chip via local name, locates `.hcd` patch, downloads firmware, optionally sets BDADDR, and sets operational baud rate.

## Important Symbols / Config
- Firmware extension constant `FW_EXT ".hcd"`.
- Controller operations:
- `bcm43xx_reset()`, `bcm43xx_read_local_name()`, `bcm43xx_set_bdaddr()`, `bcm43xx_set_speed()`.
- High-speed clock adjustment via vendor cmd `bcm43xx_set_clock()` (24/48 MHz selection).
- `bcm43xx_load_firmware()`: enters download mode and streams command records from firmware file.
- `bcm43xx_locate_patch()`: recursive firmware file search under `FIRMWARE_DIR` using chip-name prefix.
- `bcm43xx_init()`: orchestration entrypoint used by `hciattach`.

## Dependencies
- Shared serial helpers (`read_hci_event`, `set_speed`) and BlueZ HCI definitions.
- Filesystem recursion via `opendir/readdir`.

## Integration Role
- Vendor-specific bring-up path for BCM43xx UART devices from generic `hciattach` flow.

## Risks
- Recursive patch search can be slow in large firmware trees.
- Many steps assume strict command-complete response layout and `CMD_SUCCESS` byte location.
- If patch file is absent, init continues with warning; behavior depends on ROM firmware capabilities.

## Study Notes
- After firmware download, controller speed resets to default and host side is reset accordingly before final speed set.
