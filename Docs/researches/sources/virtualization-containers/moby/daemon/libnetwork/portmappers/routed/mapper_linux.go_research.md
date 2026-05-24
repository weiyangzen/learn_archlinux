# Research: sources/virtualization-containers/moby/daemon/libnetwork/portmappers/routed/mapper_linux.go

Source group: `group-032597-59ccc9a095ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/portmappers/routed/mapper_linux.go`

### Purpose
Implements the Linux `routed` port-mapper driver for libnetwork. This mode does not perform NAT-based host port mapping; it returns bindings with forwarding enabled and strips host-port requests.

### Important symbols / configuration
- `const driverName = "routed"`
  - Registration key used by libnetwork.
- `Register(r portmapperapi.Registerer) error`
  - Registers this mapper via `r.Register(driverName, NewPortMapper())`.
- `type PortMapper struct{}`
  - Stateless mapper implementation.
- `NewPortMapper() PortMapper`
  - Constructor returning an empty value.
- `MapPorts(ctx, reqs) ([]portmapperapi.PortBinding, error)`
  - Core behavior:
    - Returns `nil, nil` for empty input.
    - Copies each requested binding (`c.Copy()`).
    - Forces `Forwarding: true`.
    - If `HostPort`/`HostPortEnd` are set, logs and zeroes them (ignored because NAT disabled).
- `UnmapPorts(...) error`
  - No-op, always returns `nil`.

### Dependencies
- `context` for logging context propagation.
- `github.com/containerd/log` for structured log emission.
- `github.com/moby/moby/v2/daemon/libnetwork/portmapperapi` for registration and binding/request types.

### Integration role
This file is one strategy implementation behind libnetwork’s port-mapper abstraction. It plugs in under the `"routed"` driver name and provides predictable “routing-only” semantics when NAT/host-port publishing is not used.

### Risks / caveats
- Host port settings are silently normalized to zero after only an info log; callers expecting explicit failure may miss misconfiguration.
- `UnmapPorts` is intentionally empty; cleanup expectations must be handled elsewhere.
- Returning `nil, nil` on empty input requires callers to tolerate nil slices.

### Study notes
- Compare with other portmapper drivers in the same tree (likely NAT/bridge variants) to understand behavior differences.
- Trace where `"routed"` is selected in daemon/network config to see when this mapper is active.
- Check `portmapperapi.PortBindingReq.Copy()` and `PortBinding.Forwarding` semantics to confirm downstream effects.

