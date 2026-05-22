# Research: sources/base-system/bluez/tools/mesh-gatt/README

## Purpose
Introduces `meshctl` as a BlueZ GATT-based Bluetooth Mesh provisioner tool, build switch (`--enable-mesh`), and expected JSON configuration files.

## Important Symbols / Config
- Requires two JSON inputs: `local_node.json` and `prov_db.json`.
- Default runtime config path: `~/.config/meshctl`.
- CLI override: `meshctl -c <config_dir_name>`.

## Dependencies
- Mentions dependency on a JSON library in addition to core BlueZ requirements.

## Integration Role
Acts as operator-facing bootstrap documentation for the mesh-gatt toolset and persistent-state file placement.

## Risks
- README references legacy paths/process and may diverge from current packaging or runtime behavior.
- No validation guidance for malformed JSON or schema drift.

## Study Notes
Use this file as orientation only; implementation truth lives in `prov-db.c`, `node.c`, and `net.c`.
