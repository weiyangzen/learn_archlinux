# gatt.h research

## Purpose
Declares the public API for bt-shell GATT management across remote operations, local attribute operations, and application/local-DB registration helpers.

## Important symbols and config
- Remote object lifecycle hooks:
  - `gatt_add/remove_service`, `gatt_add/remove_characteristic`, `gatt_add/remove_descriptor`.
- Attribute lookup/listing/completion:
  - `gatt_list_attributes`, `gatt_select_attribute`, `gatt_attribute_generator`.
- Remote attribute operations:
  - `gatt_read_attribute`, `gatt_write_attribute`, `gatt_notify_attribute`, `gatt_clone_attribute`.
  - Acquire/release: `gatt_acquire_write/notify`, `gatt_release_write/notify`.
- Local attribute APIs:
  - `gatt_select_local_attribute`, `gatt_read_local_attribute`, `gatt_write_local_attribute`.
- GATT manager/app APIs:
  - `gatt_add/remove_manager`, `gatt_register/unregister_app`.
- Local DB creation/removal:
  - service/chrc/desc/include register/unregister functions.

## Dependencies
- Requires DBus/GDBus and `bool` in including context.

## Integration role
Header contract used by shell command dispatcher and object-tracking code.

## Risks and caveats
- Broad API surface; caller must pass valid proxy types and argument shapes per function.

## Study notes
- API clusters map directly to command families in bt-shell.
