# Research: sources/base-system/bluez/attrib/utils.c

## Purpose
Houses shared utilities for `gatttool`: transport connection setup (`gatt_connect`) and hex-string-to-bytes conversion (`gatt_attr_data_from_string`).

## Important symbols/config
- `gatt_connect(...)`:
  - resolves source/destination addresses
  - maps destination type (`public`/`random`) for LE
  - maps security level string (`low`/`medium`/`high`) to BTIO sec enum
  - selects ATT-over-LE (`BT_ATT_CID`) when `psm == 0` or ATT-over-BR/EDR when custom PSM is provided
- `gatt_attr_data_from_string(...)`:
  - converts a hex string into allocated byte buffer (2 chars per byte)
  - returns byte length and buffer pointer.

## Dependencies
- GLib allocation/error propagation, BlueZ HCI helpers (`hci_devba`), BTIO socket setup APIs, and shared ATT constants.

## Integration role
Utility glue used by both non-interactive and interactive CLI paths for consistent connection behavior and value parsing.

## Risks
- `gatt_attr_data_from_string` does not validate odd-length or non-hex characters rigorously; conversion may silently truncate/produce unexpected bytes.
- Security/destination type input is string-based; unsupported values fall back to defaults rather than strict rejection.

## Study notes
Small but operationally important: misconfiguration here affects all CLI connection attempts and write value encoding.
