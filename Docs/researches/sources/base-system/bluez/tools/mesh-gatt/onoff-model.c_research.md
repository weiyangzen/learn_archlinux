# Research: sources/base-system/bluez/tools/mesh-gatt/onoff-model.c

## Purpose
Implements Generic OnOff client model CLI and receive handler for testing/controlling remote on/off state.

## Important Symbols / Config
- State: `trans_id`, `onoff_app_idx`, `target`.
- Callback: `client_msg_recvd` decodes opcodes and prints `OP_GENERIC_ONOFF_STATUS`.
- Binding callback: `client_bind` keeps a single app-key binding.
- Commands: `target`, `get`, `onoff` via `onoff_menu`.

## Dependencies
- Uses node model registration, access-layer send (`net_access_layer_send`), opcode helpers, and shell UI.

## Integration Role
Reference example model showing how application model callbacks and CLI commands integrate with transport stack.

## Risks
- Argument validation in `cmd_set` combines conditions loosely and may accept bad inputs.
- Single binding limitation may not suit multi-app-key deployments.

## Study Notes
Good starting point for adding custom SIG model logic because the flow is compact.
