# Research: sources/virtualization-containers/libvirt/src/remote/remote_daemon_dispatch.c

Source group: `group-029640-dd520c38789b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/src/remote/remote_daemon_dispatch.c`

- **Purpose**: Core RPC dispatch layer for libvirt remote daemon. It translates wire-level RPC requests/events into libvirt API calls, serializes replies/events back to XDR, and manages per-client connection/auth/event-callback lifecycle.
- **Important symbols/configuration**:
  - `daemonClientEventCallback`: tracks client/program/event/callback binding, including legacy vs callback-ID event mode.
  - Connection getters/openers: `remoteGet*Conn`, `remoteOpenConn`, `remoteDispatchConnectOpen`.
  - Event relay path: `remoteRelay*` handlers + `remoteDispatchObjectEventSend`.
  - Object marshalling helpers: `get_nonnull_*`, `make_nonnull_*`, `virTypedParamsSerialize/Deserialize`.
  - Compile-time behavior gates: `VIRTPROXYD`, `MODULE_NAME`, `WITH_SASL`, `SIZEOF_LONG < 8`.
  - Protocol tables/assertions: `domainEventCallbacks[]`, `networkEventCallbacks[]`, etc. with `G_STATIC_ASSERT(... == *_ID_LAST)`.
- **Dependencies**:
  - Heavy coupling to libvirt core APIs (`virConnect*`, `virDomain*`, `virNode*`, storage/network/secret/nodedev APIs).
  - RPC transport/message stack (`virNetServerClient`, `virNetMessage`, `virNetServerProgram`).
  - Access control/identity (`virIdentity`, ACL check helpers, polkit, SASL).
  - Generated dispatch stubs included from `*_daemon_dispatch_stubs.h`.
- **Integration role**:
  - Sits between RPC program definitions (`remote/qemu/lxc protocols`) and backend driver connections.
  - Centralizes per-client state (`daemonClientPrivate`), auth state transitions, stream/FD passing, async event registration/deregistration, and cleanup on client close.
  - Supports backward compatibility: legacy event registration APIs and modern callback-ID APIs coexist.
- **Risks / sharp edges**:
  - Very large monolithic file with repetitive patterns increases copy/paste drift risk.
  - ACL relay checks construct minimal `*Def` objects “just enough” for polkit checks (explicitly marked fragile in comments).
  - Mixed event send target usage (`callback->program` vs global `remoteProgram`) may be intentional for protocol routing, but easy to misuse during changes.
  - Many manual bounds checks/constants (`REMOTE_*_MAX`); missing one can become memory or protocol-surface bug.
  - Resource lifecycle is complex (FD passing, stream creation, callback arrays, lock/identity context); regressions likely if cleanup ordering changes.
  - Minor indicator of drift: small typo/inconsistent error text in logs/messages suggests maintainability friction.
- **Study notes**:
  - Read by vertical slice: `ConnectOpen/Auth` -> `Get*Conn` -> one dispatch family (`Domain*`, `Network*`) -> event register/relay/deregister path.
  - Track 3 recurring templates: typed-parameter RPCs, object lookup marshalling, and event callback bookkeeping.
  - Compare legacy vs callback-style domain event flows to understand compatibility constraints.

---

### FILE: `sources/virtualization-containers/libvirt/src/remote/remote_daemon_dispatch.h`

- **Purpose**: Public interface for the remote daemon dispatch module; exposes RPC procedure tables and client private-data lifecycle hooks.
- **Important symbols/configuration**:
  - Procedure arrays/counts: `remoteProcs/remoteNProcs`, `lxcProcs/lxcNProcs`, `qemuProcs/qemuNProcs`.
  - Client lifecycle API: `remoteClientNew`, `remoteClientFree`.
- **Dependencies**:
  - RPC server framework types from `rpc/virnetserverprogram.h` and `rpc/virnetserverclient.h`.
- **Integration role**:
  - Consumed by daemon/server setup code to register protocol handlers and allocate/free per-client dispatch private state.
- **Risks / sharp edges**:
  - Header is intentionally thin; main risk is ABI/signature mismatch with generated/implementation-side proc tables.
- **Study notes**:
  - Treat this file as module contract; real behavior is in `remote_daemon_dispatch.c` and generated stub tables.

