## Purpose
`provision.h` defines provisioning protocol constants (opcodes/error codes/actions/transports), shared node-info structures, and initiator/acceptor public APIs.

## Important Symbols And Config
- Message opcode constants: `PROV_INVITE`..`PROV_FAILED`, `PROV_NONE`.
- Error constants: `PROV_ERR_*` including internal `PROV_ERR_TIMEOUT`.
- OOB action constants:
  - input (`PROV_ACTION_PUSH`, `TWIST`, `IN_NUMERIC`, `IN_ALPHA`)
  - output (`BLINK`, `BEEP`, `VIBRATE`, `OUT_NUMERIC`, `OUT_ALPHA`)
- Transport constants:
  - `PB_NPPI_00..02`, `PB_ADV`, `PB_GATT`.
- Flags: `PROV_FLAG_KR`, `PROV_FLAG_IVU`.
- `struct mesh_prov_node_info`: carries resulting device/net key and addressing state.
- APIs:
  - `acceptor_start/cancel`
  - `initiator_start/prov_data/cancel`
  - scan register/unregister.

## Dependencies
- Forward references to `mesh_agent`, `mesh_prov`/`bt_mesh`.
- Shared by node/provisioning/remote provisioning components.

## Integration Role
- Canonical contract for provisioning roles:
  - state-machine entry points,
  - caller callbacks for start/data-request/complete/scan.
- Provides uniform semantic constants used throughout provisioning modules.

## Risks And Edge Cases
- Constant values are protocol-visible; mismatches with spec or peer implementation cause hard failure.
- Transport enum includes internal-only values (`PB_ADV`, `PB_GATT`), so callers must follow local conventions.

## Study Notes
- Use this header as the semantic reference before tracing implementation.
- Ensure callback return-value meanings are preserved when modifying provisioner/device completion paths.

