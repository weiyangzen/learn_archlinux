# Research: sources/base-system/bluez/mesh/manager.c

## Purpose
Implements `org.bluez.mesh.Management1` methods for provisioning workflows, scanning, and key lifecycle operations.

## Important symbols/config
- State structs: `prov_remote_data` (pending provisioning/reprovision) and `scan_req`.
- Provision flow: `AddNode`/`Reprovision` -> initiator callbacks (`add_start`, `add_data_get`, `add_cmplt`) -> app notifications.
- Scan flow: `UnprovisionedScan` starts remote scan opcode path and result forwarding; `UnprovisionedScanCancel`/timeouts clean up.
- Key management methods: create/update/delete/import for subnet and app keys; `SetKeyPhase`; `ExportKeys`.
- Interface setup: `setup_management_interface` registers full method set.

## Dependencies
- Strong coupling to `node`, `net`, `keyring`, `agent`, `prov/initiator`, `model`, and D-Bus utilities.

## Integration role
Northbound control-plane API that applications use for fleet provisioning and key management.

## Risks
- `prov_pending` is singleton global: concurrent provisioning requests are inherently serialized.
- Option parsing/validation branches are numerous; incorrect inputs can fail with generic errors.
- Scan/provision cancel paths depend on disconnect watches and timeout cleanup correctness.

## Study notes
Follow ownership transitions for `prov_pending->msg` and disconnect watch IDs to avoid callback-after-free regressions.
