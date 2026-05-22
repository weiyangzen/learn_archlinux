## Purpose
`prov.h` defines shared provisioning transport callback contracts and packed PDU structures used by initiator/acceptor transport integration code.

## Important Symbols And Config
- Callback typedefs:
  - `prov_trans_tx_t`
  - `mesh_prov_open_func_t`
  - `mesh_prov_close_func_t`
  - `mesh_prov_ack_func_t`
  - `mesh_prov_receive_func_t`
- Packed provisioning structures:
  - `prov_invite(_msg)`, `prov_caps_msg`, `prov_start(_msg)`, `prov_pub_key_msg`,
  - `prov_conf_msg`, `prov_rand_msg`, `prov_data(_msg)`, `prov_fail_msg`,
  - `conf_input`.

## Dependencies
- Uses `mesh_net_prov_caps` from mesh networking headers.
- Included by PB-ADV, remote provisioning, and provisioning state-machine modules.

## Integration Role
- Acts as wire-format and callback glue layer between:
  - transport providers (`pb-adv`, remote provisioning tunnel),
  - protocol state machines (`prov-acceptor`, `prov-initiator`).
- Ensures packed layout compatibility with on-air provisioning PDUs.

## Risks And Edge Cases
- Packed struct layout is protocol-critical; field/order/endianness changes can break interoperability.
- Callback-based transport abstraction shifts responsibility for ordering/timeout behavior to implementers.

## Study Notes
- Keep this header stable and spec-aligned; verify any struct modifications against Bluetooth Mesh provisioning PDU definitions.
- Cross-check `conf_input` composition with confirmation key derivation code in both initiator and acceptor.

