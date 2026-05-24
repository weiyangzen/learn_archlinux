# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/stub/stub.go

Source group: `group-033231-7ef5882d7f96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/stub/stub.go`

### Purpose
Implements the containerd NRI plugin **stub runtime adapter**: it wraps a user plugin object, discovers which NRI lifecycle interfaces it implements, exposes a ttRPC plugin service, registers with runtime NRI, dispatches requests/events to plugin handlers, and manages connection lifecycle/start-stop semantics.

### Important Symbols / Configuration
- `type Plugin interface{}` plus many capability interfaces (`ConfigureInterface`, `SynchronizeInterface`, `CreateContainerInterface`, etc.): plugin declares support by implementing these.
- `type Stub interface`: control plane (`Run`, `Start`, `Stop`, `Wait`), unsolicited updates (`UpdateContainers`), timeout/version/logger getters.
- `type stub struct`: stateful implementation; key fields:
  - transport: `conn`, `rpcm` (multiplexer), `rpcl` (listener), `rpcs` (ttRPC server), `rpcc` (ttRPC client), `runtime` (NRI runtime client)
  - lifecycle/channels: `started`, `doneC`, `srvErrC`, `cfgErrC`
  - behavior/config: `events`, `handlers`, `registrationTimeout`, `requestTimeout`, `runtimeNRIVersion`, `pluginNRIVersion`
- Option pattern (`type Option func(*stub) error`) with notable options:
  - `WithPluginName`, `WithPluginIdx`, `WithSocketPath`, `WithConnection`, `WithDialer`, `WithTTRPCOptions`, `WithOnClose`, `WithLogger`.
- Defaults/constants:
  - `DefaultRegistrationTimeout`, `DefaultRequestTimeout`
  - env-driven identity/connection: `api.PluginNameEnvVar`, `api.PluginIdxEnvVar`, `api.PluginSocketEnvVar`
  - fallback socket: `api.DefaultSocketPath`
- Identity resolution:
  - `ensureIdentity()` derives `{idx,name}` from binary name via `api.ParsePluginName(...)` if unset.
- Event subscription safety:
  - `setupHandlers()` builds handler table + `events` mask from implemented interfaces.
  - `Configure()` rejects requested events outside implemented capabilities.

### Dependencies
- Internal NRI packages:
  - `github.com/containerd/nri/pkg/api` for protocol types/events/client.
  - `pkg/net` and `pkg/net/multiplex` for FD-based conn and muxed channels.
  - `pkg/log` for logging abstraction.
  - `pkg/version` for plugin NRI version from build info.
- RPC transport: `github.com/containerd/ttrpc`.
- Stdlib concurrency/networking: `context`, `net`, `sync`, `time`, etc.

### Integration Role
- Sits between plugin business logic and container runtime NRI service.
- Exposes `api.PluginService` handlers to runtime and forwards calls into plugin methods.
- Maintains bidirectional ttRPC over multiplexed single connection:
  - plugin सेवा listener (`multiplex.PluginServiceConn`)
  - runtime client channel (`multiplex.RuntimeServiceConn`)
- Handles registration handshake (`register`) and configuration synchronization (`cfgErrC` gate before `Start` returns).
- Supports runtime-initiated and unsolicited plugin-initiated container updates (`UpdateContainers`).

### Risks / Edge Cases
- `close()` only executes when `started == true`; before `Start` marks `started`, early failures rely on deferred cleanups, not `close()`.
- `UpdateContainers()` checks `runtime != nil` but no lock; possible race with concurrent `connClosed()/Stop()` state transitions.
- `Wait()` depends on `IsStarted()` snapshot; if stop occurs right around call, caller may miss waiting semantics.
- `connect()` honors `PluginSocketEnvVar` FD; malformed env/FD leads to startup failure.
- `Configure()` converts millisecond int64 values to `time.Duration`; bad runtime-provided values could create pathological timeouts.
- `StateChange()` silently ignores unhandled event types (returns success with no action), which may hide integration mismatches.

### Study Notes
- This file defines the **contract-by-interface** model for NRI plugins in Go: implemented interfaces auto-drive event mask generation.
- Startup sequence to remember: `connect -> mux -> server/client setup -> register -> wait Configure`.
- Synchronize flow supports chunked sync (`More` flag) via `collectSync()` and final `deliverSync()`.
- Version handling nuance: runtime NRI version may be inferred from runtime name/version when missing/unknown.
- Good entry points for deeper study: `api.EventMask` semantics, ttRPC close behavior (`WithOnClose`), and runtime expectations for `ValidateContainerAdjustment`.

