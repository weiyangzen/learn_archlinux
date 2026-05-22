## Purpose
`rpl.h` declares the minimal Replay Protection List persistence API and entry struct used by mesh node/network code.

## Important Symbols And Config
- `struct mesh_rpl { uint32_t iv_index; uint32_t seq; uint16_t src; }`
- Functions:
  - `rpl_put_entry`
  - `rpl_del_entry`
  - `rpl_get_list`
  - `rpl_update`
  - `rpl_init`

## Dependencies
- Uses opaque `mesh_node` and ELL queue (`struct l_queue`) types.
- Included by node/network modules requiring replay state persistence.

## Integration Role
- Defines boundary between runtime replay logic and filesystem-backed storage.
- Allows network layer to request initial RPL load and incremental updates without knowing storage format.

## Risks And Edge Cases
- API does not expose partial-error detail; callers receive boolean success/failure.
- Caller must provide/own destination queue for `rpl_get_list`.

## Study Notes
- Keep `struct mesh_rpl` and file-format assumptions in `rpl.c` aligned if fields evolve.

