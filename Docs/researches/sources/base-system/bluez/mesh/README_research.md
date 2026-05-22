# Research: sources/base-system/bluez/mesh/README

## Purpose
Project-level note for the Bluetooth Mesh daemon build, runtime prerequisites, storage layout, and known platform constraints.

## Important symbols/config
- Build switch: `--enable-mesh`.
- Operational requirement: mesh daemon needs exclusive controller access; `AutoEnable=false` in main Bluetooth config.
- Storage root: `/var/lib/bluetooth/mesh`.
- Node artifacts: `node.json`, `seq_num`, `rpl/`, `dev_keys/`, `net_keys/`, `app_keys/`.

## Dependencies
- Requires `json-c` in addition to normal BlueZ requirements.
- Relies on ELL/kernel AEAD-AES-CCM support.

## Integration role
Defines how daemon-managed persistent state is structured on disk and how provisioning/config tooling should expect files to exist.

## Risks
- Older kernels (notably pre-4.9 families) may fail required AEAD behavior.
- Corruption or manual edits in per-node directories can break load/restore paths.

## Study notes
Use this as the high-level map before reading `mesh-config-json.c`, `keyring.c`, and sequence/RPL handling files.
