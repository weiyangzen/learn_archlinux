# Research: sources/base-system/bluez/tools/advtest.c

## Purpose
`advtest` validates LE privacy/advertising behavior by configuring one controller as advertiser and another as scanner, and includes RSI generation utility from a SIRK.

## Important Symbols and Config
- Privacy constants: `ADV_IRK`, `SCAN_IRK`, peer address defaults.
- Crypto usage: `bt_crypto_rsi()`, `bt_crypto_ah()`, `bt_crypto_random_bytes()`.
- Controller split: lowest two mgmt indexes are selected as advertiser/scanner.
- CLI: `-i` generates RSI from provided 128-bit SIRK string.

## Dependencies
- Mgmt channel (`src/shared/mgmt.h`) and HCI user-channel (`src/shared/hci.h`).
- Crypto helper (`src/shared/crypto.h`).

## Integration Role
- Development diagnostic for resolvable private addressing and advertising report verification in BlueZ stack.

## Risks
- Requires at least two available controllers.
- Uses fixed event masks and controller assumptions; unsupported feature bits terminate quickly.
- `--hash` long option mapping is confusing (`-i` required argument but option metadata says no argument).

## Study Notes
- Scanner receives LE meta events and validates advertiser hash against IRK.
- Advertiser random address is manually constructed and printed.
- Success condition is matching advertising report hash then quitting mainloop.
