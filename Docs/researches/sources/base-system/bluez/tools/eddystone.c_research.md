# Research: sources/base-system/bluez/tools/eddystone.c

## Purpose
Low Energy Eddystone advertisement demo utility using direct HCI user channel commands.

## Important Symbols / Config
- `start_eddystone()`: reset + read local features -> verify LE support.
- `adv_tx_power_callback()`: assembles Eddystone URL payload (`http://www.bluez.org/`) and submits `LE_SET_ADV_DATA`.
- `set_random_address()`: generates random static-ish address from `/dev/urandom` (top bits masked with `0x3f`).
- `set_adv_parameters()`: non-connectable advertising, random address type, interval `0x0800`.
- `shutdown_device()`: disables advertising, sends reset, and exits with timeout fallback.

## Dependencies
- BlueZ shared HCI abstraction (`src/shared/hci.h`) and `mainloop`/`timeout`.
- HCI command/event constants from `monitor/bt.h`.

## Integration Role
- Quick functional beacon test for controller advertising path.

## Risks
- Hardcoded payload and advertising parameters.
- No retry strategy if command callbacks report failures.

## Study Notes
- Signal handling is idempotent (`terminated` guard) to avoid duplicate shutdown sequences.
