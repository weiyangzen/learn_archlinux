# Research: sources/base-system/bluez/mesh/keyring.h

## Purpose
Declares on-disk keyring structures and APIs for net/app/remote-device key persistence and export.

## Important symbols/config
- Persisted structs: `keyring_net_key` (phase + old/new key), `keyring_app_key` (bound net idx + old/new key).
- CRUD APIs for net/app keys and remote dev keys.
- Export aggregator: `keyring_build_export_keys_reply`.

## Dependencies
- Works with `mesh_node` storage directory and D-Bus builders.

## Integration role
Persistence and key export contract used by management D-Bus operations.

## Risks
- Struct layout changes impact binary key file compatibility.

## Study notes
Read with `keyring.c` for file naming and directory conventions.
