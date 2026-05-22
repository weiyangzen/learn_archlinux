# Research: sources/base-system/bluez/src/shared/hci-crypto.h

## Purpose
Declares callback-based LE crypto helper APIs layered over `bt_hci`.

## Important symbols/config
- Callback type: `bt_hci_crypto_func_t(const void *data, uint8_t size, void *user_data)`.
- Procedures: `prand`, `e`, `d1`, `dm`, `ah`.

## Dependencies
- Opaque `struct bt_hci` from shared HCI module.

## Integration role
Small public facade for controller-backed crypto primitives consumed by higher-level BLE identity/security logic.

## Risks / usage pitfalls
- API is asynchronous; caller must keep callback context alive.
- Size/format expectations differ by function (`3`, `8`, or `16` bytes output).

## Study notes
- Pair this with implementation to understand which functions reduce encrypted output modulo smaller widths.
