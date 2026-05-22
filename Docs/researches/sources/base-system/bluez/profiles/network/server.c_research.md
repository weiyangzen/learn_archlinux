# Research: `sources/base-system/bluez/profiles/network/server.c`

## Purpose
Implements adapter-side PAN server functionality and D-Bus `org.bluez.NetworkServer1` API. It listens for inbound BNEP connections, performs authorization/setup, registers SDP records, and manages active server sessions bound to Linux bridges.

## Important Symbols and Behavior
- Constants:
- `NETWORK_SERVER_INTERFACE = "org.bluez.NetworkServer1"`.
- `BNEP_INTERFACE = "bnep%d"`.
- `SETUP_TIMEOUT` defined but not used.
- Data structures:
- `network_adapter`: per-adapter listener (`bt_io_listen` channel), pending setup session, and list of `network_server` entries.
- `network_server`: per-role server state (local addr, bridge name, SDP record id, sessions, disconnect watch).
- `network_session`: per-connection pending/active session data (`dst`, iface name, IO watch).
- SDP builder:
- `server_record_new(name, id)` constructs role-specific PAN service record (NAP/GN/PANU), access protocols (L2CAP+BNEP), supported network protocol types (IPv4/ARP), and `SDP_ATTR_SECURITY_DESC` based on global `security`.
- Inbound connect path:
- `confirm_event` handles incoming L2CAP BNEP connection, enforces single setup-in-progress, requests authorization (`btd_request_authorization`).
- `auth_cb` accepts or rejects after auth.
- `connect_event` installs `bnep_setup` read watch.
- `bnep_setup` peeks request, extracts destination role, resolves server/bridge, and calls `bnep_server_add`.
- D-Bus methods:
- `Register(uuid, bridge)`: activates SDP record for role and pins owner disconnect watch.
- `Unregister(uuid)`: removes disconnect watch and tears down record/sessions.
- Lifecycle:
- `server_register`/`server_unregister` add/remove per-adapter role servers and register/unregister D-Bus interface.
- `server_disconnect` and `server_remove_sessions` perform teardown on owner disconnect/unregister.

## Dependencies
- BlueZ adapter/SDP/authorization/dbus helpers.
- BTIO for listening/accepting BNEP PSM channels.
- Local BNEP module for actual kernel session/bridge operations.
- GLib GSList and main-loop watchers.

## Integration Role
Represents server-side half of the network profile. `manager.c` invokes this per adapter and PAN role; `bnep.c` provides low-level setup and interface creation used by this module.

## Risks and Observations
- `bnep_setup` allows path continuation even when `bridge` is unresolved (`ns` missing); this logs an error but still calls `bnep_server_add` with possibly null bridge, relying on downstream validation.
- Pending setup is serialized per adapter (`na->setup` single slot), so burst incoming connects are dropped while one setup is active.
- D-Bus owner watch strongly ties lifecycle to registering client process; disconnect triggers cleanup automatically.
- `SETUP_TIMEOUT` constant is currently dead code.

## Study Notes
- Server roles are created eagerly (`server_register`) but become usable only after D-Bus `Register` supplies a bridge and SDP record.
- Session teardown calls `bnep_server_delete` only when iface name was populated, avoiding duplicate delete attempts for failed setups.
