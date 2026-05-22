# Research: sources/base-system/bluez/tools/hciconfig.c

## Purpose
`hciconfig` is a classic BlueZ controller configuration CLI for BR/EDR and partial LE control. It lists HCI devices, prints runtime/controller metadata, and applies adapter-level settings through kernel HCI ioctls and selected HCI commands.

## Important symbols and config
- Global state: `static struct hci_dev_info di; static int all;`.
- Command dispatch table: `command[]` maps command strings (`up`, `scan`, `name`, `class`, `leadv`, `lestates`, etc.) to handlers.
- Device listing/info: `print_dev_list`, `print_dev_info`, `print_dev_hdr`.
- IOCTL-heavy handlers: `cmd_up`, `cmd_down`, `cmd_scan`, `cmd_auth`, `cmd_encrypt`, `cmd_aclmtu`, `cmd_scomtu`, `cmd_block`, `cmd_unblock`.
- HCI command handlers via `hci_send_req`: `cmd_le_addr`, `cmd_le_adv`, `cmd_no_le_adv`, `cmd_le_states`, inquiry/page parameter readers/writers.
- Text decoders: class/minor class decoding, `lmp_featurestostr`, `hci_commandstostr`, vendor-specific revision helpers.
- CLI options: `-a/--all` (extended output), `-h/--help`.

## Dependencies
- BlueZ headers/libs: `bluetooth.h`, `hci.h`, `hci_lib.h`.
- BlueZ internal helpers: `src/textfile.h`, `src/shared/util.h`.
- Linux sockets/ioctl: raw `AF_BLUETOOTH` socket and HCI ioctl constants.

## Integration role
- User-space admin utility sitting on top of kernel HCI mgmt/ioctl interfaces.
- Often paired with `hcitool` for lower-level command submission/inspection.
- Provides adapter bring-up and policy tuning paths used by scripts and manual debugging.

## Risks and edge cases
- Legacy ioctl path: behavior depends on kernel support and adapter firmware quirks.
- Input parsing is permissive in places (`atoi`, simple `sscanf`), so malformed values may be silently truncated.
- Some handlers call `exit(1)` directly; partial multi-command sessions can terminate early.
- Vendor revision detection uses hardcoded manufacturer cases and can report unsupported for modern chips.
- `cmd_reset` uses down/up sequence instead of `HCIDEVRESET` (compiled out), so reset semantics differ from true controller reset.

## Study notes
- Best read as a catalog of HCI adapter-level knobs and their ioctl/HCI opcode mapping.
- `command[]` is the fastest entry point when tracing a specific subcommand.
- LE support here is intentionally narrow (address, adv enable/type, state bitmap) versus newer `btmgmt` workflows.
