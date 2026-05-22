## Purpose
`prov-acceptor.c` implements the provisioning acceptor (device side) state machine, from unprovisioned beaconing/link setup through cryptographic confirmation, provisioning data decrypt, and completion callback reporting.

## Important Symbols And Config
- Global singleton: `static struct mesh_prov_acceptor *prov`.
- `expected_pdu_size[]`: strict opcode-size validation table.
- `struct mesh_prov_acceptor`: protocol state (callbacks, timers, transport state, auth material, crypto workspace, conf inputs).
- Material flags:
  - `MAT_REMOTE_PUBLIC`, `MAT_LOCAL_PRIVATE`, `MAT_RAND_AUTH`, `MAT_SECRET`.
- Entry points:
  - `acceptor_start(...)`: starts beaconing or NPPI acceptor.
  - `acceptor_cancel(...)`.
- Transport hooks:
  - PB-ADV path via `pb_adv_reg(...)`
  - NPPI path via `register_nppi_acceptor(...)`.

## Dependencies
- Crypto/ECC: `mesh/crypto.h`, `src/shared/ecc.h`.
- Agent OOB/UI interactions: `mesh/agent.h`.
- Mesh transport: `mesh/mesh.h`, `pb-adv.h`, `remprv.h`.
- Timing/queue infrastructure from ELL.

## Integration Role
- Receives provisioning PDUs from transport callback (`acp_prov_rx`), validates order/length, and drives spec phases:
  1. Invite/Capabilities exchange
  2. Start/Public key and ECDH secret derivation
  3. OOB authentication and confirmation checks
  4. Random exchange and session key/nonce derivation
  5. Provisioning data decrypt/MIC verification
- Emits `mesh_prov_node_info` to caller completion callback on success.

## Risks And Edge Cases
- Singleton model means only one acceptor session at a time.
- Failure paths send `PROV_FAILED` and also trigger completion callback; callers must tolerate both transport and callback termination.
- OOB routes are agent-dependent; callback errors map to generic unexpected errors.
- Deferred outbound queue (`prov_send` + ACK gating) can mask sequencing bugs if callbacks are misordered.
- Uses fixed workspace buffers and assumes exact PDU sizes.

## Study Notes
- Core logic is in `acp_prov_rx()`; keep opcode transitions and `prov->expected` semantics aligned with spec.
- `acp_credentials()` centralizes ECDH/confirmation key generation and is a high-risk cryptographic point.
- Timeout routine `prov_to()` has a two-phase cleanup behavior (send fail then delayed free).

