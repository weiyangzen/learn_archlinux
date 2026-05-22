# Research: sources/base-system/bluez/lib/bluetooth/bluetooth.c

## Purpose
Implements core BlueZ utility functions shared across the userspace Bluetooth stack: BDADDR conversion helpers, formatted printing wrappers, allocator wrappers, HCI error-to-`errno` mapping, and Bluetooth company ID to company name lookup.

## Important Symbols / Config
- Address helpers: `baswap`, `batostr`, `strtoba`, `ba2str`, `ba2strlc`, `str2ba`, `ba2oui`, `bachk`.
- Print helpers: `baprintf`, `bafprintf`, `basprintf`, `basnprintf`.
- Memory wrappers: `bt_malloc`, `bt_malloc0`, `bt_free`.
- Error mapping: `bt_error(uint16_t code)` maps HCI status codes (from `hci.h`) to Unix `errno`.
- Vendor map: `bt_compidtostr(int compid)` is a very large switch table covering assigned company identifiers and fallback values (`65535` internal use, default `not assigned`).

## Dependencies
- Internal headers: `bluetooth.h`, `hci.h`.
- C/POSIX libs: `stdio.h`, `errno.h`, `ctype.h`, `stdarg.h`, `stdlib.h`, `string.h`, `sys/socket.h`.
- Relies on HCI error constants defined in `hci.h`.

## Integration Role
- Base utility layer for many BlueZ tools/libs.
- `bt_error` is a key adapter between controller/HCI status and host error handling.
- `bt_compidtostr` supports diagnostics and user-facing reporting for manufacturer/company IDs.

## Risks
- `bt_compidtostr` is static/manual data; drift vs. latest assigned IDs is possible without regular updates.
- `sprintf` usage in fixed-format conversions is safe here due to known sizes, but still non-bounded API style.
- `str2ba` uses `strtol` without checking conversion errors after `bachk` format validation.

## Study Notes
- BDADDR display order differs between internal byte layout and printed form; this file encodes that swap logic consistently.
- This file is mostly stable utility code plus a large data table, so regressions are more likely in data freshness than algorithmic behavior.
