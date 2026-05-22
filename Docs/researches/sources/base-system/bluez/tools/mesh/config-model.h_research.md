# Research: sources/base-system/bluez/tools/mesh/config-model.h

## Purpose
Holds configuration model constants: SIG model IDs and opcode assignments used by config server/client tooling.

## Important Symbols
- Model IDs:
- `CONFIG_SERVER_MODEL_ID` (`0x0000`)
- `CONFIG_CLIENT_MODEL_ID` (`0x0001`)
- Extensive opcode constants for app/net keys, publication/subscription, heartbeat, relay/proxy/friend, node identity/reset, etc.
- API declarations:
- `config_server_init()`
- `config_client_init()`
- `config_client_get_composition(uint32_t dst)`

## Dependencies
- Consumed by `cfgcli.c` and related model code to avoid opcode literal duplication.

## Integration Role
Protocol constant contract tying command assembly, response decoding, and model registration together.

## Risks
- If spec revisions add/change opcodes, stale definitions here could silently break interoperability.

## Study Notes
- Useful map of classic Bluetooth Mesh configuration opcode space.
