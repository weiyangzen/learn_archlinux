# Research: sources/base-system/bluez/mesh/mesh.c

## Purpose
Top-level mesh daemon orchestration: initialization, settings parsing, DBus Network1 API handling, provisioning/join/create/import workflows, and global cleanup.

## Important Symbols
- `struct bt_mesh mesh`: global runtime settings/state (IO, feature defaults, provisioning timeout, CRPL, etc.).
- `mesh_init()`: initializes model/agent subsystems, loads storage, parses config, creates IO.
- `mesh_cleanup()`: detaches IO, fails pending requests, tears down node/model/net/key subsystems.
- DBus handlers: `join_network_call`, `cancel_join_call`, `attach_call`, `leave_call`, `create_network_call`, `import_call`.
- Provisioning callbacks: `node_init_cb`, `prov_complete_cb`, `send_join_failed`.
- Status helpers: `mesh_status_str()`, `mesh_prov_status_str()`.

## Dependencies
- Node/net/model/provision/agent/dbus subsystems.
- `mesh_io` abstraction for radio transport.
- `mesh-main.conf` via `parse_settings()`.

## Integration Role
- Entry point that binds persistent node storage, IO backend readiness, and external DBus API into one daemon lifecycle.

## Risks / Observations
- Global singleton state (`mesh`, `join_pending`) means one in-flight join and one daemon mesh context.
- `parse_settings()` range checks are not fully consistent with comments (e.g., FriendQueue upper bound).
- Pending DBus calls are retried via 1-second timeouts for busy nodes; repeated contention can accumulate delayed work.

## Study Notes
- Join and create flows differ: join uses provisioning acceptor path; create/import shortcut directly to local node creation then `JoinComplete` callback.
