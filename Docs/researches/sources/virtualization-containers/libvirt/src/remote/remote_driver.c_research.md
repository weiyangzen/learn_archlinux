# Research: sources/virtualization-containers/libvirt/src/remote/remote_driver.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/remote/remote_driver.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/remote/remote_driver.c/chunk-60db179cb2ed-00001-of-00002_research.md` |
| 2 | 262144-302642 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/remote/remote_driver.c/chunk-60db179cb2ed-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-60db179cb2ed-00001-of-00002`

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

### Chunk 2: `chunk-60db179cb2ed-00002-of-00002`

## `sources/virtualization-containers/libvirt/src/remote/remote_driver.c` (chunk `60db179cb2ed-00002-of-00002`)

**Purpose**
- This chunk is the tail of libvirt’s remote client driver: it implements a few newer domain RPC wrappers, object marshal/unmarshal helpers, and the final driver vtable registration wiring.
- It bridges public libvirt driver callbacks to RPC procedures (`REMOTE_PROC_*`) and then registers those callback tables into libvirt core (`remoteRegister`).

**Important symbols and configuration**
- RPC wrapper functions:
  - `remoteDomainGetGuestInfo`
  - `remoteDomainAuthorizedSSHKeysGet` / `remoteDomainAuthorizedSSHKeysSet`
  - `remoteDomainGetMessages`
  - `remoteDomainFDAssociate` (uses `callFull` for FD passing)
- Bound checks and protocol limits:
  - `REMOTE_DOMAIN_GUEST_INFO_PARAMS_MAX`
  - `REMOTE_DOMAIN_AUTHORIZED_SSH_KEYS_MAX`
  - `REMOTE_DOMAIN_MESSAGES_MAX`
- Serialization/deserialization path:
  - `virTypedParamsDeserialize(...)`
  - `xdr_remote_*` encoders/decoders
- Object conversion helpers:
  - `get_nonnull_*` converts on-wire structs to `vir*Ptr` objects (`virGetDomain`, `virGetNetwork`, etc.)
  - `make_nonnull_*` converts local objects to on-wire non-null structs (copying names/UUIDs, IDs)
- Driver tables:
  - `virHypervisorDriver hypervisor_driver` (large callback map with version comments)
  - `virNetworkDriver`, `virInterfaceDriver`, `virStorageDriver`, `virSecretDriver`, `virNodeDeviceDriver`, `virNWFilterDriver`
  - `virConnectDriver connect_driver` aggregates subsystem drivers
  - `virStateDriver state_driver`
- Registration entrypoint:
  - `int remoteRegister(void)` calls `virRegisterConnectDriver` and `virRegisterStateDriver`

**Dependencies**
- Internal RPC transport helpers: `call`, `callFull`, `remoteDriverLock`.
- libvirt object APIs: `virGetDomain`, `virGetNetworkPort`, `virObjectUnref`, etc.
- GLib utilities/macros: `g_auto`, `g_new0`, `g_steal_pointer`.
- XDR-generated protocol structs and proc IDs (`remote_*_args/ret`, `xdr_remote_*`).

**Integration role**
- This code is the binding layer that makes the remote transport appear as a full-featured libvirt driver.
- The large callback tables are effectively the feature surface contract: if a callback is present here, remote clients can route that API over RPC (subject to server support/version compatibility).

**Risks and edge cases**
- Limit enforcement mismatch risk if client/server constants diverge (`*_MAX` checks may reject or truncate unexpected data).
- Ownership correctness is critical in `g_steal_pointer` loops; mistakes could leak or double-free returned arrays.
- `make_nonnull_*` mostly passes pointer fields through; safe only if call path serializes immediately and doesn’t outlive source objects.
- Lock scope (`remoteDriverLock`) must remain consistent around RPC calls to avoid races in shared connection-private state.
- Version-commented callback table is maintenance-sensitive; missing/incorrect mapping can silently break API availability.

**Study notes**
- Read this chunk together with earlier `remote_driver.c` portions defining `call/callFull`, error policy, and event handling to understand full control flow.
- Cross-check corresponding protocol definitions (`remote_protocol.x` / generated headers) for each `REMOTE_PROC_*` used here.
- For compatibility analysis, treat version comments in driver tables as a timeline of remote API exposure.
