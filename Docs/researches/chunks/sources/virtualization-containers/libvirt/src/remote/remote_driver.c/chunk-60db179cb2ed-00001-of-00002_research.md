## `sources/virtualization-containers/libvirt/src/remote/remote_driver.c` (chunk 1/2)

### Purpose
Implements the client-side remote libvirt driver that proxies `virConnect`/domain/network/storage/node/secret operations to a remote daemon over RPC (XDR-based), including transport setup, authentication, event delivery, stream I/O, and migration flows.

### Important symbols and configuration
- `struct private_data`: core per-connection state (`virNetClient`, protocol programs for remote/QEMU/LXC, TLS context, event state, close callback state, server feature booleans, mutex, RPC counter, `localUses` ref-like usage count).
- `inside_daemon`, `monolithic_daemon`: alter open behavior to avoid re-entering local daemon drivers incorrectly.
- `call()` / `callFull()`: central RPC dispatch; chooses protocol program (`REMOTE_CALL_QEMU`, `REMOTE_CALL_LXC`, default remote), temporarily unlocks around network call, handles fd passing.
- `doRemoteOpen()` / `remoteConnectOpen()`: URI parsing + transport selection + auth + feature probing + event program registration.
- URI/query args parsed in `doRemoteOpenExtractURIArgs`: `name`, `command`, `socket`, `auth`, `sshauth`, `netcat`, `keyfile`, `pkipath`, `known_hosts`, `known_hosts_verify`, `tls_priority`, `mode`, `proxy`, `no_sanity`, `no_verify`, `no_tty`.
- Config keys consumed: `remote_mode`, `remote_proxy`, `tls_priority`.
- Auth paths: `remoteAuthenticate()` with `REMOTE_AUTH_NONE`, `REMOTE_AUTH_SASL` (`#if WITH_SASL`), `REMOTE_AUTH_POLKIT`.
- Event plumbing: large `remoteEvents[]` table maps RPC event proc IDs to builders; explicitly supports legacy events (no callback ID) and modern callback-filtered events.
- Stream driver: `remoteStreamDrv` with send/recv/hole/event callback support backed by `virNetClientStream`.

### Dependencies
- Networking/RPC: `virnetclient*`, `virnetclientprogram*`, `virnetclientstream*`, `remote_protocol.h`, `qemu_protocol.h`, `lxc_protocol.h`.
- Object model/events: `domain_event.h`, `network_event.h`, `storage_event.h`, `node_device_event.h`, `secret_event.h`, `virObjectEventState*`.
- Auth/security: TLS (`virNetTLSContext`), SASL (`virNetSASL*`), polkit RPC, URI/auth config helpers.
- Serialization helpers: typed parameter serialize/deserialize paths and generated client stubs via:
  - `remote_client_bodies.h`
  - `lxc_client_bodies.h`
  - `qemu_client_bodies.h`

### Integration role
Acts as the main glue layer between public libvirt APIs and remote daemon procedures:
- Converts local handles to remote nonnull structs (`make_nonnull_*`) and back (`get_nonnull_*`).
- Enforces protocol bounds (`*_MAX` checks) before/after RPC.
- Bridges async remote events into local event queues with callback-ID mapping.
- Supports multi-transport operation (UNIX/TCP/TLS/SSH/libssh/libssh2/ext) and fd-passing RPC for graphics/monitor/file-aware operations.
- Provides migration v2/v3 and “params” APIs, including tunnel stream setup.

### Risks and fragile areas
- Concurrency/lifetime complexity: `callFull()` unlock/relock pattern plus `localUses` usage counter is correctness-critical.
- Close-path complexity: `remoteConnectClose()` in this chunk appears to unlock both inside and after the `!localUses` branch; worth verifying in full file for double-unlock/use-after-free safety.
- Backward-compat event duality (legacy vs callback-filtered) can cause subtle filtering/registration mismatches.
- Security footguns via URI flags (`no_verify`, `no_sanity`) and `ext` transport intentionally not marked secure.
- Heavy manual ownership transfer (`g_steal_pointer`, fd arrays, typed params) increases leak/double-free risk if error paths drift.

### Study notes
- Start tracing from `remoteConnectOpen()` → `doRemoteOpen()` → `remoteAuthenticate()` → `remoteCallOpen()`.
- Compare event registration/deregistration pairs for each object type; callbackID remote/local mapping is central.
- For feature work, verify constants/procedure IDs against protocol headers and generated `*_client_bodies.h`.
- This is chunk 1/2 and ends mid-function (`remoteNetworkPortGetParameters`), so driver tables/final registrations likely continue in chunk 2.
