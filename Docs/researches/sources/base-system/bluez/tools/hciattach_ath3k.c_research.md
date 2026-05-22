# Research: sources/base-system/bluez/tools/hciattach_ath3k.c

## Purpose
Atheros AR3k UART initialization module handling patch/config download, optional BDADDR programming, controller baud switching, and optional post-init power management command.

## Important Symbols / Config
- Firmware path constant: `FW_PATH "/lib/firmware/ar3k/"`.
- PS parser pipeline:
- `ath_parse_ps()` parses `.pst` style tags into `ps_list[MAX_TAGS]`.
- `write_ps_cmd()` sends PS ops (`PS_RESET`, `PS_WRITE`, `ENABLE_PATCH`).
- Patch flow:
- `ps_patch_download()` parses patch file (`RamPatch.txt` format with `DA:` location records).
- `set_patch_ram()` sets patch RAM write address.
- Version/device detection:
- `get_device_type()`, `read_ath3k_version()`, `get_ath3k_crc()`.
- BDADDR helpers: `convert_bdaddr()`, `write_bdaddr()`, `write_bdaddr_from_file()`.
- Entrypoints:
- `ath3k_init()` handles controller speed set, PS/patch download, reset, rollback on failure.
- `ath3k_post()` sends vendor sleep/PM config after HCI device up.

## Dependencies
- Shared `read_hci_event`/`set_speed` from `hciattach`.
- BlueZ `hci_lib` and raw HCI vendor command transport.

## Integration Role
- Vendor backend used by `hciattach` `ath3k` profile for UART-based AR3k controllers.

## Risks
- Parser and patch loaders are format-sensitive; malformed files yield generic failures.
- Fixed-size arrays (`MAX_TAGS`, local buffers) constrain supported config complexity.
- Firmware/version matching logic is hardcoded and may miss new variants.

## Study Notes
- On failures, init path attempts baud-rate rollback to initial speed to recover communication.
