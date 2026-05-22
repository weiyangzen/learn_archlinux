## Purpose
`rpl.c` manages persistent Replay Protection List (RPL) storage for mesh nodes, storing per-source sequence/IV data on disk and loading/cleaning it across IV updates.

## Important Symbols And Config
- Storage root suffix: `static const char *rpl_dir = "/rpl"`.
- Public APIs:
  - `rpl_put_entry(node, src, iv_index, seq)`
  - `rpl_del_entry(node, src)`
  - `rpl_get_list(node, rpl_list)`
  - `rpl_update(node, cur_iv_index)`
  - `rpl_init(node_path)`
- On-disk shape:
  - `<node_storage>/rpl/<8-hex-iv-index>/<4-hex-src>` containing 6-hex sequence.

## Dependencies
- Node storage path via `node_get_storage_dir`.
- Mesh defs helpers: unicast checks and sequence masks.
- Utility helpers: `mesh_basename`, `del_path`.
- ELL queues for accumulating parsed entries.

## Integration Role
- Provides persistence backing for network replay protection state.
- Called by node/network initialization (`node.c` invokes `rpl_init`, net layer loads RPL via `mesh_net_load_rpl`).
- Maintains only current and previous IV index trees (`rpl_update` cleanup policy).

## Risks And Edge Cases
- Relies on directory entry `d_type` support and fixed filename formats.
- Manual path length checks use `PATH_MAX` heuristics; deep storage roots could still be problematic.
- Disk I/O failures are logged but not always escalated.
- Old-IV cleanup decrements `iv_index` directly in `rpl_put_entry`; edge case around wrap not explicitly handled.

## Study Notes
- `get_entries()` is the key parser for malformed-tree resilience.
- Validate behavior under corrupted/mixed filesystems when hardening.
- Useful when debugging replay drops after restart or IV transitions.

