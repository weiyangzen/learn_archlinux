# Research: sources/base-system/bluez/mesh/agent.h

## Purpose
Public API for provisioning-agent mediation between mesh core and app-provided D-Bus ProvisionAgent implementation.

## Important symbols/config
- `struct mesh_agent_prov_caps` stores URI hash, OOB flags/actions, pub/static support, sizes.
- Callback types: `mesh_agent_cb_t`, `mesh_agent_key_cb_t`, `mesh_agent_number_cb_t`.
- Lifecycle/API: `mesh_agent_create/remove/refresh/cancel`, prompt/display/key request calls.

## Dependencies
- Consumed by provisioning and manager paths.
- Uses ELL D-Bus iterator/object types in implementation.

## Integration role
Acts as contract boundary between app capabilities and provisioning procedure state machine.

## Risks
- API expects strict request serialization; callers must handle `MESH_ERROR_BUSY` paths.

## Study notes
Pair with `agent.c` for concrete method names and reply parsing rules.
