# Research: sources/base-system/bluez/tools/hcitool.c

## Purpose
`hcitool` is the broad legacy Swiss-army CLI for HCI operations: discovery, connection management, link metrics, arbitrary command injection, and several LE workflows (scan, connect, accept/resolving list operations).

## Important symbols and config
- Command registry: large `command[]` dispatch table (`dev`, `scan`, `info`, `cmd`, `cc/dc`, `rssi`, `lescan`, `lecc`, `lecup`, etc.).
- Option parsing helpers:
  - `for_each_opt(...)` macro wraps per-command `getopt_long` loops.
  - `helper_arg(...)` enforces per-command argument cardinality.
- Classic discovery/info paths:
  - `cmd_inq`, `cmd_scan`, `cmd_info`, device-class decoders.
- Connection/state operations:
  - `cmd_cc`, `cmd_dc`, `cmd_sr`, `cmd_lp`, `cmd_lst`, `cmd_auth`, `cmd_enc`, `cmd_key`, `cmd_clock`.
- Raw HCI injection:
  - `cmd_cmd` sets permissive HCI event filter, sends OGF/OCF+payload, prints event payload via `hex_dump`.
- LE workflows:
  - `cmd_lescan` with passive/privacy/acceptlist/discovery/duplicates controls.
  - `cmd_leinfo`, `cmd_lecc`, `cmd_ledc`, `cmd_lecup`.
  - Accept list functions still call `*_white_list` APIs while user strings use "accept list".
  - Resolving list helpers (`lerladd/rm/clr/sz`, `lerlon/off`).

## Dependencies
- BlueZ core HCI libs and parsing helpers (`hci_lib.h`, `src/oui.h`).
- Kernel HCI ioctl path for conn/device introspection.
- Raw HCI socket read/write for low-level command/event path.

## Integration role
- Historical operator/debug front-end for Bluetooth adapter and link testing.
- Complements `hciconfig`; covers remote device interaction and LE primitives that predate modern mgmt-centric tools.
- Frequently referenced by scripts and troubleshooting guides.

## Risks and edge cases
- Legacy/monolithic code with many direct `exit(1)` paths and inconsistent error handling.
- Some string sanitization loops index with `name[i]` inside `for (n...)` loops, likely a bug in non-printable filtering.
- Multiple commands can trigger active connection attempts (`scan --info`, `info`) as side effects.
- Deprecated aliases kept for compatibility (`lewl*`, `whitelist` options).
- Uses controller/global state assumptions (e.g., small fixed conn list buffer sizes).

## Study notes
- Start from `command[]` and jump to the corresponding `cmd_*` function.
- Distinguish ioctl-backed operations from command/event socket operations when debugging failures.
- For LE behavior, `cmd_lescan` and `print_advertising_devices` are key read paths; `cmd_lecc/lecup` are key write paths.
