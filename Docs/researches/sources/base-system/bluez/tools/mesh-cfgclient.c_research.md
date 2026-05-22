# Research: `sources/base-system/bluez/tools/mesh-cfgclient.c`

## Purpose
Interactive mesh configuration client/provisioner for `bluetooth-meshd` over D-Bus. It handles network creation/attach, unprovisioned scanning, provisioning/reprovisioning, local key/subnet management, remote node import, and config DB export.

## Important symbols and configuration
- Core state structs: `meshcfg_app`, `meshcfg_node`, `unprov_device`, `generic_request`, `scan_data`.
- Main command menu entries include `create`, `discover-unprovisioned`, `provision`, `reprovision`, `subnet-*`, `appkey-*`, `node-import`, `export-db`.
- D-Bus interfaces registered:
  - `MESH_APPLICATION_INTERFACE`
  - `MESH_PROVISIONER_INTERFACE`
  - `MESH_ELEMENT_INTERFACE`
  - `MESH_PROVISION_AGENT_INTERFACE`
- Key call paths:
  - Mesh message/key send: `send_msg()`, `send_key()`.
  - Provisioning lifecycle: `cmd_start_prov()`, `prov_cmplt_call()`, `prov_fail_call()`.
  - Reprovision lifecycle: `cmd_start_reprov()`, `reprov_cmplt_call()`, `reprov_fail_call()`.
  - Config persistence: `setup_cfg_storage()`, `read_mesh_config()`, `cmd_export_db()`.

## Dependencies
- `ell` D-Bus and event utilities.
- BlueZ mesh headers and tool modules: `cfgcli`, `mesh-db`, `keys`, `remote`, `model`, `agent`.
- System bus access to `org.bluez.mesh` object model.

## Integration role
Acts as a provisioner/control-plane console that bridges operator commands into mesh daemon APIs and mirrors state into local JSON DB files (`config_db.json`, `export_db.json`).

## Risks and notable issues
- Option parsing bug: range handling checks `range_opt` but parses `address_opt` when calculating `high_addr`.
- `reprov_fail_call()` argument parsing appears incorrect (`"qs"` extraction into iterator-like variable), leaving `original` invalid.
- `property_changed()` dereferences `local->path` without an explicit `local` null-guard.
- Heavy mutable global state (`local`, `net_proxy`, `devices`, `prov_in_progress`) can make race/error recovery subtle.

## Study notes
- Read `proxy_added()/attach_node_reply()` first to understand object binding.
- Then follow provisioning callbacks to see how remote state and mesh DB state are kept in sync.
- Config export/import flows are useful references for D-Bus message iterator usage.
