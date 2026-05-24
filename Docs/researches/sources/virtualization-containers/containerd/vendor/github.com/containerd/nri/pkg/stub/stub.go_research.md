# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/stub/stub.go

Source group: `group-028784-a6d7d70ca8b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/stub/stub.go`

### Purpose
Implements the NRI plugin-side **stub runtime bridge** for containerd: it wraps a plugin implementation, discovers which lifecycle interfaces it supports, connects/registers to the runtime over ttrpc, dispatches NRI requests/events to plugin handlers, and manages plugin process lifecycle (`Start`/`Run`/`Stop`/`Wait`).

### Important symbols and configuration
- `type Plugin interface{}` + many optional handler interfaces (`ConfigureInterface`, `CreateContainerInterface`, etc.): capability is opt-in by interface implementation.
- `type Stub interface`: public control plane for plugin lifecycle and outbound updates.
- `type stub struct`: core state (connection/ttrpc server+client, handler table, event mask, timeouts, version info, synchronization buffer, mutex-protected lifecycle flags).
- `setupHandlers()`: maps implemented interfaces to function pointers and builds `events` subscription mask; errors if none implemented.
- `ensureIdentity()`: resolves plugin `idx`/`name` from env or binary name (`api.ParsePluginName`).
- Options pattern (`WithPluginName`, `WithPluginIdx`, `WithSocketPath`, `WithConnection`, `WithDialer`, `WithTTRPCOptions`, `WithLogger`, `WithOnClose`) controls construction-time behavior.
- Env/config inputs:
  - `api.PluginNameEnvVar`, `api.PluginIdxEnvVar`
  - `api.PluginSocketEnvVar` (fd-based socket handoff)
  - fallback socket path `api.DefaultSocketPath`
- Timeouts:
  - defaults: `DefaultRegistrationTimeout`, `DefaultRequestTimeout`
  - overridden from `ConfigureRequest` (`RegistrationTimeout`, `RequestTimeout` in ms).

### Dependencies
- Internal NRI packages: `api`, `log`, `net`, `net/multiplex`, `version`.
- Transport/RPC: `github.com/containerd/ttrpc`.
- Standard libs: `context`, `net`, `sync`, `time`, `os`, `filepath`, `strconv`, `errors`, `fmt`.

### Integration role
- Acts as adapter between:
  - runtime-facing NRI `PluginService` server methods, and
  - plugin-implemented Go interfaces.
- Uses one underlying connection multiplexed into:
  - plugin service listener (`multiplex.PluginServiceConn`) for inbound runtime calls/events,
  - runtime service client channel (`multiplex.RuntimeServiceConn`) for outbound calls like registration and unsolicited `UpdateContainers`.
- Registration flow:
  1. connect/dial (or use injected fd/conn),
  2. start ttrpc server/client,
  3. `RegisterPlugin`,
  4. block until `Configure` succeeds (via `cfgErrC`).
- Synchronization flow supports chunked `SynchronizeRequest` accumulation using `req.More` (`collectSync`/`deliverSync`).

### Risks / edge cases
- `close()` is a no-op unless `started == true`; if `Start()` fails before setting `started`, resource cleanup relies on deferred local closures (handled, but subtle lifecycle coupling).
- `UpdateContainers()` uses `context.Background()` (no timeout/cancel), so caller cannot bound latency here.
- `cfgErrC` wait in `Start()` assumes runtime will issue `Configure`; startup can block until timeout/error path elsewhere.
- Version inference fallback in `Configure` can leave runtime NRI version as provided/unknown if inference fails.
- Identity parsing depends on executable naming convention when env/options not set.

### Study notes
- This file is the **central contract surface** for writing NRI plugins: implement desired interfaces, then call `stub.New(...).Run(...)`.
- Event subscription safety check is important: plugin cannot subscribe to events it cannot handle (`events & ^stub.events` validation).
- For debugging startup issues, inspect: `connect()` path (env fd vs dial), `register()`, then `Configure()` delivery via `cfgErrC`.

