# Research: sources/base-system/bluez/src/shared/hci.h

## Purpose
Public interface for shared HCI transport object lifecycle, command/data transmission, event/subevent subscriptions, cancellation/flush, and basic connection-handle lookup.

## Important symbols/config
- Constructors: `bt_hci_new(fd)`, `bt_hci_new_user_channel(index)`, `bt_hci_new_raw_device(index)`.
- Asynchronous command API: `bt_hci_send` with callback/destroy hooks and ID-based cancellation.
- Event APIs: `bt_hci_register/unregister`, `bt_hci_register_subevent/unregister_subevent`.
- Data packet API: `bt_hci_send_data` for ACL/SCO/ISO packet types.

## Dependencies
- Opaque `bt_hci` type and generic callback types.

## Integration role
Core contract that higher modules use to interact with controller HCI traffic without handling socket/event plumbing directly.

## Risks / usage pitfalls
- Caller must treat returned IDs as ephemeral and cancel-safe.
- Event callbacks can run while object is still live via internal ref-holding; callback code should avoid lifecycle assumptions.

## Study notes
- Header is intentionally minimal; implementation carries queueing and filtering complexity.
