# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/credentials/credentials.go

Source group: `group-029205-9c7bf9027ec2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/credentials/credentials.go`

- **Purpose**
  - Defines the core gRPC credentials API surface: per-RPC auth metadata, transport handshakes, auth info, security levels, and credential bundles.
  - Acts as the contract layer that concrete mechanisms (TLS, ALTS, insecure, token creds, etc.) implement.

- **Important symbols / configuration**
  - `PerRPCCredentials`: `GetRequestMetadata()` + `RequireTransportSecurity()`.
  - `TransportCredentials`: `ClientHandshake`, `ServerHandshake`, `Info`, `Clone`, `OverrideServerName` (deprecated path).
  - `Bundle`: combined transport + per-RPC creds with mode switching via `NewWithMode`.
  - `SecurityLevel` enum: `NoSecurity`, `IntegrityOnly`, `PrivacyAndIntegrity` (zero is intentionally invalid).
  - `CommonAuthInfo`: embed point for exposing `SecurityLevel` in `AuthInfo`.
  - Context plumbing:
    - `RequestInfo`, `RequestInfoFromContext`, `NewContextWithRequestInfo`.
    - `ClientHandshakeInfo`, `ClientHandshakeInfoFromContext`.
  - Compatibility helper:
    - `CheckSecurityLevel(ai, level)` is backward-compatible and tolerates missing `GetCommonAuthInfo` or invalid zero level.
  - Channelz hooks:
    - `ChannelzSecurityInfo`, `ChannelzSecurityValue`, `OtherChannelzSecurityValue`.
  - Sentinel error: `ErrConnDispatched`.

- **Dependencies**
  - External gRPC internals: `google.golang.org/grpc/internal/credentials` for context extraction.
  - gRPC attributes: `google.golang.org/grpc/attributes`.
  - Protobuf type for channelz payloads: `google.golang.org/protobuf/proto`.
  - Standard libs: `context`, `errors`, `fmt`, `net`.

- **Integration role**
  - Central interface boundary between gRPC transport stack and credential implementations.
  - Provides shared semantics for connection-level auth, per-RPC metadata injection, authority validation extension, and observability data (channelz).

- **Risks / sharp edges**
  - Many APIs are explicitly experimental; downstream code should expect churn.
  - Deprecated fields/methods (`ProtocolInfo.ServerName`, `SecurityVersion`, `OverrideServerName`) can mislead new integrations.
  - `CheckSecurityLevel` permissive fallback may mask weak or absent security-level signaling in custom `AuthInfo`.
  - `OtherChannelzSecurityValue.Value` may leak sensitive protocol details if implementers include too much data.

- **Study notes**
  - This file is primarily contracts and compatibility behavior, not policy enforcement.
  - For real behavior (TLS defaults, ALPN handling, cert validation), pair this with concrete impl files like `tls.go`.

---

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/credentials/tls.go`

- **Purpose**
  - Implements `TransportCredentials` for TLS (`tlsCreds`) and exposes helpers for client/server TLS credential construction.
  - Enforces gRPC-over-TLS protocol requirements (HTTP/2 ALPN, TLS version/cipher defaults).

- **Important symbols / configuration**
  - `TLSInfo` (`AuthInfo` + `CommonAuthInfo` + optional `SPIFFEID`), `AuthType() == "tls"`.
  - `TLSInfo.ValidateAuthority(authority)` verifies override authority hostname against peer leaf cert.
  - Handshake methods:
    - `ClientHandshake(ctx, authority, rawConn)`:
      - clones config, derives `ServerName` from authority, runs handshake with context cancellation.
      - checks negotiated ALPN (`h2` expected; empty rejected when `envconfig.EnforceALPNEnabled`).
      - sets `SecurityLevel: PrivacyAndIntegrity`, extracts SPIFFE ID, wraps syscall conn.
    - `ServerHandshake(rawConn)`:
      - performs TLS handshake, ALPN enforcement with same env gate, builds `TLSInfo`.
  - Defaulting path:
    - `NewTLS(c)` -> `applyDefaults(c)` and wraps `GetConfigForClient` return values too.
    - `applyDefaults`:
      - appends `h2` to `NextProtos`.
      - sets `MinVersion` to TLS1.2 unless user constraints conflict.
      - populates cipher suites from `tls.CipherSuites()` excluding RFC7540-forbidden TLS1.2 suites (`tls12ForbiddenCipherSuites`).
  - Constructors:
    - Client: `NewClientTLSFromCert`, `NewClientTLSFromFile`.
    - Server: `NewServerTLSFromCert`, `NewServerTLSFromFile`.
  - Channelz support:
    - `TLSInfo.GetSecurityValue()` returns `TLSChannelzSecurityValue` with cipher suite name and remote cert raw bytes.
  - Logging/help:
    - `alpnFailureHelpMessage` points to grpc-go ALPN enforcement issue context.

- **Dependencies**
  - Standard crypto/network: `crypto/tls`, `crypto/x509`, `net`, `net/url`, `os`, `context`.
  - gRPC internals: `internal/credentials` (`CloneTLSConfig`, `AppendH2ToNextProtos`, `SPIFFEIDFromState`, `WrapSyscallConn`).
  - gRPC env/logging: `internal/envconfig`, `grpclog`.

- **Integration role**
  - Concrete default TLS path used by gRPC clients/servers in containerd’s vendored grpc-go.
  - Bridges app-level authority overrides to TLS server-name verification.
  - Supplies channelz-visible security metadata and `AuthInfo` for downstream security checks.

- **Risks / sharp edges**
  - ALPN behavior depends on `envconfig.EnforceALPNEnabled`; toggling changes compatibility/security posture.
  - `OverrideServerName` mutates config and is deprecated; modern authority handling should use channel options.
  - `ValidateAuthority` relies on peer cert presence and leaf hostname validity; custom cert setups/SAN mismatches will fail.
  - `NewClientTLSFromFile` failure modes are coarse (`failed to append certificates`) and can hide PEM formatting/root chain issues.
  - Cipher defaults apply only when `CipherSuites == nil`; custom suite lists can accidentally violate HTTP/2 expectations if misconfigured.

- **Study notes**
  - Key behavior is in `applyDefaults` + ALPN enforcement blocks; these determine most runtime interoperability issues.
  - `ClientHandshake`’s goroutine + context select is the cancellation mechanism worth tracing for connection-timeout behavior.

