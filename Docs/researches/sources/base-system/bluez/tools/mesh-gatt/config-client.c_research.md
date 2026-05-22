# Research: sources/base-system/bluez/tools/mesh-gatt/config-client.c

## Purpose
Implements local Configuration Client model behavior and CLI submenu for configuring remote/local mesh nodes.

## Important Symbols / Config
- RX handler: `client_msg_recvd` processes many `OP_CONFIG_*`/`OP_MODEL_*` statuses.
- Command pipeline: `read_input_parameters`, `config_send`, and per-command builders (`netkey-add`, `appkey-add`, `bind`, `pub-set`, `relay-set`, heartbeat, subscriptions, reset).
- State: static `target` node and parsed `parms[]`.
- Menu registration: `cfg_menu` + `config_client_init` registers `CONFIG_CLIENT_MODEL_ID`.

## Dependencies
- `config-model.h` opcodes, key APIs (`keys_*`), node state mutators, net send APIs, and persistent DB updates via `prov-db.c`.

## Integration Role
Operator control surface for config-model transactions and persistence synchronization after successful responses.

## Risks
- Some optimistic local updates occur before remote confirmation.
- Mixed local-loopback and network-send logic can create edge-case divergence.
- Heavy manual argument parsing with limited validation.

## Study Notes
Pair command senders with corresponding status handlers to verify mutation ordering and rollback behavior.
