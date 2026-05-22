## Purpose
`remprv-server.c` implements the Remote Provisioning Server model, including remote scan orchestration, remote link open/close/state handling, and PDU tunneling between client model messages and provisioning transports (PB-ADV or NPPI refresh procedures).

## Important Symbols And Config
- Core state singletons:
  - `static struct rem_scan_data *rpb_scan`
  - `static struct rem_prov_data *rpb_prov`
- Remote scan structures track client, filters, timeout, AD collection list, UUID target, and extended AD types.
- Remote provisioning state uses `PB_REMOTE_STATE_*` and errors from `remprv.h`.
- Key entry points:
  - `remote_prov_server_init(...)`
  - `register_nppi_acceptor(...)` (hooks acceptor callbacks into active remote provisioning session).
- Main RX dispatcher: `remprv_srv_pkt(...)` handles all `OP_REM_PROV_*` opcodes.

## Dependencies
- Mesh model and IO: `mesh/model.h`, `mesh/mesh-io.h`, `mesh/net.h`.
- Provisioning stack:
  - PB-ADV transport (`pb_adv_reg/unreg`)
  - acceptor provisioning API (`acceptor_start`, NPPI completion path)
  - node refresh (`node_refresh`) for NPPI-based key/address/composition refresh.
- AD parsing and packet receive callback registration.

## Integration Role
- Provides model-facing server behavior for:
  1. Scan capabilities and scan status/reporting.
  2. Standard and extended scan sessions with timeout/cancel.
  3. Remote link management (`LINK_OPEN/GET/CLOSE/STATUS/REPORT`).
  4. Provisioning PDU tunnel (`PDU_SEND`, `PDU_REPORT`, `PDU_OB_REPORT`).
- Bridges client requests into local provisioning engines and reports back via model messages.

## Risks And Edge Cases
- Global singleton state for scan/provisioning prevents multi-client concurrency.
- Extended scan AD list packing is size-limited (`EXT_LIST_SIZE=60`), with manual bounds logic.
- Some status/reject branches depend on client/node identity matching and can be subtle.
- NPPI link close triggers node refresh with hard/soft semantics based on `nppi_proc`; wrong mapping can affect key rollover behavior.
- Timeout cleanup for provisioning (`remprv_prov_cancel`) and scan (`remprv_scan_cancel`) must avoid stale callback references.

## Study Notes
- Trace `remprv_srv_pkt()` by opcode family (scan vs link vs pdu) for maintainability.
- `scan_pkt()` is the most complex data-path routine; it combines UUID filtering, RSSI update policy, and extended AD aggregation.
- Understand `register_nppi_acceptor()` + `start_dev_key_refresh()` to see how remote provisioning reuses acceptor logic.

