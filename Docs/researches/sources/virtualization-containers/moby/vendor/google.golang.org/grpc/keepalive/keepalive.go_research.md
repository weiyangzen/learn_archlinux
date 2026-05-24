# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/keepalive/keepalive.go

Source group: `group-034465-24e970a8a2e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/keepalive/keepalive.go`

### Purpose
Defines gRPC keepalive configuration data types (client and server) plus server enforcement policy. This file is declarative: it provides structs and field semantics, not runtime logic.

### Important symbols / configuration
- `ClientParameters`
  - `Time`: idle duration before client sends keepalive ping (floor noted as 10s).
  - `Timeout`: wait after ping before considering connection dead (doc notes default 20s if keepalive enabled and unset).
  - `PermitWithoutStream`: whether to ping with no active RPCs.
- `ServerParameters`
  - `MaxConnectionIdle`: close idle connections via GOAWAY.
  - `MaxConnectionAge`: max lifetime before GOAWAY (with ±10% jitter per comment).
  - `MaxConnectionAgeGrace`: grace period before forced close.
  - `Time`: server-side idle duration before ping (floor noted as 1s; comment says default 2h).
  - `Timeout`: post-ping wait before close (comment says default 20s).
- `EnforcementPolicy`
  - `MinTime`: minimum allowed client ping interval (comment says default 5m).
  - `PermitWithoutStream`: whether client pings without active streams are allowed.

### Dependencies
- Only standard library dependency: `time` (`time.Duration` fields).
- No direct imports of gRPC internals in this file; integration happens where these structs are consumed.

### Integration role
- Acts as shared API surface for keepalive tuning across client and server transport setup.
- In vendored `grpc` within Moby, this shapes connection liveness behavior, GOAWAY timing, and compatibility constraints between client ping behavior and server enforcement.
- Comments explicitly link interoperability expectations (e.g., client `Time` vs server `EnforcementPolicy.MinTime`).

### Risks / edge cases
- Misaligned client/server settings can trigger server-initiated disconnects/GOAWAY.
- Overly aggressive ping intervals increase network chatter and may violate server policy.
- Enabling `PermitWithoutStream` on client while server disallows it can cause connection churn.
- “Current default value” notes are documentation, not enforced in this file; effective defaults depend on consuming gRPC code/version.

### Study notes
- Read alongside runtime consumers in gRPC transport/server setup to see where minimums/defaults are applied.
- For behavior details referenced here, follow A8 keepalive proposal link in comments (`A8-client-side-keepalive.md`).
- Because this is vendored code, verify Moby’s pinned grpc version before assuming latest upstream keepalive semantics.

