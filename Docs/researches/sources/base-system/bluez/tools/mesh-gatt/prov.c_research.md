# Research: sources/base-system/bluez/tools/mesh-gatt/prov.c

## Purpose
Implements provisioning protocol state machine over proxy provisioning PDUs, including capability negotiation, ECDH, OOB flow, confirmation, encrypted provisioning data, and completion.

## Important Symbols / Config
- State container: `struct prov_data` (keys, salts, randoms, addresses, callbacks).
- PDU/state constants (`PROV_INVITE`..`PROV_FAILED`) and expected PDU sizes.
- Entry points: `prov_open`, `prov_data_ready`, `prov_complete`.
- Security level control: global `prov_sec_level` with LOW/MED/HIGH policy gates.
- OOB handlers integrate with agent API (`agent_input_request`, `agent_output_request`).

## Dependencies
- ECC helper (`ecc_make_key`, `ecdh_shared_secret`), crypto derivations, node/net state updates, and GATT write path.

## Integration Role
Controls onboarding of new nodes and generation of their device keys/unicast assignment.

## Risks
- Complex multi-step state machine with callback-based transitions is fragile.
- Some validation failures map to generic errors, complicating diagnostics.

## Study Notes
Correlate each state transition with sent/expected PDU lengths to troubleshoot provisioning stalls.
