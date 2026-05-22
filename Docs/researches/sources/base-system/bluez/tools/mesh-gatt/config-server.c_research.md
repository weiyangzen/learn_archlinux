# Research: sources/base-system/bluez/tools/mesh-gatt/config-server.c

## Purpose
Implements minimal local Configuration Server model receive path for selected config opcodes.

## Important Symbols / Config
- Main handler: `server_msg_recvd` supports `DEFAULT_TTL_GET/SET` and `MODEL_PUB_SET`.
- Sends replies either over network (`net_access_layer_send`) or local loopback (`node_local_data_handler`) when source is local primary.
- Registers as `CONFIG_SERVER_MODEL_ID` at primary element in `config_server_init`.

## Dependencies
- Uses opcode constants from `config-model.h`, node publication APIs, and DB persistence helpers.

## Integration Role
Provides local response capability for core configuration operations targeted at this node.

## Risks
- Coverage is partial; most config server opcodes are unimplemented.
- Length checks contain potentially inconsistent branch (`len == 14` inside `len != 11 && len != 13` guard path).

## Study Notes
Useful to understand local self-configuration path because it bypasses full over-the-air route.
