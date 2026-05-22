## Purpose
`pb-adv.c` implements PB-ADV transport for mesh provisioning over advertising, including link establishment, segmentation/reassembly, ACK/close handling, and optional local loopback between complementary sessions.

## Important Symbols And Config
- `struct pb_adv_session`: per-link state (callbacks, transaction counters, SAR buffers, link_id, UUID, timeout, role).
- Opcodes:
  - `PB_ADV_OPEN_REQ` (`0x03`)
  - `PB_ADV_OPEN_CFM` (`0x07`)
  - `PB_ADV_ACK` (`0x01`)
  - `PB_ADV_CLOSE` (`0x0B`)
- MTU and SAR:
  - `PB_ADV_MTU = 24`
  - start segment carries length + FCS; continuation segments rebuild into `sar[80]`.
- Public API:
  - `pb_adv_reg(...)` registers initiator/acceptor session and RX hooks.
  - `pb_adv_unreg(user_data)` closes and removes session.

## Dependencies
- Mesh IO/radio path: `mesh_send_pkt`, `mesh_send_cancel`, `mesh_reg_prov_rx`, `mesh_unreg_prov_rx`.
- Crypto helper: `mesh_crypto_compute_fcs`, `mesh_crypto_check_fcs`.
- ELL queue/timeouts/idles for session management.

## Integration Role
- Acts as transport adapter used by provisioning state machines (`prov-initiator.c`, `prov-acceptor.c`) via callback interface from `prov.h`.
- Supports special test/dev loopback mode if two sessions with same UUID register in opposite roles.
- Ensures serialized provisioning at PB-ADV layer with session list constraints.

## Risks And Edge Cases
- Single-session policy is strict: second non-loopback registration rejected.
- SAR buffer fixed to 80 bytes; oversized payloads are dropped.
- Timeout-driven close callback (`tx_timeout`) can trigger asynchronous failure if ACK path stalls.
- Duplicate transaction handling relies on `last_peer_trans_num` and may be sensitive to packet reordering/loss patterns.

## Study Notes
- Read packet parser `pb_adv_packet()` first; it contains link validation and SAR state transitions.
- `send_adv_segs()` and `pb_adv_tx()` define outbound segmentation/timing behavior.
- Loopback handling (`session->loop`) is useful for understanding test semantics without RF.

