# Research: sources/base-system/bluez/tools/mesh/README

## Purpose
Project-facing usage note for `mesh-cfgclient` (BlueZ PB-ADV mesh provisioner/configuration client). It documents build prerequisite, startup options, and config file behavior.

## Important Config/Interfaces
- Build flag: `--enable-mesh` enables mesh tools including `mesh-cfgclient`.
- Runtime storage default: `$HOME/.config/meshcfg/mesh_db.json`.
- Runtime override: `mesh-cfgclient -c <config_file_name>`.
- Behavioral contract:
- Missing config implies no existing network; `create` initializes a new one.
- Existing config blocks `create` to prevent overwrite.

## Dependencies
- Explicitly requires a JSON library in addition to base BlueZ requirements.
- Operationally tied to `mesh_db.json` read/write semantics implemented in `mesh-db.c`.

## Integration Role
Acts as operator documentation for the interactive tooling implemented by `cfgcli.c`, `mesh-db.c`, `remote.c`, and key management modules.

## Risks
- Human-error risk from manual file management when recreating networks.
- Minor doc typo (`dleted`) indicates document is not heavily linted.

## Study Notes
- Useful as the canonical statement of provisioning-db location policy.
- Confirms this tool is intentionally conservative about destructive network recreation.
