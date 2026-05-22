# Research: sources/base-system/bluez/src/shared/gap.c

## Purpose
Implements lightweight GAP management helper around BlueZ mgmt socket APIs, tracking controller readiness and local/peer identity key material.

## Important Symbols and Config
- `struct bt_gap`: holds mgmt handle/version/revision, readiness callback, static addr/local IRK/peer IRK queue.
- Startup sequence: `MGMT_OP_READ_VERSION` then `MGMT_OP_READ_COMMANDS`.
- Capability flagging: sets `FLAG_MGMT_CONN_CONTROL` if `MGMT_OP_ADD_DEVICE` supported.
- APIs: `bt_gap_new_default/new_index`, readiness callback setter, static addr/local IRK/peer IRK mutators.

## Dependencies
- BlueZ mgmt and utility layers: `src/shared/mgmt.h`, `queue.h`, `util.h`, bluetooth mgmt protocol headers.

## Integration Role
Early controller-capability probe and identity data holder for components that need mgmt-level setup before advanced LE procedures.

## Risks
- IRK data is only stored locally in queue; this module does not push configuration to kernel/controller.
- Limited validation of provided key/address values beyond address type range.

## Study Notes
- Asynchronous mgmt flow is explicit; ready callback can emit failure at multiple validation points.
