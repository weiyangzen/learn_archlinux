# Research: `sources/base-system/bluez/profiles/network/manager.c`

## Purpose
Network profile plugin entrypoint. Loads config, initializes BNEP/server subsystems, and registers three BlueZ profiles (`network-panu`, `network-gn`, `network-nap`).

## Important Symbols and Config
- `conf_security` (default `TRUE`), populated by `read_config(CONFIGDIR "/network.conf")`.
- Config key: `[General] DisableSecurity=true` flips `conf_security` to false.
- Adapter probe/remove handlers:
- `panu_server_probe/remove` -> `server_register/unregister(..., BNEP_SVC_PANU)`.
- `gn_server_probe/remove` -> same for `BNEP_SVC_GN`.
- `nap_server_probe/remove` -> same for `BNEP_SVC_NAP`.
- Profile structs:
- `panu_profile`, `gn_profile`, `nap_profile` each wire `connection_*` device callbacks plus server adapter callbacks.
- Plugin lifecycle:
- `network_init`: config read -> `bnep_init` -> `server_init(conf_security)` -> register profiles.
- `network_exit`: unregister profiles -> `bnep_cleanup`.

## Dependencies
- BlueZ plugin/profile framework macros (`BLUETOOTH_PLUGIN_DEFINE`).
- Local modules: `bnep`, `connection`, `server`.
- GLib key file parsing for configuration.

## Integration Role
Top-level composition unit for this directory. It binds server and client behaviors into BlueZ’s plugin system and exposes PAN roles to core profile machinery.

## Risks and Observations
- If `server_init` fails after `bnep_init`, init returns failure without explicit rollback of `bnep_init` resources in this function.
- All three PAN services share one PSM listener by design; routing depends on BNEP setup destination role.
- Config parse failures are non-fatal and silently fall back to secure defaults (good for safety, may hide deployment mistakes).

## Study Notes
- `local_uuid`/`remote_uuid` combinations in profile structs encode initiator/acceptor semantics for PAN role pairing.
- Plugin is minimal orchestration logic; heavy behavior lives in `connection.c` and `server.c`.
