# Research: sources/base-system/bluez/src/shared/gatt-helpers.h

## Purpose
Declares client-side GATT helper interfaces: result iterators/counting utilities, request lifecycle controls, MTU exchange helper, and discovery/read procedures.

## Important symbols/config
- Opaque `bt_gatt_result` and `bt_gatt_request`.
- Iterator API: `bt_gatt_iter_init` + `bt_gatt_iter_next_*` for services/chars/descs/includes/read-by-type.
- Callback contracts:
  - `bt_gatt_result_callback_t` for simple success/error
  - `bt_gatt_request_callback_t` for discovery with structured results.
- Request controls: `bt_gatt_request_ref/unref/cancel` and handle range getters.

## Dependencies
- Requires `bt_att` and `bt_uuid_t` from surrounding Bluetooth stack headers.

## Integration role
Defines the high-level client procedure surface used by code that needs GATT discovery without implementing raw ATT loops/parsing.

## Risks / usage pitfalls
- Iterator function chosen must match underlying opcode/result type, or iteration fails.
- Mixed return styles (`unsigned int` ATT request id vs request object vs bool) require careful caller-side lifetime handling.

## Study notes
- Pair this header with `gatt-helpers.c` to understand which procedures are cancellable and how to inspect result structures safely.
