# Research: sources/base-system/bluez/src/shared/hci-crypto.c

## Purpose
Provides asynchronous LE crypto helper primitives implemented through HCI commands (`LE Encrypt`, `LE Rand`) and callback adaptation.

## Important symbols/config
- Internal context: `crypto_data { size, callback, user_data }`.
- Shared helper: `le_encrypt()` routes to `BT_HCI_CMD_LE_ENCRYPT` and truncates callback output to requested size.
- Exposed procedures:
  - `bt_hci_crypto_prand` (3-byte prand with required top bits)
  - `bt_hci_crypto_e` (AES-128 block)
  - `bt_hci_crypto_d1`, `bt_hci_crypto_dm`, `bt_hci_crypto_ah`.

## Dependencies
- Built on shared HCI send API (`bt_hci_send`) and monitor HCI command/response structs.

## Integration role
Utility adapter used by higher Bluetooth security/privacy flows needing classic LE primitive computations without direct command framing.

## Risks / edge cases
- Assumes response struct availability/shape from controller event path.
- Callback receives `NULL/0` on status failure; caller must treat that as hard failure.
- No synchronous fallback; behavior requires functioning HCI command pipeline.

## Study notes
- `d1/dm/ah` construction follows spec-style padded inputs then reuses one encrypt routine; easiest place to validate bit ordering assumptions.
