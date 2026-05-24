# Research: sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/v2/README.md

Source group: `group-033450-17540455e3f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/v2/README.md`
### Purpose
States that this directory contains the S2A v2 gRPC-Go client implementation.

### Important symbols/config
No symbols; this is only a one-line scope marker.

### Dependencies
None in this file.

### Integration role
Acts as package-level orientation for vendored `internal/v2` code.

### Risks
Low direct risk; no behavioral content.

### Study notes
Use this as entry-point context, then read `s2av2.go` for actual handshake and credential behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/google/s2a-go/internal/v2/s2av2.go`
### Purpose
Implements gRPC `TransportCredentials` backed by S2A v2 for client/server TLS handshakes, including stream creation to S2A, TLS config retrieval, fallback support (client side), and timeout handling.

### Important symbols/configuration
- `s2av2TransportCreds`: core state container implementing `credentials.TransportCredentials`.
- `NewClientCreds(...)` / `NewServerCreds(...)`: constructors wiring identity, verification mode, token manager, optional stream injector, and fallback handler.
- `ClientHandshake(...)` / `ServerHandshake(...)`: main handshake flows:
  1. connect to S2A (`createStream`)
  2. fetch TLS config from `tlsconfigstore`
  3. run TLS handshake via `credentials.NewTLS`.
- `NewClientTLSConfig(...)`: helper to fetch client TLS config directly (single-use expectation documented).
- `OverrideServerName(...)` + `removeServerNamePort(...)`: hostname normalization/override.
- `createStream(...)`: either injected `getS2AStream` or default gRPC `SetUpSession` against S2A service.
- `GetS2ATimeout()`: reads env var `S2A_TIMEOUT`, defaults to `6s`.
- Constants: `s2aSecurityProtocol = "tls"`, `defaultS2ATimeout = 6 * time.Second`.

### Dependencies
- Internal S2A packages: `fallback`, `service` dialer, `tokenmanager`, `tlsconfigstore`, `retry`, `stream`.
- gRPC/Protobuf: `grpc`, `credentials`, `grpclog`, `proto`.
- Protos: `commonpb.Identity`, `s2av2pb` request/response and verification mode.
- Standard libs: `context`, `crypto/tls`, `net`, `os`, `time`.

### Integration role
Vendored credential adapter used by higher layers to offload certificate/session policy decisions to the S2A control plane while preserving normal gRPC TLS handshake interfaces.

### Risks / sharp edges
- `Clone()` appears to omit copying `transportCreds`, `getS2AStream`, and `serverAuthorizationPolicy`; cloned credentials may not behave like originals.
- Logging bug: `grpclog.Info("Failed to get client TLS config from S2Av2: %v", err)` uses `Info` not `Infof`, so formatting may be lost.
- `createStream` has TODO about connection lifecycle; potential connection/resource leak concerns.
- `GetS2ATimeout()` silently falls back on invalid `S2A_TIMEOUT`; misconfiguration can go unnoticed.
- Client fallback path exists; server path has no fallback equivalent (hard fail on S2A errors).

### Study notes
- Trace `tlsconfigstore.GetTLSConfigurationForClient/Server` to understand cert material sourcing and verification enforcement.
- Inspect `retry.Run` policy (attempt count/backoff) to gauge handshake latency/failure behavior.
- Check how `service.Dial` manages underlying gRPC connection reuse/closure, since stream/conn lifetime is a key reliability factor.

