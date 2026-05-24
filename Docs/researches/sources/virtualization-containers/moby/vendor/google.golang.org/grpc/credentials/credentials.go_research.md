# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/credentials.go

Source group: `group-034412-2ed9610bf8cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/credentials.go`

- **Purpose:** Defines the core gRPC credential abstractions used across transports and per-RPC auth metadata, plus helper/context plumbing for handshake/request auth state.
- **Important symbols/config:**
  - `PerRPCCredentials` (`GetRequestMetadata`, `RequireTransportSecurity`) for token/metadata injection per call.
  - `TransportCredentials` contract for client/server handshakes, protocol info, cloning, and (deprecated) server-name override.
  - `SecurityLevel` enum + `CommonAuthInfo` + `CheckSecurityLevel()` for capability checks with backward-compat behavior.
  - `AuthInfo`, optional `AuthorityValidator`, experimental `Bundle` mode switcher.
  - Context carriers: `RequestInfo`, `RequestInfoFromContext`, `NewContextWithRequestInfo`, `ClientHandshakeInfoFromContext`.
  - Channelz-facing types: `ChannelzSecurityInfo`, `ChannelzSecurityValue`, `OtherChannelzSecurityValue`.
- **Dependencies:** `context`, `net`, `errors`, `fmt`, gRPC `attributes`, internal `google.golang.org/grpc/internal/credentials`, protobuf `proto.Message`.
- **Integration role:** This is the API surface and shared glue that concrete credential impls (like TLS, ALTS, insecure, oauth/per-RPC creds) must satisfy; higher layers rely on these interfaces for connection setup and auth policy enforcement.
- **Risks/edge cases:**
  - `CheckSecurityLevel()` intentionally passes when `AuthInfo` lacks `GetCommonAuthInfo()` or security level is zero (`InvalidSecurityLevel`), which can mask weak implementations for compatibility.
  - Multiple fields/methods are deprecated (`ProtocolInfo` fields, `OverrideServerName`) and may mislead maintainers if used for new code.
  - `ErrConnDispatched` ownership semantics are easy to mishandle when custom creds pass raw conns outward.
- **Study notes:** Cross-read concrete credential impls to see how `RequestInfo` and `ClientHandshakeInfo` are populated/consumed, and where `AuthorityValidator` is invoked in call options.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/credentials/tls.go`

- **Purpose:** Concrete TLS implementation of `TransportCredentials`, including handshake behavior, TLS defaults for HTTP/2 compliance, ALPN enforcement, and channelz security reporting.
- **Important symbols/config:**
  - `TLSInfo` (`AuthType() == "tls"`) embeds `CommonAuthInfo` and exposes `SPIFFEID`.
  - `TLSInfo.ValidateAuthority()` verifies overridden authority against peer leaf cert SAN/CN via `VerifyHostname`.
  - `tlsCreds.ClientHandshake()`:
    - clones config, derives `ServerName` from authority host,
    - runs handshake with context cancellation support,
    - enforces/warns on missing ALPN based on `envconfig.EnforceALPNEnabled`,
    - sets `SecurityLevel: PrivacyAndIntegrity`,
    - wraps returned conn via `credinternal.WrapSyscallConn`.
  - `tlsCreds.ServerHandshake()` mirrors ALPN checks and auth info creation.
  - `applyDefaults()` appends `"h2"` ALPN, enforces min TLS 1.2 when applicable, and filters HTTP/2-forbidden TLS1.2 cipher suites.
  - Constructors: `NewTLS`, `NewClientTLSFromCert/File`, `NewServerTLSFromCert/File`.
- **Dependencies:** Go `crypto/tls`, `crypto/x509`, `net`, `net/url`, `os`, plus gRPC internal `credentials` helpers and `internal/envconfig`, `grpclog`.
- **Integration role:** This is the default secure transport path used by gRPC clients/servers in Moby’s vendored grpc-go; it bridges gRPC authority semantics, TLS verification/SNI, and HTTP/2 transport requirements.
- **Risks/edge cases:**
  - ALPN enforcement toggle can break legacy peers that don’t negotiate ALPN; currently environment-dependent behavior with future hard enforcement warning.
  - Authority parsing fallback (`SplitHostPort` failure uses raw authority) can feed malformed hostnames into `ServerName`/verification.
  - `OverrideServerName()` mutates shared config; misuse across concurrent endpoints can be racy unless cloned (`ClientHandshake` does clone locally, but external callers may still mutate base creds).
  - `NewClientTLSFromFile()` only errors with generic “failed to append certificates” on PEM parse failure, limiting diagnostics.
- **Study notes:** Follow `credinternal.CloneTLSConfig`, `AppendH2ToNextProtos`, `SPIFFEIDFromState`, and `WrapSyscallConn` to understand subtle behavior around config immutability, ALPN shaping, identity extraction, and syscall-level conn compatibility.

