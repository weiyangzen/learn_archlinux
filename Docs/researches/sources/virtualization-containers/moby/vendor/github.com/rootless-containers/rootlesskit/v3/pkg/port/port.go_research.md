# Research: sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/port/port.go

Source group: `group-033912-652f43876c8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/rootless-containers/rootlesskit/v3/pkg/port/port.go`

### Purpose
Defines the core port-forwarding abstractions for RootlessKit’s port subsystem: shared request/status structs plus parent/child driver interfaces used by different network backends.

### Important symbols and configuration
- `Spec`
  - Port mapping request model: `Proto`, `ParentIP`, `ParentPort`, `ChildPort`, `ChildIP`.
  - Protocol is constrained by comment to `tcp/tcp4/tcp6/udp/udp4/udp6`.
  - Defaults are documented for `ChildIP` by driver type (builtin vs slirp4netns vs gvisor-tap-vsock).
- `Status`
  - Runtime record containing integer `ID` and the original `Spec`.
- `Manager` (must be thread-safe)
  - CRUD-like API for mappings: `AddPort`, `ListPorts`, `RemovePort`.
- `VirtualNetworkProvider`
  - Minimal capability contract for network drivers that can expose an in-process virtual network via `Mux() *http.ServeMux`.
- `ChildContext`
  - Optional runtime context for parent driver startup:
  - tap `IP`, optional virtual `Network`, and `GatewayIP`.
- `ParentDriver`
  - Extends `Manager` and adds:
  - `Info()` for driver metadata (`api.PortDriverInfo`),
  - `OpaqueForChild()` for child control handoff data,
  - `RunParentDriver(...)` lifecycle (signals readiness, blocks until quit).
- `ChildDriver`
  - `RunChildDriver(...)` executes in child namespaces (except detached netns).

### Dependencies
- Stdlib: `context`, `net`, `net/http`.
- Internal package: `github.com/rootless-containers/rootlesskit/v3/pkg/api` (for `PortDriverInfo`).

### Integration role
Acts as the interface boundary between:
- Port manager logic and concrete parent driver implementations.
- Parent process and child process handoff (`opaque` map).
- Port drivers and optional virtual-network-capable network drivers (`VirtualNetworkProvider` + `ChildContext`).

### Risks / design sensitivities
- Thread safety is mandatory for `Manager`; implementations that miss locking can race under concurrent add/remove/list operations.
- `Proto` validity is documented but not enforced here; validation must occur in implementations/callers.
- `OpaqueForChild()` is untyped (`map[string]string`), so key conventions are implicit and error-prone across driver versions.
- `RunParentDriver` readiness depends on proper `initComplete` signaling; missed signaling can deadlock startup orchestration.
- `ChildContext` is optional (`nil` allowed), so parent drivers must handle absence of virtual network context safely.

### Study notes
- This file is contract-only (types/interfaces), not behavior.
- To understand actual forwarding behavior, inspect concrete implementations of `ParentDriver`/`ChildDriver` and where `Spec` validation occurs.
- `VirtualNetworkProvider` suggests a decoupled design where some network drivers expose an HTTP-mux-based virtual network control plane while others do not.

