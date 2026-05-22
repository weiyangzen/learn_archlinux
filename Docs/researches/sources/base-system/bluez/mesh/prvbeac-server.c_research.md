## Purpose
`prvbeac-server.c` implements the private beacon server model receive handler and registration.

## Important Symbols And Config
- Receive handler: `prvbec_srv_pkt(...)`.
- Model ops table: `static const struct mesh_model_ops ops`.
- `NOT_SUPPORTED = 0x02` returned for unsupported private GATT proxy and private node identity operations.
- Uses device-local key only: ignores messages unless `app_idx == APP_IDX_DEV_LOCAL`.
- Init entry: `prv_beacon_server_init(node, ele_idx)` -> `mesh_model_register(..., PRV_BEACON_SRV_MODEL, ...)`.

## Dependencies
- Mesh model helpers: `mesh_model_opcode_get/set`, `mesh_model_send`, `mesh_model_register`.
- Node feature APIs: `node_mpb_mode_get/set`.
- Mesh constants from `mesh-defs.h`.

## Integration Role
- Handles private beacon get/set requests at model layer.
- Bridges on-air opcodes to node MPB mode persistence/runtime setting via `node_mpb_mode_*`.
- Integrated during node initialization (`node.c`).

## Risks And Edge Cases
- Message validation is minimal but strict for payload size; malformed payloads can be silently ignored (`return true` in some cases).
- Only local DevKey addressing accepted; remote dev-key/app-key paths are rejected.
- Private GATT/Node ID functionality intentionally not implemented, so compatibility is limited to beacon mode subset.

## Study Notes
- Behavior is intentionally narrow: one implemented feature (private beacon), two not-supported branches.
- Good reference for lightweight model server pattern in this codebase.

