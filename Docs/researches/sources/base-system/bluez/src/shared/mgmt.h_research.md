# Research: sources/base-system/bluez/src/shared/mgmt.h

## Purpose
Public API for BlueZ mgmt socket abstraction including request/notify registration and TLV utilities.

## Important symbols/config
- Constructors/refcount: `mgmt_new`, `mgmt_new_default`, `mgmt_ref`, `mgmt_unref`.
- Request flow: `mgmt_send*`, `mgmt_reply*`, cancel methods.
- Event listeners: `mgmt_register`, `mgmt_unregister*`.
- TLV helpers: list creation/add/iterate/serialize APIs.
- IO capability parsing helpers (`mgmt_iocap_generator`, `mgmt_parse_io_capability`).

## Dependencies
- Standard integer/bool types; backed by `mgmt.c` and Bluetooth mgmt wire defs.

## Integration role
Stable API boundary for higher-level adapter management modules.

## Risks
- API exposes many variants; callers must choose correct send/reply semantics to avoid queue starvation or timeout surprises.

## Study notes
- `MGMT_VERSION(v,r)` macro aids version checks.
