# Research: `sources/base-system/bluez/src/shared/att.h`

## Purpose
Public ATT engine API for BlueZ shared users. Declares bearer lifecycle, send/cancel operations, handler registration, disconnect/MTU callbacks, security controls, and signing key hooks.

## Important Symbols / Configuration
- Debug levels: `BT_ATT_DEBUG`, `BT_ATT_DEBUG_VERBOSE`, `BT_ATT_DEBUG_HEXDUMP`.
- Main handles: `struct bt_att`, `struct bt_att_chan`.
- Lifecycle/API:
  - create/attach/ref/unref: `bt_att_new`, `bt_att_attach_fd`, `bt_att_ref`, `bt_att_unref`
  - send/cancel: `bt_att_send`, `bt_att_resend`, `bt_att_chan_send`, `bt_att_cancel*`
  - receive registration: `bt_att_register`, `bt_att_unregister*`
  - disconnect and exchange callback registration
  - security and key APIs: `bt_att_set_security`, `bt_att_set_local_key`, `bt_att_set_remote_key`
  - DB sync callback hook: `bt_att_set_db_sync_cb`
- Convenience macro: `bt_att_chan_send_rsp`.

## Dependencies
- Includes `att-types.h` for protocol constants and `bt_att_pdu_error_rsp`.
- Uses callback typedef set for response, notify, timeout, disconnect, exchange, and signing counter.

## Integration Role
- Stable API boundary consumed by client/server GATT modules, profile modules, tooling, and tests.
- Exposes advanced hooks (timeout, db sync, signed writes) needed by higher-level robust caching and recovery logic.

## Risks / Observations
- API mixes boolean return values and integer error-like semantics in some implementations; callers should validate behavior, not only type signature assumptions.
- Channel-specific send API suggests operation IDs; verify implementation behavior if cancellation by ID is required.

## Study Notes
- `bt_att_db_sync_func_t` exists specifically for ATT DB out-of-sync handling (robust caching support path).
