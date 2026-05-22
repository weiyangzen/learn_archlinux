## Purpose
`prv-beacon.h` defines private beacon model IDs/opcodes and exposes private beacon server initialization.

## Important Symbols And Config
- Model IDs:
  - `PRV_BEACON_SRV_MODEL`
  - `PRV_BEACON_CLI_MODEL`
- Opcodes:
  - `OP_PRIVATE_BEACON_GET/SET/STATUS`
  - `OP_PRIVATE_GATT_PROXY_GET/SET/STATUS`
  - `OP_PRIVATE_NODE_ID_GET/SET/STATUS`
- API:
  - `prv_beacon_server_init(struct mesh_node *node, uint8_t ele_idx)`

## Dependencies
- Depends on mesh model ID macro conventions (`SET_ID(SIG_VENDOR, ...)`) and opaque `mesh_node`.
- Consumed by node initialization and private beacon server implementation.

## Integration Role
- Standardizes opcode/model mapping for private beacon feature support.
- Serves as public include for registering server behavior at element level.

## Risks And Edge Cases
- Misaligned opcode IDs would break interop with clients implementing private beacon control.
- Server/client model IDs are adjacent and easy to confuse in registrations.

## Study Notes
- Pair with `prvbeac-server.c` to see which opcodes are implemented versus explicitly marked unsupported.

