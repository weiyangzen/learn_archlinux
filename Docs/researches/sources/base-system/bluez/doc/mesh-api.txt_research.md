# Research: sources/base-system/bluez/doc/mesh-api.txt

## Purpose
Defines BlueZ D-Bus Mesh API surface for provisioning, node attachment, message transport, key management, model configuration, and agent/provisioner callbacks.

## Important symbols/config
- Service/object roots:
  - `org.bluez.mesh.Network1` at `/org/bluez/mesh`.
  - Node/Management interfaces at `/org/bluez/mesh/node<uuid>`.
- Network lifecycle methods: `Join`, `Attach`, `Leave`, `CreateNetwork`, `Import`, `Cancel`.
- Node messaging methods: `Send`, `DevKeySend`, `Publish` and config-client helpers (`AddNetKey`, `AddAppKey`).
- Management key DB operations: create/import/update/delete subnet/app keys, key phase progression, remote node import/export.
- Provisioner flow: unprovisioned scan, add node, reprovision (NPPI procedures), completion/failure callbacks.
- ProvisionAgent OOB interfaces: private/public keys, numeric/static prompts, capabilities metadata.

## Dependencies
- D-Bus ObjectManager implementation under app root.
- Application-provided interfaces: `Application1`, `Element1`, optional `Provisioner1`, `Attention1`, mandatory provisioning agent for workflows.
- Bluetooth Mesh Profile concepts (net/app/dev keys, IV update, key refresh phases).

## Integration role
Primary contract between bluetooth-meshd and external mesh applications, including both control plane and event callbacks.

## Risks
- Large API surface with many optional dictionary keys increases implementation error risk.
- Security-sensitive provisioning/OOB handling depends on correct agent behavior and persistent token management.
- Failure-reason strings are finite and must be handled robustly by clients.

## Study notes
- Strongly hierarchical, method/callback symmetric design makes interface mocking feasible for integration tests.
- Emphasizes local key-database mutation methods versus over-the-air config messaging separation.
