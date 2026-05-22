## Purpose
`remprv.h` declares Remote Provisioning model identifiers, state/error/opcode constants, scan queue limits, and server/client initialization APIs.

## Important Symbols And Config
- Model IDs:
  - `REM_PROV_SRV_MODEL`
  - `REM_PROV_CLI_MODEL`
- Limits and states:
  - `PB_REMOTE_MAX_SCAN_QUEUE_SIZE = 5`
  - `PB_REMOTE_STATE_IDLE`..`PB_REMOTE_STATE_LINK_CLOSING`
- Transport type flags: `PB_REMOTE_TYPE_LOCAL/ADV/GATT`.
- Scan type enums: none/unlimited/limited/detailed.
- Opcode range: `OP_REM_PROV_SCAN_CAP_GET` .. `OP_REM_PROV_PDU_REPORT`.
- Remote provisioning error codes: `PB_REM_ERR_*`.
- APIs:
  - `remote_prov_server_init`, `remote_prov_client_init`
  - `register_nppi_acceptor(...)`.

## Dependencies
- Uses mesh model ID macro conventions.
- Depends on provisioning callback typedefs from `prov.h`.

## Integration Role
- Shared contract between remote provisioning client and server implementations.
- Encodes wire-level opcode and status vocabulary for remote provisioning model messages.
- Exposes NPPI acceptor registration hook used by provisioning acceptor implementation.

## Risks And Edge Cases
- Constants are interoperability-critical; accidental reuse/change breaks remote provisioning behavior.
- Type flags and scan-state constants are bit/enum mixed semantics; callers must not conflate them.

## Study Notes
- Use alongside `remprv-server.c` and remote-provisioning parts of `prov-initiator.c` to map full request/response lifecycle.

