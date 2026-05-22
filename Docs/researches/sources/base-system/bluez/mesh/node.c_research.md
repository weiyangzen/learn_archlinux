## Purpose
`node.c` is the core lifecycle and control-plane implementation for BlueZ mesh nodes. It owns node creation/loading, D-Bus attach/join/import/create workflows, local model setup, persistent config synchronization, and runtime send/publish APIs.

## Important Symbols And Config
- `struct mesh_node`: canonical in-memory node object (network pointer, composition/elements, owner/app paths, keys/tokens, feature modes, sequence state).
- `struct node_element`: per-element index/location/model list/path mapping.
- `REQUEST_TYPE_*`: request state for `Join`, `Attach`, `Create`, `Import` object-manager flows.
- Defaults: `DEFAULT_NEW_UNICAST`, `DEFAULT_IV_INDEX`, `DEFAULT_LOCATION`.
- D-Bus methods wired in `setup_node_interface()`:
  - `Send`, `DevKeySend`, `AddNetKey`, `AddAppKey`, `Publish`
  - Properties: `Features`, `Beacon`, `IvUpdate`, `IvIndex`, `SequenceNumber`, `SecondsSinceLastHeard`, `Addresses`.

## Dependencies
- Mesh core: `mesh/net.h`, `mesh/model.h`, `mesh/appkey.h`, `mesh/net-keys.h`, `mesh/keyring.h`, `mesh/cfgmod.h`.
- Persistence: `mesh/mesh-config.h`, `mesh/rpl.h`.
- Provisioning/management: `mesh/provision.h`, `mesh/prov.h`, `mesh/remprv.h`, `mesh/prv-beacon.h`, `mesh/manager.h`, `mesh/agent.h`.
- Infra: ELL queue/DBus utilities (`ell/ell.h`, `mesh/dbus.h`).

## Integration Role
- Boot/load path:
  - `node_load_from_storage()` -> `mesh_config_load_nodes()` -> `init_from_storage()`.
  - Restores composition, keys, IV/seq state, modes, RPL, and registers internal server/client models.
- App onboarding:
  - `node_join()` creates temporary pre-provisioned node from app-exposed objects.
  - `node_attach()` re-attaches existing tokenized node and validates/reconciles composition.
  - `node_import()` and `node_create()` initialize persistent local node identity and primary network keys.
- Runtime transport control:
  - Outbound model/message path via `Send`/`DevKeySend`/`Publish`.
  - Key distribution helper methods (`AddNetKey`, `AddAppKey`) compose configuration model payloads.
- Model initialization:
  - Always injects config server and remote provisioning server on primary element.
  - Adds remote provisioning client when node is provisioner.
  - Initializes private beacon server on primary element.

## Risks And Edge Cases
- Global mutable queue `nodes` and `node->busy` flags are single-process coordination points; no explicit threading protection.
- Attach reconciliation (`attach_req_node`, composition replacement/page 128 handling) is complex and easy to regress.
- `Create`/`Import` path relies on successful keyring + config writes in multiple stages; partial failures require careful cleanup.
- `check_req_node()` allows CID/PID/VID/CRPL drift while checking material composition, which is intentional but subtle.
- D-Bus ownership checks are strict (`sender == node->owner`), but model/property parsing trust depends on app correctness.

## Study Notes
- Read in this order for maintenance:
  1. `init_from_storage()` and `add_local_node()` for persistence assumptions.
  2. `get_managed_objects_cb()` for app contract validation and failure paths.
  3. `send_call()` / `dev_key_send_call()` / key add calls for runtime packet semantics.
  4. `node_refresh()` and composition page handling (`node_set_comp`, `node_replace_comp`) for NPPI/refresh behavior.

