## Purpose
`prov-initiator.c` implements the provisioning initiator (provisioner side) state machine and remote-provisioning client message handling, including OOB selection/auth, provisioning data encryption, and completion handling.

## Important Symbols And Config
- Global singleton: `static struct mesh_prov_initiator *prov`.
- `enum int_state`: granular outbound/ack protocol progress markers.
- `struct mesh_prov_initiator`: complete state (callbacks, transport, node/server/net indices, auth/crypto buffers, timeout, remote provisioning state).
- Provisioning interfaces:
  - `initiator_start(...)`
  - `initiator_prov_data(...)`
  - `initiator_cancel(...)`
- Scan interfaces:
  - `initiator_scan_reg(...)`
  - `initiator_scan_unreg(...)`
- Remote provisioning client model RX path: `remprv_cli_pkt(...)`.

## Dependencies
- Crypto and ECC: `mesh/crypto.h`, `src/shared/ecc.h`.
- Agent capabilities/prompts: `mesh/agent.h`.
- Network/keying: `mesh/node.h`, `mesh/net.h`, `mesh/keyring.h`.
- Transport backends:
  - PB-ADV via `pb_adv_reg`.
  - Remote PB over model messages via `OP_REM_PROV_*`.

## Integration Role
- Initiates provisioning by sending `PROV_INVITE`, consuming capabilities, selecting auth method from agent/device intersection, and driving subsequent PDU exchanges.
- Generates and encrypts provisioning data (`initiator_prov_data`) using selected network key/IV state.
- Handles both direct PB-ADV sessions and remote-provisioning link tunneling.
- Registers remote provisioning client model callback and dispatches scan reports to user callbacks.

## Risks And Edge Cases
- Singleton global state prevents concurrent provisioning sessions.
- State/ACK coupling (`int_prov_ack`) is sensitive; wrong transport ACK timing can stall flows.
- OOB method choice logic (`int_prov_start_auth`) prioritizes static > output > input; changes affect interoperability.
- Failure path generally sends `PROV_FAILED` and immediately closes; remote link close reason mapping needs consistency.
- `initiator_prov_data` assumes caller requests data at the correct state (`INT_PROV_RAND_ACKED`).

## Study Notes
- Study sequence: `initiator_start` -> `initiator_open_cb` -> `int_prov_open` -> `int_prov_rx`.
- Remote provisioning tunnel details are split between `rpr_tx`, `remprv_cli_pkt`, and link state fields.
- Confirm/random verification and session key derivation happen in `int_prov_rx` and `calc_local_material`; these are security-critical.

