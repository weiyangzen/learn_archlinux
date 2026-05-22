# Research: sources/base-system/bluez/src/shared/gatt-client.h

## Purpose
Defines public asynchronous API for BlueZ shared GATT client lifecycle, readiness, discovery-state hooks, reads/writes, notification registration, security, and idle callbacks.

## Important Symbols and Config
- Opaque `bt_gatt_client` and callback typedefs for ready/read/write/notify/service-changed/debug.
- Construction/lifecycle: `bt_gatt_client_new/clone/ref/unref`.
- Core ops: `read_value/read_long/read_multiple`, `write_value/write_without_response`, long/reliable write helpers (`prepare_write`, `write_execute`).
- Notification control: `register_notify` / `unregister_notify`.
- Utility controls: cancel/cancel_all, set/get security, idle register/unregister, retry flag.

## Dependencies
- Uses forward-declared `gatt_db` and `bt_att` types from shared BlueZ stack.
- Implemented by `gatt-client.c`.

## Integration Role
Primary interface consumed by profile modules needing reliable GATT request orchestration on top of ATT transport.

## Risks
- API is callback-heavy and ID-driven; caller must track request IDs and lifetimes carefully.
- Mixed operation classes (simple, long, reliable) increase misuse risk without strict call ordering.

## Study Notes
- Header exposes enough hooks for advanced clients (retry toggles, service changed callback, idle callback) beyond basic read/write.
