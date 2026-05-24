# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/credentials/credentials.go

Source group: `group-037696-8b44a043ceeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/credentials/credentials.go`

**Purpose**
- Defines gRPC’s core credential interfaces and shared auth metadata contracts, independent of any specific transport (TLS, etc.).
- Acts as the abstraction layer between gRPC transport stack and credential implementations (per-RPC tokens, transport handshakes, channelz security reporting).

**Important symbols / configuration**
- `PerRPCCredentials`: per-call metadata injection via `GetRequestMetadata`, plus `RequireTransportSecurity`.
- `TransportCredentials`: connection-level handshake contract (`ClientHandshake`, `ServerHandshake`), cloning, metadata via `Info`.
- `Bundle`: composable credential policy wrapper for transport + per-RPC credentials with mode switching.
- `SecurityLevel` + `CommonAuthInfo`: standardized security-strength signaling (`NoSecurity`, `IntegrityOnly`, `PrivacyAndIntegrity`).
- `RequestInfo`, `RequestInfoFromContext`, `NewContextWithRequestInfo`: context plumbing for per-RPC credential logic.
- `ClientHandshakeInfo`, `ClientHandshakeInfoFromContext`: context channel for address attributes into handshake logic.
- `CheckSecurityLevel`: backward-compatible enforcement helper; intentionally permissive if legacy auth types don’t expose `CommonAuthInfo`.
- `AuthorityValidator`: optional per-RPC `:authority` override validation hook.
- Channelz interfaces: `ChannelzSecurityInfo`, `ChannelzSecurityValue`, `OtherChannelzSecurityValue`.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`.
- gRPC internals: `google.golang.org/grpc/attributes`, `google.golang.org/grpc/internal/credentials`.
- Protobuf: `google.golang.org/protobuf/proto` for channelz security payloads.

**Integration role**
- This file is the contract surface consumed by concrete credential implementations (e.g., TLS in `tls.go`) and by gRPC core call/transport paths.
- Enables pluggable auth while preserving common semantics (security levels, authority handling, context-carried handshake/request info).

**Risks / edge cases**
- `CheckSecurityLevel` can return success for auth types lacking `GetCommonAuthInfo` or with invalid level, which preserves compatibility but weakens strict enforcement.
- Context-keyed metadata (`RequestInfo`, `ClientHandshakeInfo`) is easy to misuse outside intended gRPC-managed paths.
- Deprecated fields/methods (`ProtocolInfo.ServerName`, `TransportCredentials.OverrideServerName`) may cause confusion if used in new code.

**Study notes**
- Read this as API/contract definitions first; behavioral security properties depend on concrete implementations.
- Track all “experimental” APIs here; they are likely change points across grpc-go versions.


## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/credentials/tls.go`

**Purpose**
- Implements `TransportCredentials` using Go TLS for grpc-go.
- Enforces HTTP/2-over-TLS requirements (ALPN + TLS settings) while exposing TLS auth/channelz metadata.

**Important symbols / configuration**
- `TLSInfo`: concrete `AuthInfo` for TLS, includes `tls.ConnectionState`, `CommonAuthInfo`, optional `SPIFFEID`.
- `TLSInfo.ValidateAuthority(authority)`: verifies per-RPC authority override against peer leaf cert hostname.
- `tlsCreds`: concrete credential type with methods `ClientHandshake`, `ServerHandshake`, `Info`, `Clone`, `OverrideServerName`.
- ALPN enforcement path:
  - Checks `ConnectionState().NegotiatedProtocol`.
  - Uses `envconfig.EnforceALPNEnabled` to fail closed or log warning.
  - Help text constant: `alpnFailureHelpMessage`.
- `applyDefaults`:
  - Appends `h2` to `NextProtos`.
  - Defaults `MinVersion` to TLS 1.2 when appropriate.
  - Filters default cipher suites to exclude HTTP/2-forbidden TLS 1.2 suites (`tls12ForbiddenCipherSuites`).
- Constructor helpers:
  - `NewTLS`, `NewClientTLSFromCert`, `NewClientTLSFromFile`, `NewServerTLSFromCert`, `NewServerTLSFromFile`.
- Channelz export:
  - `TLSInfo.GetSecurityValue` -> `TLSChannelzSecurityValue` with cipher and remote cert raw bytes.

**Dependencies**
- Stdlib: `crypto/tls`, `crypto/x509`, `net`, `net/url`, `os`, `context`, `fmt`.
- gRPC internals: `internal/credentials` (TLS config clone, `h2` proto handling, syscall conn wrap, SPIFFE extraction), `internal/envconfig`, `grpclog`.

**Integration role**
- This is the primary production transport-security implementation plugged into the interfaces from `credentials.go`.
- It bridges gRPC authority semantics with TLS SNI/hostname validation and forwards security telemetry to channelz.

**Risks / edge cases**
- ALPN behavior is env-gated; non-enforcing mode can permit legacy peers and delay detection of incompatibility.
- `ClientHandshake` sets `cfg.ServerName` from `authority`; malformed/incorrect authority can break cert validation or routing.
- `OverrideServerName` mutates config and is deprecated; using it in shared credential objects can create subtle cross-connection behavior.
- `NewClientTLSFromFile` depends on PEM parse success; opaque failures if cert bundles are malformed.

**Study notes**
- Focus on handshake flow and default hardening in `applyDefaults`; that is where grpc-go aligns TLS config with HTTP/2 constraints.
- Compare client/server ALPN handling and logging paths to understand rollout compatibility behavior.

