# Research: sources/base-system/bluez/mesh/appkey.c

## Purpose
Maintains in-memory AppKey table, computes AIDs (`k4`), enforces net/app binding validity, and persists updates via mesh config backend.

## Important symbols/config
- `struct mesh_app_key` carries old/new keys and AIDs for KR transitions.
- `set_key` computes `key_aid` / `new_key_aid` with `mesh_crypto_k4`.
- KR logic:
- `appkey_get_key` selects old/new key by subnet phase.
- `appkey_key_update` only valid in `KEY_REFRESH_PHASE_ONE`.
- Persistence calls: `mesh_config_app_key_add/update/del`.
- Packing helper: `appkey_list` packs 12-bit indices into status payload format.

## Dependencies
- `mesh_net_*` for subnet existence and phase.
- `node_app_key_delete` + `node_config_get` for model-side cleanup and persistence.

## Integration role
Core AppKey authority used by config server opcodes (`OP_APPKEY_*`) and model binding flow.

## Risks
- Storage failure can leave runtime and disk state temporarily inconsistent.
- Indexed packing logic assumes caller-provided buffer sizing correctness.

## Study notes
Pay attention to delete-bound-keys behavior during subnet removal and KR finalize path (`appkey_finalize`).
