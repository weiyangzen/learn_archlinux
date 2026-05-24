# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/resolver/dns/dns_resolver.go

Source group: `group-035988-eb425f6774b8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/resolver/dns/dns_resolver.go`

### Purpose
Thin public-facing wrapper for gRPC DNS resolver controls. It exposes startup-time tuning knobs and a builder accessor, while delegating real resolver behavior to `google.golang.org/grpc/internal/resolver/dns`.

### Important symbols / configuration
- `SetResolvingTimeout(timeout time.Duration)`
  - Sets global `dns.ResolvingTimeout` used by DNS resolution requests.
  - Doc default: 30s.
- `SetMinResolutionInterval(d time.Duration)`
  - Sets global `dns.MinResolutionInterval` to throttle re-resolution frequency.
- `NewBuilder() resolver.Builder`
  - Returns `dns.NewBuilder()`.
  - Marked deprecated; preferred path is `resolver.Get("dns")`.

### Dependencies
- Standard library: `time`
- gRPC internal DNS implementation: `google.golang.org/grpc/internal/resolver/dns`
- gRPC resolver API: `google.golang.org/grpc/resolver`

### Integration role
Acts as compatibility/bridge API in vendored gRPC:
- Lets applications configure DNS resolver timing globally at process startup.
- Preserves older builder-construction usage while steering callers to resolver registry (`resolver.Get("dns")`).

### Risks
- Global mutable state (`dns.ResolvingTimeout`, `dns.MinResolutionInterval`) is explicitly not thread-safe post-init.
- Misconfiguration can degrade discovery behavior:
  - timeout too low => premature failures
  - timeout too high => slow failover/discovery
  - interval too low => excessive DNS churn
- Deprecated `NewBuilder` may keep legacy patterns alive and complicate upgrades.

### Study notes
- This file contains no DNS algorithmic logic; inspect `internal/resolver/dns` for actual resolution, polling, and error behavior.
- For migration analysis, track callsites that use `NewBuilder` vs `resolver.Get("dns")`.
- Because this is vendored code, verify upstream version alignment before patching locally.

