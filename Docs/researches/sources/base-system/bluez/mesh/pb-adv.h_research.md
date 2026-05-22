## Purpose
`pb-adv.h` exposes the PB-ADV transport registration API for provisioning users.

## Important Symbols And Config
- `pb_adv_reg(bool initiator, mesh_prov_open_func_t open_cb, mesh_prov_close_func_t close_cb, mesh_prov_receive_func_t rx_cb, mesh_prov_ack_func_t ack_cb, const uint8_t *uuid, void *user_data)`
- `pb_adv_unreg(void *user_data)`

## Dependencies
- Uses callback typedefs from `prov.h`.
- Consumed by provisioning initiator/acceptor and remote provisioning server components.

## Integration Role
- Minimal boundary for provisioning transport binding:
  - register role-specific PB-ADV session,
  - receive open/data/ack/close callbacks through shared callback contract,
  - unregister by opaque `user_data` identity.

## Risks And Edge Cases
- API assumes unique `user_data` identity per registered session for cleanup.
- Role and UUID pairing constraints are enforced in implementation; header alone does not communicate all rejection conditions.

## Study Notes
- Pair this header with `pb-adv.c` to understand session constraints and loopback behavior.
- Callback ordering and timeout behavior are implementation-defined and relevant to caller state machines.

