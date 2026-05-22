# Research: sources/base-system/bluez/tools/mesh/remote.c

## Purpose
Tracks remote mesh node runtime state in memory: address ranges, element/model composition, associated keys, key-refresh flags, and recently rejected addresses.

## Important Symbols
- `struct remote_node`: primary unicast, element count, per-element model queues, net/app key queues, composition-known flag, UUID.
- `struct remote_key`: key index + `updated` flag.
- Globals: `nodes`, `reject_list` queues.
- Core APIs:
- Node lifecycle: `remote_add_node`, `remote_reset_node`, `remote_del_node`.
- Composition tracking: `remote_set_model`, `remote_set_composition`, `remote_has_composition`, `remote_ele_cnt`.
- Key membership/update: `remote_add/del/update_{net,app}_key`, `remote_finish_key_refresh`, `remote_get_subnet_idx`.
- Address allocation helpers: `remote_get_next_unicast`, rejected-address add/clear.
- Introspection and iteration: `remote_print_*`, `remote_foreach*`.

## Dependencies
- `ell` queues and helpers.
- `keys.h` for app->net key binding lookups.
- `mesh-db.h` for persistence side effects.
- `util.h` for SIG model string rendering.

## Integration Role
Acts as fast mutable cache for remote nodes so CLI commands can validate target composition and key context without repeated DB parsing.

## Risks
- Global queues and no explicit init guard in several paths can lead to null-queue assumptions.
- `each_addr` iterates `cnt <= num_ele`, likely producing one address past last element.
- `remote_set_model` flips SIG/vendor tagging via `VENDOR_ID_MASK` in a non-obvious way; easy to misuse when extending.

## Study Notes
- Node list is kept sorted by unicast, enabling gap-based allocation search.
- Rejected-address policy uses IV index distance (`abs_diff > 2`) as stale entry pruning rule.
